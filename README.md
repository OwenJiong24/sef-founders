# SEF · AI 时代非技术创始人的软件工程知识体系

**开始读：[https://OwenJiong24.github.io/sef-founders/](https://OwenJiong24.github.io/sef-founders/)** —— 点开即读全书；或下载 [reader.html](reader.html) 本地打开。
*Read it: [https://OwenJiong24.github.io/sef-founders/](https://OwenJiong24.github.io/sef-founders/) — one click opens the whole book; or download [reader.html](reader.html) and open it locally.*

一句话：75 章双语正文（中英各自独立成文）· 416 知识卡 · 104 登记实验 · 433 题/语言 · 56 案例 · 247 来源；**v0.66 出版候选**（仓 v0.71-EXT01，快照 2026-12-17）。

## 阅读与下载 / Read & download

| 件 | 字节 | SHA-256（前 16） | 链接 |
|---|---|---|---|
| reader.html 全书阅读稿（自包含，446 图全内嵌） | 6,490,688 | `3f7d1d69691d6c89…` | [在线](https://OwenJiong24.github.io/sef-founders/reader.html) · [release](https://github.com/OwenJiong24/sef-founders/releases/download/v0.71-EXT01/reader.html) |
| SEF_v0.66_candidate_ZH.pdf | 15,952,061 | `85bca79a3f78d6d6…` | [release](https://github.com/OwenJiong24/sef-founders/releases/download/v0.71-EXT01/SEF_v0.66_candidate_ZH.pdf) |
| SEF_v0.66_candidate_EN.pdf | 12,086,620 | `5dcbbfa9b6502d69…` | [release](https://github.com/OwenJiong24/sef-founders/releases/download/v0.71-EXT01/SEF_v0.66_candidate_EN.pdf) |
| SEF_v0.66_candidate_ZH.epub | 1,180,557 | `dd2e28b59629d0ab…` | [release](https://github.com/OwenJiong24/sef-founders/releases/download/v0.71-EXT01/SEF_v0.66_candidate_ZH.epub) |
| SEF_v0.66_candidate_EN.epub | 1,101,369 | `4ab66445d02d040a…` | [release](https://github.com/OwenJiong24/sef-founders/releases/download/v0.71-EXT01/SEF_v0.66_candidate_EN.epub) |

全哈希与出处见 [封面页](https://OwenJiong24.github.io/sef-founders/) 与 `exports/candidate/CURRENT_EDITION.json`；下载页汇总在 [release v0.71-EXT01](https://github.com/OwenJiong24/sef-founders/releases/tag/v0.71-EXT01)。

## 核对 / Verify

- `SHA256SUMS.txt`：1,775 行逐文件哈希（= 树 1,776 − 自身）。
- 阅读稿自包含：446/446 幅图为 `data:` URI，零外部 link/script/style（2026-12-17 扫描）。
- 推送与远端核对：`git ls-remote` == 本地 head；release 件哈希 = `CURRENT_EDITION.json`。

## 结构 / Layout

| 路径 | 内容 |
|---|---|
| `index.html` · `reader.html` | 书封面页（Pages）与全书阅读稿 |
| `chapters/{zh,en}/` | 75 章双语正文 |
| `appendices/` | 案例 / 实验 / 索引 / 知识卡 / 来源 / 答案册（双语） |
| `assets/` | 原创 SVG 图形与生成脚本 |
| `lab/` · `qa/` | 教学实验；QA 报告、门禁矩阵、实验日志、capstone |
| `registry/` | 章 / 源 / 卡注册表（TSV） |
| `exports/` | 出版候选（PDF / EPUB / HTML）与 `CURRENT_EDITION.json` |
| `plan/` · `START_HERE.md` · `CHECKPOINT.md` | 章程、编辑规范、接班入口与当前门禁 |

## 状态 / Status

出版候选，非定稿：75 章独立审查、权利清权与最终视觉验收仍是开放门禁（`qa/EXT01_GATE_MATRIX.md`）。书封面只放阅读与下载；过程证据（qa / registry / plan）在仓里作为可复算的第二面。

## 许可 / License

双许可：代码 / 脚本 / 实验 **MIT**；正文 / 图 / 出版候选 / QA 证据 **CC-BY-4.0**。归属表见 [LICENSE](LICENSE)。

*English: the reader is one self-contained HTML file (all 446 figures embedded); the book-page and release carry every download with its size and SHA-256. Candidate edition — independent review and rights clearance remain open gates.*