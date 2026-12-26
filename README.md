# mytvbox — 酷9/TVBox 直播源聚合（含港澳台）

自动从 GitHub 近 10 天内更新的开源直播源仓库聚合、去重生成。每天定时重建一次，无变化不产生提交。

## 文件说明
- `live.txt` — 全量聚合（央视/卫视/地方/港澳台），TVBox·酷9 直读格式，约 5.5k 频道条目
- `hk_mo_tw.txt` — 港台澳专列（凤凰/TVB/翡翠/明珠/东森/纬来/三立/TVBS 等）
- `live.m3u` — M3U 格式（IPTV 播放器用）
- `tvbox.json` — TVBox/酷9 直播接口包装
- `sources.json` — 上游来源清单

## 上游来源（pushed ≤ 10 天）
| 仓库 | 文件 |
|---|---|
| Supprise0901/TVBox_live | live.txt |
| p11348/TVBox-Sources | output/live.txt |
| anbola/tvbox | lives/main.m3u |
| LIUJEI/ZBTV | live/live.txt |
| Cx4x/xdd (iptv-api fork) | output/result.txt |
| alexyanghx/TV (iptv-api fork) | output/result.txt |

## 用法（酷9 / TVBox）
直播接口填：
```
https://raw.githubusercontent.com/sunday12333/mytvbox/main/tvbox.json
```
国内访问 raw.githubusercontent 不稳定时可换 jsDelivr：
```
https://cdn.jsdelivr.net/gh/sunday12333/mytvbox@main/tvbox.json
```

> 源为公开互联网采集，时效性强，失效属正常现象。
