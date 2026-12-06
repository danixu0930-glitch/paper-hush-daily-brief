import os
import sherpa_onnx, soundfile as sf, numpy as np, re, sys, json
d=os.environ.get("MODELS","/home/claude/models")+"/vits-melo-tts-zh_en/"
cfg=sherpa_onnx.OfflineTtsConfig(model=sherpa_onnx.OfflineTtsModelConfig(vits=sherpa_onnx.OfflineTtsVitsModelConfig(model=d+"model.onnx",lexicon=d+"lexicon.txt",tokens=d+"tokens.txt",dict_dir=d+"dict"),num_threads=2),rule_fsts=f"{d}date.fst,{d}phone.fst,{d}number.fst")
tts=sherpa_onnx.OfflineTts(cfg)
text=open(sys.argv[1],encoding="utf-8").read()
paras=[p.strip() for p in text.split("\n") if p.strip()]
def split(p):
    p=re.sub(r"[《》「」〈〉]","",p)
    sents=[s for s in re.split(r"(?<=[。？！；?!])",p) if s.strip()]
    out=[]
    for s in sents:
        while len(s)>70:
            cut=max(s.rfind("，",0,70),s.rfind("：",0,70),s.rfind("、",0,70))
            if cut<15: cut=70
            out.append(s[:cut+1]); s=s[cut+1:]
        if s.strip(): out.append(s)
    return out
sr=None; chunks=[]; lines=[]
for i,p in enumerate(paras):
    for s in split(p):
        a=tts.generate(s,sid=0,speed=0.85); sr=a.sample_rate
        chunks.append(np.array(a.samples,dtype=np.float32)); chunks.append(np.zeros(int(sr*0.3),np.float32)); lines.append(s)
    chunks.append(np.zeros(int(sr*0.8),np.float32))
    print(i+1,"/",len(paras),flush=True)
audio=np.concatenate(chunks); sf.write(sys.argv[2],audio,sr)
open(sys.argv[2]+".lines.json","w").write(json.dumps(lines,ensure_ascii=False))
print("dur",len(audio)/sr)
