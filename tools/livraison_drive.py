"""Livraison d'une vidéo finie dans le Google Drive.

Un dossier par vidéo dans « Vidéos M.TECH » : le MP4, la fiche publication
(Google Doc, tout ce qu'il faut pour chaque plateforme), la miniature et tout
autre fichier joint.

Usage :
  python tools/livraison_drive.py token
      (une seule fois) connexion Google dans le navigateur, refresh token dans .env
  python tools/livraison_drive.py envoi --slug <slug> --video <mp4>
      --publication <publication.md> [--miniature <png>] [--fichier <x> ...] [--refaire <n°>]
      [--categorie "Anglais/Apprendre"]  sous-dossiers de classement dans « Vidéos M.TECH »
  python tools/livraison_drive.py classer --dossier <id ou lien> --categorie "Anglais/Drama"
      déplace un dossier vidéo déjà livré dans une catégorie (créée si absente)
      Si la vidéo vient de /a-refaire (--refaire, ou slug identique), le lien du dossier
      va dans la colonne Drive du Sheet « Inspiration ».

Sortie : lien du dossier + lien de chaque fichier.
Accès drive.file : l'outil ne voit que les fichiers qu'il a créés lui-même.
"""
import argparse
import datetime
import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ENV = ROOT / ".env"
CLIENT_SECRET = ROOT / "credentials" / "youtube_client_secret.json"
SCOPES = ["https://www.googleapis.com/auth/drive.file"]
DOSSIER_RACINE = "Vidéos M.TECH"
FOLDER = "application/vnd.google-apps.folder"


def ecrire_env(updates):
    lignes = ENV.read_text(encoding="utf-8").splitlines(keepends=True) if ENV.exists() else []
    if lignes and not lignes[-1].endswith("\n"):
        lignes[-1] += "\n"
    vus, out = set(), []
    for l in lignes:
        k = l.split("=", 1)[0]
        if k in updates:
            out.append(f"{k}={updates[k]}\n")
            vus.add(k)
        else:
            out.append(l)
    out += [f"{k}={v}\n" for k, v in updates.items() if k not in vus]
    ENV.write_text("".join(out), encoding="utf-8")


def token():
    from google_auth_oauthlib.flow import InstalledAppFlow
    flow = InstalledAppFlow.from_client_secrets_file(str(CLIENT_SECRET), SCOPES)
    creds = flow.run_local_server(port=8766, prompt="consent", access_type="offline", open_browser="--lien" not in sys.argv)
    ecrire_env({"DRIVE_REFRESH_TOKEN": creds.refresh_token})
    print("Refresh token Drive sauvegardé dans .env (DRIVE_REFRESH_TOKEN).")


def service():
    from dotenv import load_dotenv
    from google.oauth2.credentials import Credentials
    from googleapiclient.discovery import build
    load_dotenv(ENV)
    rt = os.environ.get("DRIVE_REFRESH_TOKEN")
    if not rt:
        sys.exit("DRIVE_REFRESH_TOKEN absent. Lancer une fois : python tools/livraison_drive.py token")
    sec = json.loads(CLIENT_SECRET.read_text())
    sec = sec.get("installed") or sec.get("web")
    cr = Credentials(None, refresh_token=rt, token_uri="https://oauth2.googleapis.com/token",
                     client_id=sec["client_id"], client_secret=sec["client_secret"], scopes=SCOPES)
    return build("drive", "v3", credentials=cr)


def dossier(dr, nom, parent=None):
    q = f"name = '{nom.replace(chr(39), chr(92) + chr(39))}' and mimeType = '{FOLDER}' and trashed = false"
    if parent:
        q += f" and '{parent}' in parents"
    r = dr.files().list(q=q, fields="files(id)").execute().get("files", [])
    if r:
        return r[0]["id"]
    meta = {"name": nom, "mimeType": FOLDER}
    if parent:
        meta["parents"] = [parent]
    return dr.files().create(body=meta, fields="id").execute()["id"]


def envoyer(dr, chemin, parent, nom=None, en_doc=False):
    from googleapiclient.http import MediaFileUpload
    p = Path(chemin)
    meta = {"name": nom or p.name, "parents": [parent]}
    mime = None
    if en_doc:
        meta["mimeType"] = "application/vnd.google-apps.document"
        mime = "text/markdown" if p.suffix == ".md" else "text/plain"
    media = MediaFileUpload(str(p), mimetype=mime, resumable=True, chunksize=8 * 1024 * 1024)
    req = dr.files().create(body=meta, media_body=media, fields="id,webViewLink")
    rep = None
    while rep is None:
        st, rep = req.next_chunk()
        if st:
            print(f"  {p.name} : {int(st.progress() * 100)} %", flush=True)
    return rep["webViewLink"]


def racine_videos(dr):
    racine = os.environ.get("DRIVE_VIDEOS_FOLDER")
    if racine:  # l'id mémorisé peut être périmé (dossier supprimé ou plus visible) : on le vérifie, sinon on le recrée
        try:
            if dr.files().get(fileId=racine, fields="id,trashed").execute().get("trashed"):
                racine = None
        except Exception:
            racine = None
    if not racine:
        racine = dossier(dr, DOSSIER_RACINE)
        ecrire_env({"DRIVE_VIDEOS_FOLDER": racine})
        os.environ["DRIVE_VIDEOS_FOLDER"] = racine
    return racine


def categorie(dr, racine, chemin):
    """« Anglais/Apprendre » → dossiers imbriqués sous la racine (créés si absents)."""
    pid = racine
    for part in [p.strip() for p in (chemin or "").split("/") if p.strip()]:
        pid = dossier(dr, part, pid)
    return pid


def classer(a):
    dr = service()
    fid = a.dossier.rstrip("/").split("/")[-1].split("?")[0]
    cat = categorie(dr, racine_videos(dr), a.categorie)
    cur = dr.files().get(fileId=fid, fields="name,parents").execute()
    dr.files().update(fileId=fid, addParents=cat, removeParents=",".join(cur.get("parents", [])), fields="id").execute()
    print(f"« {cur['name']} » rangé dans {a.categorie} : https://drive.google.com/drive/folders/{fid}")


def envoi(a):
    dr = service()
    racine = categorie(dr, racine_videos(dr), a.categorie)
    nom = f"{datetime.date.today():%Y-%m-%d} {a.slug}"
    fid = dossier(dr, nom, racine)
    print(f"Dossier : https://drive.google.com/drive/folders/{fid}")
    print(f"Vidéo : {envoyer(dr, a.video, fid)}")
    print(f"Publication : {envoyer(dr, a.publication, fid, nom=f'Publication - {a.slug}', en_doc=True)}")
    if a.miniature:
        print(f"Miniature : {envoyer(dr, a.miniature, fid)}")
    for f in a.fichier or []:
        en_doc = Path(f).suffix == ".md"  # une ressource .md devient un Google Doc
        print(f"{Path(f).name} : {envoyer(dr, f, fid, nom=Path(f).stem if en_doc else None, en_doc=en_doc)}")
    # Studio Vidéos (tools/videos_studio.py) : la vidéo apparaît dans l'interface, statut « À poster »
    try:
        sys.path.insert(0, str(ROOT / "tools"))
        import videos_studio
        videos_studio.ajouter(a.video, a.publication, a.slug, a.miniature,
                              f"https://drive.google.com/drive/folders/{fid}", a.categorie)
        err = videos_studio.sync_sheet()
        print("Studio Vidéos : ajoutée (http://127.0.0.1:4760)" + (f", Sheet non mis à jour : {err}" if err else ", ligne ajoutée dans l'onglet Vidéos du Sheet"))
    except Exception as ex:
        print(f"(Studio Vidéos non mis à jour : {ex})")
    # vidéo de la file /a-refaire : lien du dossier (colonne Drive) + case « Faite » cochée dans le Sheet
    try:
        sys.path.insert(0, str(ROOT / "tools"))
        import a_refaire
        titre = a_refaire.titre_depuis_fiche(a.publication) if getattr(a, "publication", None) else None
        it = a_refaire.set_drive(a.refaire or a.slug, f"https://drive.google.com/drive/folders/{fid}", titre, local=a.video, miniature=a.miniature)
        if it:
            print(f"A-refaire #{it['id']} : lien Drive ajouté + case Faite cochée dans le Sheet")
    except Exception as ex:
        print(f"(A-refaire non mis à jour : {ex})")


def main():
    ap = argparse.ArgumentParser()
    sp = ap.add_subparsers(dest="cmd", required=True)
    sp.add_parser("token").add_argument("--lien", action="store_true", help="affiche le lien au lieu d'ouvrir le navigateur")
    e = sp.add_parser("envoi")
    e.add_argument("--slug", required=True)
    e.add_argument("--video", required=True)
    e.add_argument("--publication", required=True)
    e.add_argument("--miniature")
    e.add_argument("--fichier", action="append")
    e.add_argument("--refaire", help="n° de la vidéo dans /a-refaire (sinon cherché par --slug)")
    e.add_argument("--categorie", help='sous-dossiers de classement, ex. "Anglais/Apprendre"')
    c = sp.add_parser("classer")
    c.add_argument("--dossier", required=True)
    c.add_argument("--categorie", required=True)
    a = ap.parse_args()
    {"token": token, "envoi": envoi, "classer": classer}[a.cmd](a) if a.cmd != "token" else token()


if __name__ == "__main__":
    main()
