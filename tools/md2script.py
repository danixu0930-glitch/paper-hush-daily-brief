# 把 briefs/YYYY-MM-DD.md 转成朗读稿 episodes/YYYY-MM-DD.txt（逐字，只去掉排版符号）
import re, sys, datetime
day=sys.argv[1]; root=sys.argv[2] if len(sys.argv)>2 else "."
md=open(f"{root}/briefs/{day}.md",encoding="utf-8").read()
d=datetime.date.fromisoformat(day)
out=[f"纸间选题简报，{d.year}年{d.month}月{d.day}日。"]
cn="一二三四五六七八九十"; bn=0; marks=[]; sec=""
for line in md.splitlines():
    s=line.strip()
    if not s or s.startswith("# "): continue
    if re.match(r"\[阅读原文.*\]\(.*\)",s): continue
    if s.startswith("## "):
        raw=re.sub(r"^## ","",s); sec=re.sub(r"^[一二三四五六七八九十]+、","",raw); t=re.sub(r"^([一二三四五六七八九十]+)、",r"第\1部分，",raw); out.append(t+"。"); marks.append({"i":len(out)-1,"kind":"section","title":sec}); bn=0; continue
    if s.startswith("### ") and not s.startswith("#### "):
        t=s[4:]
        if t in ("阅读与文学","AI 与技术社会","社会与人心","身心与科学随笔","身心与生活随笔","影视与改编","采访与演讲"):
            out.append(f"板块{cn[bn]}，{t}。"); marks.append({"i":len(out)-1,"kind":"board","title":t}); bn+=1; continue
        out.append(re.sub(r"\s*·\s*","，",t).rstrip("。？")+("？" if t.endswith("？") else "。")); marks.append({"i":len(out)-1,"kind":"item","title":t,"section":sec}); continue
    if s.startswith("#### "): t=s[5:]; out.append(t if t[-1] in "。？！?" else t+"。"); marks.append({"i":len(out)-1,"kind":"item","title":t,"section":sec}); continue
    s=re.sub(r"\*\*书目：\*\*","书目：",s); s=re.sub(r"\*\*篇目：\*\*","篇目：",s)
    if re.fullmatch(r"\*[^*]+\*",s): t=s.strip("*"); s="出处："+(re.sub(r"\s*·\s*","，",t) if ("嘉宾" in t or "·" not in t) else re.sub(r"\s*·\s*","，作者",t,count=1))+"。"
    s=re.sub(r"\*\*|\*|`","",s); s=re.sub(r"\[([^\]]+)\]\([^)]+\)",r"\1",s)
    out.append(s)
out.append("今天的简报就到这里。")
open(f"{root}/episodes/{day}.txt","w",encoding="utf-8").write("\n".join(out)+"\n")
import json
json.dump(marks,open(f"{root}/episodes/{day}.marks.json","w",encoding="utf-8"),ensure_ascii=False)
print(len("".join(out)),"chars,",len(marks),"marks")
