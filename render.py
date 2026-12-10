"""Render one narrated MP4 per course chapter using eSpeak NG, Manim and FFmpeg."""
from __future__ import annotations
import argparse, json, re, shutil, subprocess, sys, wave, os
from pathlib import Path
from course_content import CHAPTERS

ROOT = Path(__file__).resolve().parent
BUILD = ROOT / "build"
OUT = ROOT / "dist"
CHAPTER_OUT = OUT / "chapters"

def require(name):
    path = shutil.which(name)
    if not path:
        raise SystemExit(f"Missing executable: {name}")
    return path

def sentences(text):
    bits = re.split(r"(?<=[.!?])\s+", text.strip())
    chunks, current, words = [], [], 0
    for sentence in bits:
        n = len(sentence.split())
        if current and words + n > 78:
            chunks.append(" ".join(current)); current=[]; words=0
        current.append(sentence); words += n
    if current:
        chunks.append(" ".join(current))
    return chunks

def wav_duration(path):
    with wave.open(str(path), "rb") as w:
        return w.getnframes() / w.getframerate()

def render_chapter(index, chapter, beats, espeak, ffmpeg, fps):
    slug=f"chapter-{index:02d}"
    audio_dir=BUILD/"audio"/slug
    media_dir=BUILD/"manim"/slug
    audio_dir.mkdir(parents=True,exist_ok=True)
    manifest=BUILD/f"{slug}-manifest.json"
    for i, beat in enumerate(beats,1):
        wav_path=audio_dir/f"beat_{i:03d}.wav"
        subprocess.run([espeak,"-v","en-us","-s","150","-a","170","-w",str(wav_path),beat["narration"]],check=True)
        beat["audio_path"]=str(wav_path.resolve())
        beat["duration"]=wav_duration(wav_path)
        print(f'[TTS] {slug} {i}/{len(beats)} ({beat["duration"]:.1f}s)',flush=True)
    manifest.write_text(json.dumps({"beats":beats},indent=2),encoding="utf-8")
    env=os.environ.copy()
    env["QF_MANIFEST"]=str(manifest.resolve())
    raw_name=f"{slug}.mp4"
    cmd=[sys.executable,"-m","manim","-ql","--fps",str(fps),"--media_dir",str(media_dir),
         "-o",raw_name,"quant_finance_masterclass.py","QuantFinanceMasterclass"]
    subprocess.run(cmd,cwd=ROOT,env=env,check=True)
    candidates=list(media_dir.rglob(raw_name))
    if not candidates:
        raise SystemExit(f"Manim did not produce {raw_name}")
    raw=max(candidates,key=lambda p:p.stat().st_mtime)
    final=CHAPTER_OUT/f"{slug}.mp4"
    subprocess.run([ffmpeg,"-y","-hide_banner","-loglevel","warning","-i",str(raw),
        "-map","0:v:0","-map","0:a:0","-c:v","libx264","-preset","veryfast","-crf","27",
        "-pix_fmt","yuv420p","-af","loudnorm=I=-16:TP=-1.5:LRA=11","-c:a","aac","-b:a","96k",
        "-movflags","+faststart",str(final)],check=True)
    subprocess.run([ffmpeg,"-v","error","-i",str(final),"-f","null","-"],check=True)
    chapter_transcript=CHAPTER_OUT/f"{slug}.md"
    chapter_transcript.write_text(
        f'# Chapter {index}: {chapter["title"]}\n\n'
        f'**Equation:** {chapter["formula"]}\n\n' +
        "\n\n".join(b["narration"] for b in beats) + "\n",encoding="utf-8")
    seconds=sum(b["duration"] for b in beats)+0.65*len(beats)+3
    print(f"[DONE] {final} ({final.stat().st_size/1e6:.1f} MB; estimated {seconds/60:.1f} min)",flush=True)
    return {"chapter":index,"title":chapter["title"],"video":f"{slug}.mp4",
            "transcript":f"{slug}.md","estimated_duration_seconds":round(seconds,2),
            "size_bytes":final.stat().st_size,"beats":len(beats)}

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--chapter",type=int,help="Render one 1-based chapter (default: all chapters)")
    ap.add_argument("--preview",type=int,default=0,help="Render only the first N beats of chapter 1")
    ap.add_argument("--fps",type=int,default=15)
    args=ap.parse_args()
    if args.chapter is not None and not 1 <= args.chapter <= len(CHAPTERS):
        ap.error(f"--chapter must be between 1 and {len(CHAPTERS)}")
    espeak,ffmpeg=require("espeak-ng"),require("ffmpeg")
    CHAPTER_OUT.mkdir(parents=True,exist_ok=True)
    selected=[(args.chapter,CHAPTERS[args.chapter-1])] if args.chapter else list(enumerate(CHAPTERS,1))
    if args.preview:
        selected=[(1,CHAPTERS[0])]
    metadata=[]
    full_transcript=["# Quant Finance Masterclass — Chapter Transcripts"]
    for index,chapter in selected:
        beats=[]
        for part,text in enumerate(sentences(chapter["narration"]),1):
            beats.append({"chapter":index,"chapter_title":chapter["title"],
                "part":part,"title":chapter["title"] if part==1 else f'{chapter["title"]} — continued',
                "formula":chapter["formula"],"visual":chapter["visual"],"narration":text})
        if args.preview:
            beats=beats[:max(1,args.preview)]
        result=render_chapter(index,chapter,beats,espeak,ffmpeg,args.fps)
        metadata.append(result)
        full_transcript.append(f'## Chapter {index}: {chapter["title"]}\n\n' +
                               "\n\n".join(b["narration"] for b in beats))
    transcript=OUT/"transcript.md"
    transcript.write_text("\n\n".join(full_transcript)+"\n",encoding="utf-8")
    meta_path=OUT/"video_metadata.json"
    meta_path.write_text(json.dumps({"chapter_count":len(metadata),"chapters":metadata},indent=2),encoding="utf-8")
    print(f"[COURSE DONE] Rendered {len(metadata)} chapter video(s).",flush=True)

if __name__=="__main__":
    main()
