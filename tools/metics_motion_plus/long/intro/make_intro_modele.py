# Ouverture : recherche Google « AI Agent » puis 4 extraits où l'on dit « AI agent » -> renders/intro.mp4
import subprocess, re
import os
E = os.path.expanduser("~/Downloads/YouTube/ai-agent-extraits/b/")
LIB = str(__import__("pathlib").Path.home() / "skills-video" / "tools" / "short_bleu" / "sfx_lib") + "/"
G = "../agent-intro/renders/google.mp4"
def vol(f, a=None, d=None):
    c = ['ffmpeg', '-nostdin', '-hide_banner'] + (['-ss', str(a), '-t', str(d)] if a is not None else []) + ['-i', f, '-vn', '-af', 'volumedetect', '-f', 'null', '-']
    out = subprocess.run(c, capture_output=True, text=True, encoding='utf-8', errors='ignore').stderr
    return float(re.search(r'mean_volume: (-?[\d.]+)', out).group(1))
ref = vol('assets/vo.mp3')
# six personnes différentes (Yahoo Finance, Bloomberg, CBS, CNBC), coupées au mot « AI agent(s) »
clips = [("u_DjJwuDjX0.mp4", 187.60, 188.58), ("D1E9rvB5dwA.mp4", 74.28, 75.36), ("Nl13uO4xOdM.mp4", 62.50, 63.40), ("cq2ZF8nv-ik.mp4", 138.26, 139.22), ("pjkbC1dCBiw.mp4", 220.81, 221.61), ("pjkbC1dCBiw.mp4", 31.84, 33.10)]
args = ['ffmpeg', '-y', '-loglevel', 'error', '-i', G, '-i', LIB + 'typing.wav', '-i', LIB + 'click.wav', '-i', LIB + 'whoosh.wav']
for f, a, b in clips:
    args += ['-ss', str(a), '-t', f'{b - a:.2f}', '-i', E + f]
BR = "../agent-bridge/renders/bridge.mp4"
args += ['-i', BR, '-i', LIB + 'chime.wav', '-i', LIB + 'whoosh.wav']
nb = 4 + len(clips)
st = "aformat=sample_rates=44100:channel_layouts=stereo"
fil = ["[0:v]fps=30,scale=1920:1080,setsar=1,format=yuv420p[v0]",
       f"[1:a]atrim=end=1.4,adelay=1250|1250,volume=0.5,{st}[s1]", f"[2:a]adelay=720|720,volume=0.6,{st}[s2]",
       f"[3:a]atrim=end=0.5,adelay=2850|2850,volume=0.35,{st}[s3]", f"anullsrc=r=44100:cl=stereo,atrim=end=3.2[sil]",
       f"[sil][s1][s2][s3]amix=inputs=4:duration=first:normalize=0,{st}[a0]"]
pairs = "[v0][a0]"
for i, (f, a, b) in enumerate(clips):
    k, d = 4 + i, b - a
    gain = ref - vol(E + f, a, d)
    fil.append(f"[{k}:v]fps=30,scale=w='trunc(1920*(1+0.035*t)/2)*2':h=-2:eval=frame,crop=1920:1080,setsar=1,format=yuv420p[v{i+1}]")
    fil.append(f"[{k}:a]{st},volume={gain:.1f}dB,alimiter=limit=0.9,afade=t=in:d=0.03,afade=t=out:st={d - .06:.2f}:d=0.06[a{i+1}]")
    pairs += f"[v{i+1}][a{i+1}]"
fil += [f"[{nb}:v]fps=30,scale=1920:1080,setsar=1,format=yuv420p[vb]",
        f"[{nb+1}:a]atrim=end=1.0,adelay=80|80,volume=0.5,{st}[b1]", f"[{nb+2}:a]atrim=end=0.5,adelay=1250|1250,volume=0.45,{st}[b2]",
        f"anullsrc=r=44100:cl=stereo,atrim=end=1.8[bs]", f"[bs][b1][b2]amix=inputs=3:duration=first:normalize=0,{st}[ab]"]
pairs += "[vb][ab]"
fil.append(f"{pairs}concat=n={len(clips) + 2}:v=1:a=1[v][a]")
args += ['-filter_complex', ';'.join(fil), '-map', '[v]', '-map', '[a]', '-c:v', 'libx264', '-crf', '18', '-c:a', 'aac', '-b:a', '192k', '-ar', '44100', 'renders/intro.mp4']
subprocess.run(args, check=True)
