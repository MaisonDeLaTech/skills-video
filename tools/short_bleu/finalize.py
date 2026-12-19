"""Normalise le son d'un rendu à -14 LUFS (2 passes loudnorm, TP -1,5) et copie dans Téléchargements/Vidéo/short-bleu.
Usage : python finalize.py <rendu.mp4> <Nom-Final.mp4>
Sortie : <dossier du rendu>/<nom>-final.mp4 + copie dans ~/Downloads/Vidéo/short-bleu/<Nom-Final.mp4>"""
import json, os, re, shutil, subprocess, sys

src, name = sys.argv[1], sys.argv[2]
err = subprocess.run(['ffmpeg', '-hide_banner', '-i', src, '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json',
                      '-f', 'null', '-'], capture_output=True, text=True).stderr
m = json.loads(re.search(r'\{[^{}]*"input_i"[^{}]*\}', err, re.S).group(0))
out = os.path.splitext(src)[0] + '-final.mp4'
af = (f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:"
      f"measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true,aresample=48000")
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', src, '-c:v', 'copy', '-af', af, '-c:a', 'aac', '-b:a', '192k', out], check=True)
dst_dir = __import__('os').path.expanduser('~/Downloads/Vidéo/short-bleu')
os.makedirs(dst_dir, exist_ok=True)
dst = os.path.join(dst_dir, name)
shutil.copy(out, dst)
print(f"{m['input_i']} LUFS -> -14 LUFS : {dst}")
