# mytvbox — 酷9/TVBox 直播源聚合（含港澳台）

自动从 GitHub **近 10 天内更新**的开源直播源仓库聚合、去重生成，并由 GitHub Actions 每日重建。

## 文件说明
| 文件 | 用途 |
|---|---|
| `live.txt` | 全量聚合（央视/卫视/地方/港澳台），TVBox·酷9 直读格式 |
| `hk_mo_tw.txt` | **港台澳专列**（凤凰系、TVB翡翠/明珠/J2/ViuTV、东森/纬来/三立/TVBS/HK开电视/CCTV+等） |
| `live.m3u` | m3u 版（PotPlayer/VLC/MPV 通用） |
| `tvbox.json` | TVBox 直播接口包装，填一个地址即可 |
| `refresh.py` + `.github/workflows/refresh.yml` | 每日自动重建脚本与 Actions |

## 用法（酷9 / TVBox）
直播接口填：

```
https://raw.githubusercontent.com/sunday12333/mytvbox/main/live.txt
```

只要港台澳频道：

```
https://raw.githubusercontent.com/sunday12333/mytvbox/main/hk_mo_tw.txt
```

国内访问 raw.githubusercontent 不稳时，可换 jsDelivr CDN：

```
https://cdn.jsdelivr.net/gh/sunday12333/mytvbox@main/live.txt
```

## 上游来源（近10天内有 push）
- Supprise0901/TVBox_live — live.txt
- p11348/TVBox-Sources — output/live.txt
- anbola/tvbox — lives/mainlives.txt
- LIUJEI/ZBTV — 2529zb.txt
- Cx4x/xdd — output/result.txt（iptv-api 产物）
- alexyanghx/TV — output/result.txt（iptv-api 产物）

来源清单见 `sources.json`。GitHub Actions 每天 UTC 01:00 重新拉取、去重、提交，保证源始终来自近 10 天活跃仓库。

## EPG
搭配 `https://raw.githubusercontent.com/fanmingming/live/main/e.xml`（在 tvbox.json 已内置）。

> 直播流稳定性由上游决定，失效属正常现象；Actions 每日重建会自动剔除已消失的上游条目。
