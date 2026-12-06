# 用法: python3 build_feed.py  —— 扫描 episodes/*.mp3 与同名 .txt（简介），生成 feed.xml
import glob, os, subprocess, datetime, html, re
import markdown
BASE="https://danixu0930-glitch.github.io/paper-hush-daily-brief/"
here=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
items=[]
for mp3 in sorted(glob.glob(f"{here}/episodes/*.mp3"),reverse=True):
    day=os.path.basename(mp3)[:-4]
    dur=float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",mp3]).decode())
    md=f"{here}/briefs/{day}.md"
    if os.path.exists(md):
        src=open(md,encoding="utf-8").read()
        src=re.sub(r"^# .*\n","",src,count=1)  # 去掉总标题，播客 App 已显示单集名
        body=markdown.markdown(src)
        body+=f'<p>网页版（可按日期翻看）：<a href="{BASE}#{day}">{BASE}#{day}</a></p>'
        plain=re.sub(r"<[^>]+>","",body)
        desc=plain[:3800]
    else:
        body="<p>当日简报全文朗读。</p>"; desc="当日简报全文朗读。"
    d=datetime.datetime.strptime(day,"%Y-%m-%d").replace(hour=17)
    items.append(f"""  <item>
    <title>{day} 选题简报</title>
    <description>{html.escape(desc)}</description>
    <content:encoded><![CDATA[{body}]]></content:encoded>
    <enclosure url="{BASE}episodes/{day}.mp3" length="{os.path.getsize(mp3)}" type="audio/mpeg"/>
    <guid isPermaLink="false">paperhush-{day}</guid>
    <pubDate>{d.strftime('%a, %d %b %Y %H:%M:%S +0000')}</pubDate>
    <itunes:duration>{int(dur)}</itunes:duration>
    <itunes:explicit>false</itunes:explicit>
  </item>""")
feed=f"""<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:itunes="http://www.itunes.com/dtds/podcast-1.0.dtd" xmlns:atom="http://www.w3.org/2005/Atom" xmlns:content="http://purl.org/rss/1.0/modules/content/">
<channel>
  <title>纸间 Paper Hush · 每日选题简报</title>
  <link>{BASE}</link>
  <atom:link href="{BASE}feed.xml" rel="self" type="application/rss+xml"/>
  <language>zh-cn</language>
  <description>播客书目与中英文深度文章的每日选题简报，全文朗读版。私人订阅用。</description>
  <itunes:author>纸间 Paper Hush</itunes:author>
  <itunes:image href="{BASE}cover.jpg"/>
  <itunes:category text="Arts"><itunes:category text="Books"/></itunes:category>
  <itunes:explicit>false</itunes:explicit>
  <itunes:block>Yes</itunes:block>
{chr(10).join(items)}
</channel>
</rss>
"""
open(f"{here}/feed.xml","w",encoding="utf-8").write(feed); print("episodes:",len(items))

# 阅读页索引：briefs/index.json（新到旧）
def nice(h):
    h=h.strip()
    h=re.sub(r"（(访谈|播客访谈|视频|播客|演讲)）$","",h).strip()
    zh=lambda t: re.search(r"[\u4e00-\u9fff]",t)
    m=re.match(r"^《([^》]+)》\s*[A-Za-z]",h)
    if m: return m.group(1)[:34]
    m=re.search(r"（([^（）]+)）$",h)
    if m:
        inner=m.group(1); outer=h[:m.start()].strip()
        if zh(inner) and not zh(outer): h=inner
        elif zh(outer) and not zh(inner): h=outer
    return h[:34]
import json
idx=[]
for md in sorted(glob.glob(f"{here}/briefs/*.md"),reverse=True):
    day=os.path.basename(md)[:-3]
    mp3=f"{here}/episodes/{day}.mp3"
    txt=open(md,encoding="utf-8").read()
    boards={"阅读与文学","AI 与技术社会","社会与人心","身心与科学随笔","身心与生活随笔","影视与改编","采访与演讲"}
    heads=[h.strip() for h in re.findall(r"^#{3,4} (.+)$",txt,re.M) if h.strip() not in boards]
    pods=len(re.findall(r"^### (?!阅读与文学|AI 与技术社会|社会与人心|身心与|影视与改编|采访与演讲).+$",txt.split("## 二、")[0],re.M))
    arts=len(re.findall(r"^#### ",txt,re.M))
    idx.append({"date":day,"audio":f"episodes/{day}.mp3" if os.path.exists(mp3) else None,
                "pods":pods,"articles":arts,"highlights":[nice(h) for h in re.findall(r"^#### (.+)$",txt,re.M)[:3]]})
open(f"{here}/briefs/index.json","w",encoding="utf-8").write(json.dumps(idx,ensure_ascii=False,indent=1)); print("briefs:",len(idx))
