# 用 edge-tts 合成朗读稿：python3 edge_synth.py <script.txt> <out.mp3> [voice] [rate]
import asyncio, sys, os, subprocess, tempfile, edge_tts
src,out=sys.argv[1],sys.argv[2]
voice=sys.argv[3] if len(sys.argv)>3 else open(os.path.join(os.path.dirname(__file__),"voice.txt")).read().strip()
rate=sys.argv[4] if len(sys.argv)>4 else "-4%"
lines=[l.strip() for l in open(src,encoding="utf-8") if l.strip()]
tmp=tempfile.mkdtemp()
async def one(i,t):
    for k in range(4):
        try:
            await edge_tts.Communicate(t,voice,rate=rate).save(f"{tmp}/{i:04d}.mp3")
            if os.path.getsize(f"{tmp}/{i:04d}.mp3")>1000: return
        except Exception as e: print("retry",i,e)
        await asyncio.sleep(3*(k+1))
    raise SystemExit(f"line {i} failed")
async def main():
    for i,t in enumerate(lines): await one(i,t)
asyncio.run(main())
subprocess.run(["ffmpeg","-y","-loglevel","error","-f","lavfi","-i","anullsrc=r=24000:cl=mono","-t","0.7","-b:a","48k",f"{tmp}/gap.mp3"],check=True)
with open(f"{tmp}/list.txt","w") as f:
    for i in range(len(lines)): f.write(f"file '{tmp}/{i:04d}.mp3'\nfile '{tmp}/gap.mp3'\n")
subprocess.run(["ffmpeg","-y","-loglevel","error","-f","concat","-safe","0","-i",f"{tmp}/list.txt","-ac","1","-ar","44100","-b:a","96k",out],check=True)
probe=lambda f: float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f]))
dur=probe(out)
# 章节：按每行音频时长累加出每行起点，再对上 md2script 记下的标题位置
marks_f=src[:-4]+".marks.json"
if os.path.exists(marks_f):
    import json
    gap=probe(f"{tmp}/gap.mp3"); starts=[]; t=0.0
    for i in range(len(lines)):
        starts.append(t); t+=probe(f"{tmp}/{i:04d}.mp3")+gap
    scale=dur/t if t else 1  # 修正拼接误差
    marks=json.load(open(marks_f,encoding="utf-8"))
    for m in marks: m["t"]=round(starts[m["i"]]*scale,1)
    json.dump(marks,open(out[:-4]+".chapters.json","w",encoding="utf-8"),ensure_ascii=False)
    try:
        from mutagen.id3 import ID3, CHAP, CTOC, TIT2, CTOCFlags
        items=[m for m in marks if m["kind"] in ("section","item")]
        tag=ID3()
        ids=[]
        for k,m in enumerate(items):
            st=int(m["t"]*1000); en=int((items[k+1]["t"] if k+1<len(items) else dur)*1000)
            title=m["title"] if m["kind"]=="item" else "【"+m["title"]+"】"
            cid=f"ch{k}"; ids.append(cid)
            tag.add(CHAP(element_id=cid,start_time=st,end_time=en,sub_frames=[TIT2(text=[title[:60]])]))
        tag.add(CTOC(element_id="toc",flags=CTOCFlags.TOP_LEVEL|CTOCFlags.ORDERED,child_element_ids=ids,sub_frames=[TIT2(text=["目录"])]))
        tag.save(out)
        print("chapters",len(ids))
    except Exception as e: print("id3 chapters skipped",e)
cpm=len("".join(lines))/(dur/60)
print(f"duration {dur/60:.1f} min, {cpm:.0f} chars/min")
if not (150<cpm<450): raise SystemExit("QC FAIL: 语速异常，可能漏读或重复")
