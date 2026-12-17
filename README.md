# SEF · Software Engineering for Non-Technical Founders in the AI Era

《AI 时代非技术创始人的软件工程知识体系》 · *Software Engineering for Non-Technical Founders in the AI Era*

Bilingual (zh/en) textbook source snapshot — 75 chapters · 416 knowledge cards ·
104 labs · 433 quizzes per language · 56 cases · 247 sources.
Snapshot version **v0.71-EXT01** (2026-12-17).

## Start here / 接班入口

- `START_HERE.md` — handoff entry: gate status, build & regression commands
- `CHECKPOINT.md` — current gate
- `qa/STATE.json`, `qa/STATUS.md` — QA state machine and batch history
- `plan/01_charter.md` … `plan/05_batch_template.md` — charter and editorial norms

## Layout / 结构

| Path | Content |
|---|---|
| `chapters/{zh,en}/` | 75-chapter body, C01–C75, bilingual independent text |
| `appendices/` | cases / labs / answers / index / cards / sources (bilingual) |
| `assets/` | original SVG figures (+ `generators/` source scripts) |
| `lab/` | executable teaching labs (Python) |
| `qa/` | QA scripts, batch reports, logs, contact sheets, capstone exams |
| `registry/` | chapter / source / knowledge-card registries (TSV) |
| `exports/` | publication candidates (PDF / EPUB / HTML) + `CURRENT_EDITION.json` |
| `reader.html` | self-contained offline bilingual reader (build artifact) |
| `build.py` · `publish.py` · `publish_pdf.py` | reader build and publication scripts |
| `SHA256SUMS.txt` | full-tree snapshot manifest (1775 files, excluding itself) |

## Build / 构建

See `START_HERE.md` §构建. Core dependencies in `requirements.txt`
(`markdown-it-py`, `beautifulsoup4`, `cryptography`). Publication candidates
additionally need Pandoc, WeasyPrint, lxml, PyMuPDF, Playwright/Chromium and
Noto CJK fonts (per the QA reports).

## Status / 状态

Publication **candidate**, not a final edition: independent expert review,
rights clearance and final visual acceptance remain open gates
(see `qa/EXT01_GATE_MATRIX.md` and `CHECKPOINT.md`).

## License / 许可

Dual license / 双许可:

- **Code / scripts / labs / generators** → [MIT](LICENSE)
- **Content** (chapters, appendices, figures, exports, reader, QA evidence, docs) → [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/)