# 前沿 AI 简报：把 ai/briefs/YYYY-MM-DD.md 转成朗读稿 ai/episodes/YYYY-MM-DD.txt 和章节标记 .marks.json
# 用法（在仓库根目录）: python3 ai/tools/md2script.py YYYY-MM-DD
import re, sys, datetime, json, os
day=sys.argv[1]
root=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # .../ai
md=open(f"{root}/briefs/{day}.md",encoding="utf-8").read()
d=datetime.date.fromisoformat(day)
out=[f"前沿 AI 简报，{d.year}年{d.month}月{d.day}日。"]; marks=[]; sec=""
def clean(s):
    s=re.sub(r"\[([^\]]+)\]\([^)]+\)",r"\1",s)      # 链接只读文字
    s=re.sub(r"\*\*|\*|`","",s)
    s=re.sub(r"\s*·\s*","，",s)
    s=re.sub(r"（(\d{1,2})/(\d{1,2})）",r"（\1月\2日）",s)   # （12/11）读成 12月11日
    return s.strip()
for line in md.splitlines():
    s=line.strip()
    if not s or s.startswith("# "): continue
    if s.startswith(">"): continue                       # 本期说明之类只在网页显示
    if s.startswith("## "):
        raw=s[3:]; sec=re.sub(r"^[一二三四五六七八九十]+、","",raw)
        out.append(re.sub(r"^([一二三四五六七八九十]+)、",r"第\1部分，",raw)+"。")
        marks.append({"i":len(out)-1,"kind":"section","title":sec}); continue
    if s.startswith("### "):
        t=s[4:].strip()
        out.append(clean(t).rstrip("。")+"。")
        marks.append({"i":len(out)-1,"kind":"item","title":t,"section":sec}); continue
    s=re.sub(r"^(\d+)\.\s+",r"第\1步，",s)
    s=re.sub(r"^[-*]\s+","",s)
    s=clean(s)
    if s: out.append(s)
out.append("今天的前沿 AI 简报就到这里。")
os.makedirs(f"{root}/episodes",exist_ok=True)
open(f"{root}/episodes/{day}.txt","w",encoding="utf-8").write("\n".join(out)+"\n")
json.dump(marks,open(f"{root}/episodes/{day}.marks.json","w",encoding="utf-8"),ensure_ascii=False)
print(len("".join(out)),"chars,",len(marks),"marks")
