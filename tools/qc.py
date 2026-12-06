import os
import sherpa_onnx, soundfile as sf, numpy as np, json, re, difflib, sys
d=os.environ.get("MODELS","/home/claude/models")+"/sherpa-onnx-paraformer-zh-small-2024-03-09/"
rec=sherpa_onnx.OfflineRecognizer.from_paraformer(paraformer=d+"model.int8.onnx",tokens=d+"tokens.txt",num_threads=2)
audio,sr=sf.read(sys.argv[1],dtype="float32")
import subprocess
# resample to 16k
a16=np.interp(np.arange(0,len(audio),sr/16000),np.arange(len(audio)),audio).astype(np.float32)
# chunk on silences (~ >0.25s)
win=160; e=np.array([np.abs(a16[i:i+win]).mean() for i in range(0,len(a16)-win,win)])
sil=e<0.003; segs=[]; start=0; run=0
for i,s in enumerate(sil):
    run=run+1 if s else 0
    if run==25 and (i*win-start)>16000*1.0:
        segs.append((start,i*win)); start=i*win
segs.append((start,len(a16)))
out=[]
for s,t in segs:
    st=rec.create_stream(); st.accept_waveform(16000,a16[s:t]); rec.decode_stream(st); out.append(st.result.text)
hyp="".join(out)
ref=open(sys.argv[2]).read()
norm=lambda x: "".join(re.findall(r"[一-鿿]",x))
r,h=norm(ref),norm(hyp)
ratio=difflib.SequenceMatcher(None,r,h,autojunk=False).ratio()
# loop detection: repeated 12-char ngrams beyond those in ref
from collections import Counter
ng=lambda x:Counter(x[i:i+12] for i in range(len(x)-12))
cr,ch=ng(r),ng(h); rep=sum(1 for k,v in ch.items() if v>cr.get(k,0)+1)
dur=len(audio)/sr
res={"chars_ref":len(r),"chars_hyp":len(h),"similarity":round(ratio,3),"extra_repeats":rep,"duration_min":round(dur/60,1),"chars_per_min":round(len(ref)/(dur/60))}
res["verdict"]="PASS" if ratio>0.8 and rep<3 else "FAIL"
print(json.dumps(res,ensure_ascii=False)); open(sys.argv[1]+".qc.txt","w").write(hyp)
