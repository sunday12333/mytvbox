# mytvbox — 酷9/TVBox 直播源聚合（含港澳台）

自动从 GitHub **近 10 天内更新**的开源直播源仓库聚合、去重生成，并由 GitHub Actions 每日重建。

## 文件说明
| 文件 | 用途 |
|---|---|
| `live.txt` | 全量聚合（央视/卫视/地方/港澳台），TVBox·酷9 直读格式 |
| `hk_mo_tw.txt` | **港台澳专列**（凤凰/TVB/翡翠/明珠/东森/纬来/三立/TVBS 等） |
| `live.m3u` | M3U 格式，IPTV 播放器用 |
| `tvbox.json` | TVBox/酷9 直播接口包装 |
| `refresh.py` + `.github/workflows/refresh.yml` | 每日自动重建聚合 |

## 用法（酷9 / TVBox）
配置里「直播」填：
```
https://raw.githubusercontent.com/sunday12333/mytvbox/main/tvbox.json
```
国内访问 raw.githubusercontent 不稳定时可换 jsDelivr：
```
https://cdn.jsdelivr.net/gh/sunday12333/mytvbox@main/tvbox.json
```

## 上游来源（pushed ≤ 10 天）
- Supprise0901/TVBox_live · live.txt
- p11348/TVBox-Sources · output/live.txt
- LIUJEI/ZBTV · live/live.txt
- Cx4x/xdd (iptv-api fork) · output/result.txt
- alexyanghx/TV (iptv-api fork) · output/result.txt
- anbola/tvbox · lives/main.m3u

> 源为公开互联网采集，时效性强，部分链接失效属正常现象；Actions 每日自动重建。
