"""Build the narrated masterclass with eSpeak NG, Manim CE and FFmpeg."""
from __future__ import annotations
import argparse, json, re, shutil, subprocess, sys, wave
from pathlib import Path
from course_content import CHAPTERS

ROOT = Path(__file__).resolve().parent
BUILD = ROOT / "build"
AUDIO = BUILD / "audio"
MEDIA = BUILD / "manim"
OUT = ROOT / "dist"
MANIFEST = BUILD / "manifest.json"

def require(name):
    path = shutil.which(name)
    if not path:
        raise SystemExit(f"Missing executable: {name}")
    return path

def sentences(text):
    # Keep mathematical abbreviations intact enough for readable TTS chunks.
    bits = re.split(r"(?<=[.!?])\s+", text.strip())
    chunks, current = [], []
    words = 0
    for sentence in bits:
        n = len(sentence.split())
        if current and words + n > 78:
            chunks.append(" ".join(current)); current=[]; words=0
        current.append(sentence); words += n
    if current: chunks.append(" ".join(current))
    return chunks

def duration(path):
    with wave.open(str(path), "rb") as w:
        return w.getnframes() / w.getframerate()

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--preview", type=int, default=0, help="Render only first N narration beats")
    ap.add_argument("--fps", type=int, default=15)
    args = ap.parse_args()
    espeak, ffmpeg = require("espeak-ng"), require("ffmpeg")
    AUDIO.mkdir(parents=True, exist_ok=True); OUT.mkdir(parents=True, exist_ok=True)
    beats=[]
    for chapter_no, chapter in enumerate(CHAPTERS, 1):
        for part_no, text in enumerate(sentences(chapter["narration"]), 1):
            beats.append({
                "chapter":chapter_no, "chapter_title":chapter["title"],
                "part":part_no, "title":chapter["title"] if part_no == 1 else f'{chapter["title"]} — continued',
                "formula":chapter["formula"], "visual":chapter["visual"], "narration":text
            })
    if args.preview: beats=beats[:max(1,args.preview)]
    for i, beat in enumerate(beats, 1):
        wav=AUDIO/f"beat_{i:03d}.wav"
        subprocess.run([espeak,"-v","en-us","-s","150","-a","170","-w",str(wav),beat["narration"]],check=True)
        beat["audio_path"]=str(wav.resolve()); beat["duration"]=duration(wav)
        print(f'[TTS] {i}/{len(beats)} {beat["title"]} ({beat["duration"]:.1f}s)')
    MANIFEST.write_text(json.dumps({"beats":beats},indent=2),encoding="utf-8")
    seconds=sum(x["duration"] for x in beats)+0.65*len(beats)+3
    print(f"[PLAN] {len(beats)} slides; estimated runtime {seconds/60:.1f} minutes")
    raw=MEDIA/"1080p15"/"QuantFinanceMasterclass.mp4"
    cmd=[sys.executable,"-m","manim","-ql","--fps",str(args.fps),"--media_dir",str(MEDIA),
         "-o","QuantFinanceMasterclass.mp4","quant_finance_masterclass.py","QuantFinanceMasterclass"]
    subprocess.run(cmd,cwd=ROOT,check=True)
    candidates=list(MEDIA.rglob("QuantFinanceMasterclass.mp4"))
    if not candidates: raise SystemExit("Manim did not produce the expected MP4.")
    raw=max(candidates,key=lambda p:p.stat().st_mtime)
    final=OUT/"quant_finance_masterclass.mp4"
    subprocess.run([ffmpeg,"-y","-hide_banner","-loglevel","warning","-i",str(raw),
        "-map","0:v:0","-map","0:a:0","-c:v","libx264","-preset","veryfast","-crf","27",
        "-pix_fmt","yuv420p","-af","loudnorm=I=-16:TP=-1.5:LRA=11","-c:a","aac","-b:a","96k",
        "-movflags","+faststart",str(final)],check=True)
    subprocess.run([ffmpeg,"-v","error","-i",str(final),"-f","null","-"],check=True)
    transcript=OUT/"transcript.md"
    transcript.write_text("# Quant Finance Masterclass — Transcript\n\n"+"\n\n".join(
        f'## Chapter {b["chapter"]}: {b["chapter_title"]}\n\n{b["narration"]}' for b in beats
    ),encoding="utf-8")
    print(f"[DONE] {final} ({final.stat().st_size/1e6:.1f} MB)")

if __name__=="__main__": main()
