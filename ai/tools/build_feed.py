# 前沿 AI 简报：扫描 ai/episodes/*.mp3 生成 ai/feed.xml，并生成网页索引 ai/briefs/index.json
# 用法（在仓库根目录）: python3 ai/tools/build_feed.py
import glob, os, subprocess, datetime, html, re, json
BASE="https://danixu0930-glitch.github.io/paper-hush-daily-brief/ai/"
root=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # .../ai
def headline(src):
    m=re.search(r"^\*\*今日要点：\*\*\s*(.+)$",src,re.M)
    return m.group(1).strip() if m else ""
items=[]
for mp3 in sorted(glob.glob(f"{root}/episodes/*.mp3"),reverse=True):
    day=os.path.basename(mp3)[:-4]
    dur=float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",mp3]).decode())
    md=f"{root}/briefs/{day}.md"
    if os.path.exists(md):
        import markdown
        src=open(md,encoding="utf-8").read()
        src=re.sub(r"^# .*\n","",src,count=1)
        body=markdown.markdown(src)
        body+=f'<p>网页版：<a href="{BASE}#{day}">{BASE}#{day}</a></p>'
        desc=re.sub(r"<[^>]+>","",body)[:3800]
    else:
        body="<p>当日简报全文朗读。</p>"; desc="当日简报全文朗读。"
    d=datetime.datetime.strptime(day,"%Y-%m-%d").replace(hour=18)
    items.append(f"""  <item>
    <title>{day} 前沿 AI 简报</title>
    <description>{html.escape(desc)}</description>
    <content:encoded><![CDATA[{body}]]></content:encoded>
    <enclosure url="{BASE}episodes/{day}.mp3" length="{os.path.getsize(mp3)}" type="audio/mpeg"/>
    <guid isPermaLink="false">frontier-ai-{day}</guid>
    <pubDate>{d.strftime('%a, %d %b %Y %H:%M:%S +0000')}</pubDate>
    <itunes:duration>{int(dur)}</itunes:duration>
    <itunes:explicit>false</itunes:explicit>
  </item>""")
feed=f"""<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:itunes="http://www.itunes.com/dtds/podcast-1.0.dtd" xmlns:atom="http://www.w3.org/2005/Atom" xmlns:content="http://purl.org/rss/1.0/modules/content/">
<channel>
  <title>前沿 AI 简报 · 每日</title>
  <link>{BASE}</link>
  <atom:link href="{BASE}feed.xml" rel="self" type="application/rss+xml"/>
  <language>zh-cn</language>
  <description>模型、工具和论文的一手更新，每天 4 到 6 条，附上手做法。全文朗读版，私人订阅用。</description>
  <itunes:author>纸间 Paper Hush</itunes:author>
  <itunes:image href="{BASE}cover.jpg"/>
  <itunes:category text="Technology"/>
  <itunes:explicit>false</itunes:explicit>
  <itunes:block>Yes</itunes:block>
{chr(10).join(items)}
</channel>
</rss>
"""
open(f"{root}/feed.xml","w",encoding="utf-8").write(feed); print("episodes:",len(items))
idx=[]
for md in sorted(glob.glob(f"{root}/briefs/*.md"),reverse=True):
    day=os.path.basename(md)[:-3]
    txt=open(md,encoding="utf-8").read()
    news=txt.split("## 二、")[0]
    idx.append({"date":day,
                "audio":f"episodes/{day}.mp3" if os.path.exists(f"{root}/episodes/{day}.mp3") else None,
                "items":len(re.findall(r"^### ",news,re.M)),
                "headline":headline(txt),
                "highlights":[h.strip()[:34] for h in re.findall(r"^### (.+)$",news,re.M)[:3]]})
open(f"{root}/briefs/index.json","w",encoding="utf-8").write(json.dumps(idx,ensure_ascii=False,indent=1)); print("briefs:",len(idx))
