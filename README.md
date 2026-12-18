# BanG Dream! 角色生日祝福语音关系图

把 B 站 UP 主整理发布的《BanG Dream! 少女乐团派对》国服角色生日祝福语音，逐条转录成「寿星 — 祝福者 — 语音内容 — 来源链接」结构化数据，并做成可交互的生日祝福关系云图、数据表、榜单海报与可复现的数据处理脚本。

> 非官方粉丝整理 · 统计快照 2026-12-16 · 范围：8 支乐队 × 5 人 = 40 位角色

<p align="center">
  <a href="deliverables/%E5%88%86%E4%BA%AB%E5%9B%BE/00_%E5%B0%81%E9%9D%A2.png"><img src="deliverables/%E5%88%86%E4%BA%AB%E5%9B%BE/00_%E5%B0%81%E9%9D%A2.png" alt="封面：BanG Dream! 谁是生日祝福臭dd？！" width="560"></a>
</p>

## 分享海报

> 5 张 2400×3000 竖版海报，点击图片查看原图。源文件在 [`deliverables/分享图/`](deliverables/分享图/)，由 `make_share.py` / `make_cover.py` 生成。

<table>
<tr>
<td align="center" width="50%"><a href="deliverables/%E5%88%86%E4%BA%AB%E5%9B%BE/01_%E4%B8%87%E7%A3%81%E7%8E%8B%E6%A6%9C_vs_%E6%B5%B7%E7%8E%8B%E6%A6%9C.png"><img src="deliverables/%E5%88%86%E4%BA%AB%E5%9B%BE/01_%E4%B8%87%E7%A3%81%E7%8E%8B%E6%A6%9C_vs_%E6%B5%B7%E7%8E%8B%E6%A6%9C.png" alt="01 万磁王榜 vs 海王榜" width="460"></a><br><b>01 万磁王榜 vs 海王榜</b><br><sub>收到 / 送出祝福语音条数 TOP 12</sub></td>
<td align="center" width="50%"><a href="deliverables/%E5%88%86%E4%BA%AB%E5%9B%BE/02_%E7%A4%BE%E4%BA%A4%E6%A6%9C_vs_%E5%86%85%E5%90%91%E6%A6%9C.png"><img src="deliverables/%E5%88%86%E4%BA%AB%E5%9B%BE/02_%E7%A4%BE%E4%BA%A4%E6%A6%9C_vs_%E5%86%85%E5%90%91%E6%A6%9C.png" alt="02 社交榜 vs 内向榜" width="460"></a><br><b>02 社交榜 vs 内向榜</b><br><sub>祝福关系覆盖的乐队数（8 点阵，含本团）</sub></td>
</tr>
<tr>
<td align="center" width="50%"><a href="deliverables/%E5%88%86%E4%BA%AB%E5%9B%BE/03_%E4%B8%BB%E5%94%B1%E7%A4%BE%E4%BA%A4%E5%8A%9B_vs_%E4%B9%90%E9%98%9F%E5%B9%B3%E5%9D%87%E7%A4%BE%E4%BA%A4%E5%8A%9B.png"><img src="deliverables/%E5%88%86%E4%BA%AB%E5%9B%BE/03_%E4%B8%BB%E5%94%B1%E7%A4%BE%E4%BA%A4%E5%8A%9B_vs_%E4%B9%90%E9%98%9F%E5%B9%B3%E5%9D%87%E7%A4%BE%E4%BA%A4%E5%8A%9B.png" alt="03 主唱社交力 vs 乐队平均社交力" width="460"></a><br><b>03 主唱社交力 vs 乐队平均社交力</b><br><sub>跨团好友数口径：8 位主唱与 8 支乐队均值</sub></td>
<td align="center" width="50%"><a href="deliverables/%E5%88%86%E4%BA%AB%E5%9B%BE/04_%E5%90%84%E5%9B%A2%E6%9C%80%E7%A4%BE%E7%89%9B_vs_%E6%9C%80%E5%86%85%E5%90%91.png"><img src="deliverables/%E5%88%86%E4%BA%AB%E5%9B%BE/04_%E5%90%84%E5%9B%A2%E6%9C%80%E7%A4%BE%E7%89%9B_vs_%E6%9C%80%E5%86%85%E5%90%91.png" alt="04 各团最社牛 vs 最内向" width="460"></a><br><b>04 各团最社牛 vs 最内向</b><br><sub>每支乐队内部跨团好友数的最高分与最低分</sub></td>
</tr>
</table>

## 数据速览

| 指标 | 数值 |
|---|---:|
| 来源视频 | 39 期（青青叶摩卡 23 期 + 小鹰天狼 16 期，其中冰川双子合期、丸山彩为 2025 替代） |
| 寿星覆盖 | 40 / 40 |
| 祝福语音 | 461 条（他人祝福 421 + 寿星本人 40） |
| 有向关系 | 420 条（千早爱音→要乐奈 有 2 条语音） |
| 无向连线 / 双向互祝 | 233 组 / 187 对 |
| 收到合计 = 送出合计 | 421 = 421 |
| 缺失寿星 | 0 |

纳入乐队：Poppin'Party、Afterglow、Roselia、Hello, Happy World!、Pastel*Palettes、Morfonica、RAISE A SUILEN、MyGO!!!!!。
梦限大 MewType、millsage、一家 Dumb Rock! 及其他企划不在统计范围；Ave Mujica 按需求未纳入。

## 交付物

- `deliverables/角色生日祝福关系云图.html` — 交互式关系云图（40 节点、8 支乐队配色；双向互祝高亮；点击角色查看收到/送出的祝福语音与 B 站时间戳链接；内置「缺失与覆盖核对 / 来源视频 / 方法 / 全部祝福明细」）
- `deliverables/角色生日祝福语音数据.xlsx` — 6 个工作表：说明与统计、祝福明细（461 行）、角色统计（40 行）、双向关系（187 行）、缺失与覆盖、来源视频（39 行）
- `deliverables/数据来源与缺失清单.md` — 口径说明、覆盖率核对、39 期来源视频清单与缺失说明
- `deliverables/分享图/` — 2400×3000 分享用榜单海报 5 张：
  - `00_封面.png`
  - `01_万磁王榜_vs_海王榜.png`（收到 / 送出祝福语音条数 TOP 12）
  - `02_社交榜_vs_内向榜.png`（祝福关系覆盖的乐队数，含本团，满值 8 支）
  - `03_主唱社交力_vs_乐队平均社交力.png`
  - `04_各团最社牛_vs_最内向.png`

## 口径要点

1. **关系**：A 在 B 的生日视频中送出祝福语音记作 A → B；寿星本人在自己视频里的台词只作自祝记录，不计关系。
2. **双向**：A → B 且 B → A。全局收到合计与送出合计必然相等（均为 421）；个体收 / 送数不同是因为每期受邀祝福者阵容不同。
3. **奥泽美咲 / 米歇尔**：同一角色（米歇尔为美咲的玩偶熊艺名），合并为一个节点，米歇尔台词按本人处理。
4. **丸山彩**：快照日 2026-12-27 生日未到，按「2026 没有的用 2025 年」使用 2025-12-27 生誕祭语音（`BV14xBqByE1o`），数据中标记「2025替代」。
5. **转录**：语音内容转录自视频画面中的简体中文游戏字幕，不是日文听写。
6. **社交力（榜单海报）**：跨团好友数 = 收到的 + 送出的祝福中，本团以外去重好友人数；同分依次比较互动总次数（收+送）、覆盖外团数、双向对数。主唱指户山香澄、美竹兰、凑友希那、弦卷心、丸山彩、仓田真白、和奏瑞依、高松灯。

## 目录结构

```
deliverables/          成品：HTML 云图 / XLSX / Markdown 报告 / 分享图
share_src/             海报与封面的 HTML 源（2400×3000 截图前）
data/final.json        清洗后的 461 条语音明细
data/web_data.json     云图与榜单使用的派生数据（节点、关系、统计）
build_data.py          dataset_source.py + dataset_xy.py + missing_data.py → final.json
build_web_data.py      final.json → web_data.json
build_docs.py          web_data.json + web_template.html → 云图 HTML / 报告 MD
build_xlsx.py          web_data.json → XLSX
make_share.py          4 张榜单海报（榜单、配色、排版）
make_cover.py          封面图
render_share.py        Playwright 批量截图
dl_*.py slides*.py ocr_*.py xy_*.py vision_ocr.swift   视频下载、抽帧、画面字幕 OCR / 人工核验辅助脚本
```

## 复现

仅重新生成成品（不需要视频）：

```bash
python3 build_web_data.py
python3 build_docs.py
python3 build_xlsx.py
python3 make_share.py && python3 make_cover.py
python3 render_share.py
```

依赖：Python 3、`openpyxl`、`playwright`（Chromium）。

完整采集流程需要自行准备 B 站登录 Cookie 与 ffmpeg / yt-dlp，原始视频与抽帧文件（约 1.1 GB）未随仓库发布；`data/final.json` 已保留全部转录结果，可直接重算后续成品。

## 来源与声明

- 主要来源：Bilibili UP 主「青青叶摩卡」《合集·生日》<https://space.bilibili.com/662911694/lists?sid=8438469>（21 期）及同 UP 合集外 2 期；UP 主「小鹰天狼」16 期（含丸山彩 2025 替代 1 期）。逐条 BV 号、时间戳见 XLSX 与 Markdown 报告。
- 语音字幕、角色与作品相关权利归原作者及版权方所有；本仓库仅为粉丝向数据整理与可视化，非商业用途。如相关版权方或 UP 主要求，可删除对应内容。
