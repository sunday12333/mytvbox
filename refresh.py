#!/usr/bin/env python3
# mytvbox 聚合脚本：从近10天内更新的上游直播源仓库拉取、去重、生成 live.txt / hk_mo_tw.txt / live.m3u
import json, re, sys, datetime, urllib.request

def fetch(url):
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        return urllib.request.urlopen(req, timeout=60).read().decode("utf-8", "ignore")
    except Exception as e:
        print(f"WARN fetch fail {url}: {e}", file=sys.stderr)
        return ""

def parse_txt(text):
    # 格式: 频道名,URL  +  #genre# 分组行
    out = []
    genre = "未分类"
    for line in text.splitlines():
        line = line.strip()
        if not line: continue
        m = re.match(r"^(.*?),(?:#genre#|#m3u#)", line)
        if m:
            genre = m.group(1).strip() or "未分类"
            continue
        if line.startswith("#"): continue
        m = re.match(r"^(.+?),(https?://\S+)$", line)
        if m:
            out.append((genre, m.group(1).strip(), m.group(2)))
    return out

def parse_m3u(text):
    out = []
    group = "未分类"
    name = None
    for line in text.splitlines():
        line = line.strip()
        if line.startswith("#EXTINF"):
            g = re.search(r'group-title="([^"]*)"', line)
            if g: group = g.group(1) or "未分类"
            n = re.search(r",([^\r\n]+)$", line)
            name = (n.group(1).strip() if n else None)
        elif line and not line.startswith("#") and name:
            out.append((group, name, line))
            name = None
    return out

HMT_PAT = re.compile(r"(港台|港澳|香港|澳门|台湾|HK|MO|TW|Macau|Taiwan|Hong ?Kong)", re.I)
CHANNELS = []

def add(genre, name, url):
    CHANNELS.append({"genre": genre.strip() or "未分类", "name": name.strip(), "url": url})

# 上游来源（近10天内有 push）
sources = [
    ("Supprise0901/TVBox_live", "live.txt", "txt"),
    ("p11348/TVBox-Sources", "output/live.txt", "txt"),
    ("LIUJEI/ZBTV", "live/live.txt", "txt"),
    ("Cx4x/xdd", "output/result.txt", "txt"),
    ("alexyanghx/TV", "output/result.txt", "txt"),
    ("anbola/tvbox", "lives/main.m3u", "m3u"),
]

for repo, path, fmt in sources:
    for br in ("HEAD", "main", "master"):
        t = fetch(f"https://raw.githubusercontent.com/{repo}/{br}/{path}")
        if t and len(t) > 1000: break
    if not t: continue
    items = parse_txt(t) if fmt == "txt" else parse_m3u(t)
    for g, n, u in items:
        add(g, n, u)

# 去重 (name,url)
seen = set()
uniq = []
for c in CHANNELS:
    key = (c["name"], c["url"])
    if key not in seen:
        seen.add(key)
        uniq.append(c)

# 输出 live.txt（TVBox/酷9 格式）
by_genre = {}
for c in uniq:
    by_genre.setdefault(c["genre"], []).append(c)
lines = []
for g, cs in sorted(by_genre.items()):
    lines.append(f"{g},#genre#")
    for c in cs:
        lines.append(f"{c['name']},{c['url']}")
open("live.txt", "w", encoding="utf-8").write("\n".join(lines) + "\n")

# 输出 hk_mo_tw.txt（港台澳专列）
hmt = [c for c in uniq if HMT_PAT.search(c["genre"]) or HMT_PAT.search(c["name"])]
lines = ["港台澳,#genre#"]
for c in sorted(hmt, key=lambda x: x["name"]):
    lines.append(f"{c['name']},{c['url']}")
open("hk_mo_tw.txt", "w", encoding="utf-8").write("\n".join(lines) + "\n")

# 输出 live.m3u
out = ["#EXTM3U"]
for c in uniq:
    out.append(f'#EXTINF:-1 group-title="{c["genre"]}",{c["name"]}')
    out.append(c["url"])
open("live.m3u", "w", encoding="utf-8").write("\n".join(out) + "\n")

# manifest
mani = {
    "updated": datetime.date.today().isoformat(),
    "window_days": 10,
    "stats": {"total_entries": len(uniq), "hmt_entries": len(hmt),
              "genres": len(by_genre), "unique_channels": len(set(c["name"] for c in uniq))},
    "sources": [{"repo": r, "file": p} for r, p, _ in sources],
}
open("manifest.json", "w", encoding="utf-8").write(json.dumps(mani, ensure_ascii=False, indent=2))
print(json.dumps(mani["stats"], ensure_ascii=False))
