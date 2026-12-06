# 订阅播客更新监控（在 GitHub Actions 里运行，那里能直接访问 iTunes 和各家 RSS）
# 1. 读 podcasts/subscriptions.txt，按名字在 iTunes 搜索解析出 RSS 地址，缓存到 podcasts/resolved.json
# 2. 拉每个节目的 RSS，找出 since 之后发布的新单集
# 3. 写 podcasts/updates/YYYY-MM-DD.json（日期为太平洋时间当天），供每日简报的「订阅播客速览」使用
import json, os, re, sys, html, time, datetime, urllib.request, urllib.parse
import xml.etree.ElementTree as ET
from email.utils import parsedate_to_datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = lambda *a: os.path.join(ROOT, "podcasts", *a)
UA = {"User-Agent": "Mozilla/5.0 (PaperHush podcast watcher)"}
PT = datetime.timezone(datetime.timedelta(hours=-8))

def get(url, timeout=25):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read()

def norm(s):
    return re.sub(r"[\s\W_]+", "", s or "").lower()

def itunes_search(name):
    best = None
    for country in ("CN", "US", "TW"):
        q = urllib.parse.quote(name)
        try:
            data = json.loads(get(f"https://itunes.apple.com/search?term={q}&media=podcast&entity=podcast&country={country}&limit=8"))
        except Exception:
            continue
        for r in data.get("results", []):
            cn = r.get("collectionName", "")
            if not r.get("feedUrl"):
                continue
            score = 0
            if norm(name) == norm(cn): score = 3
            elif norm(name) in norm(cn) or norm(cn) in norm(name): score = 2
            elif norm(name)[:4] and norm(name)[:4] in norm(cn): score = 1
            if score and (best is None or score > best[0]):
                best = (score, {"collectionName": cn, "collectionId": r.get("collectionId"), "feedUrl": r["feedUrl"], "country": country})
        if best and best[0] >= 2:
            break
        time.sleep(1)
    return best[1] if best else None

def itunes_lookup(cid):
    data = json.loads(get(f"https://itunes.apple.com/lookup?id={cid}&entity=podcast&country=CN"))
    for r in data.get("results", []):
        if r.get("feedUrl"):
            return {"collectionName": r.get("collectionName"), "collectionId": r.get("collectionId"), "feedUrl": r["feedUrl"], "country": "CN"}
    return None

def itunes_episodes(cid):
    # Apple 自己缓存的单集列表，RSS 打不开时用
    data = json.loads(get(f"https://itunes.apple.com/lookup?id={cid}&entity=podcastEpisode&limit=6&country=CN"))
    out = []
    for r in data.get("results", []):
        if r.get("wrapperType") != "podcastEpisode":
            continue
        try:
            dt = datetime.datetime.fromisoformat(r["releaseDate"].replace("Z", "+00:00"))
        except Exception:
            dt = None
        ms = r.get("trackTimeMillis") or 0
        out.append({"title": r.get("trackName", ""), "published": dt.isoformat() if dt else None, "_dt": dt,
                    "duration": f"{ms//60000}分钟" if ms else "", "link": r.get("trackViewUrl", ""),
                    "description": clean(r.get("description") or r.get("shortDescription") or "")})
    return out

def clean(desc):
    t = html.unescape(re.sub(r"<[^>]+>", " ", desc or ""))
    t = re.sub(r"\s+", " ", t).strip()
    return t[:1500]

def parse_feed(xml_bytes):
    root = ET.fromstring(xml_bytes)
    ch = root.find("channel")
    out = []
    for it in (ch.findall("item") if ch is not None else []):
        title = (it.findtext("title") or "").strip()
        pub = it.findtext("pubDate")
        try:
            dt = parsedate_to_datetime(pub) if pub else None
        except Exception:
            dt = None
        desc = it.findtext("{http://purl.org/rss/1.0/modules/content/}encoded") or it.findtext("description") or it.findtext("{http://www.itunes.com/dtds/podcast-1.0.dtd}summary") or ""
        dur = it.findtext("{http://www.itunes.com/dtds/podcast-1.0.dtd}duration") or ""
        link = it.findtext("link") or ""
        out.append({"title": title, "published": dt.isoformat() if dt else None, "_dt": dt, "duration": dur, "link": link, "description": clean(desc)})
    return out

def main():
    resolved = json.load(open(P("resolved.json"), encoding="utf-8")) if os.path.exists(P("resolved.json")) else {}
    state = json.load(open(P("state.json"), encoding="utf-8")) if os.path.exists(P("state.json")) else {}
    now = datetime.datetime.now(datetime.timezone.utc)
    default_since = now - datetime.timedelta(hours=36)
    today = now.astimezone(PT).date().isoformat()
    updates, problems = [], []
    for line in open(P("subscriptions.txt"), encoding="utf-8"):
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        name, _, hint = [x.strip() for x in line.partition("|")]
        info = resolved.get(name)
        try:
            if not info or (hint and info.get("hint") != hint):
                if hint.startswith("http"):
                    info = {"collectionName": name, "feedUrl": hint}
                elif hint.startswith("id"):
                    info = itunes_lookup(hint[2:])
                else:
                    info = itunes_search(name)
                if info:
                    info["hint"] = hint
                    resolved[name] = info
            if not info:
                problems.append({"show": name, "problem": "没在 Apple Podcasts 找到，需要手动补 RSS 地址"})
                continue
            try:
                eps = parse_feed(get(info["feedUrl"]))
            except Exception:
                if not info.get("collectionId"):
                    raise
                eps = itunes_episodes(info["collectionId"])
        except Exception as e:
            problems.append({"show": name, "problem": f"抓取失败：{type(e).__name__}"})
            continue
        since = datetime.datetime.fromisoformat(state[name]) if name in state else default_since
        new = [e for e in eps if e["_dt"] and e["_dt"] > since]
        latest = max((e["_dt"] for e in eps if e["_dt"]), default=None)
        if latest:
            state[name] = max(latest, since).isoformat()
        for e in sorted(new, key=lambda x: x["_dt"]):
            e.pop("_dt", None)
            updates.append({"show": name, "matched_as": info.get("collectionName"), **e})
        time.sleep(0.5)
    os.makedirs(P("updates"), exist_ok=True)
    fp = P("updates", f"{today}.json")
    if os.path.exists(fp):  # 同一天多次运行：合并，不丢之前抓到的
        old = json.load(open(fp, encoding="utf-8")).get("updates", [])
        seen = {(u["show"], u["title"]) for u in updates}
        updates = [u for u in old if (u["show"], u["title"]) not in seen] + updates
    out = {"date": today, "generated_at": now.isoformat(), "updates": updates, "problems": problems}
    json.dump(out, open(P("updates", f"{today}.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    json.dump(resolved, open(P("resolved.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    json.dump(state, open(P("state.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"{len(updates)} new episodes, {len(problems)} problems")

if __name__ == "__main__":
    main()
