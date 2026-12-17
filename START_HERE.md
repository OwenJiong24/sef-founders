# SEF 接班入口（v0.63 / QA4C 全书PDF候选）
G1已通过，无常规中间审批。先读qa/STATE.json、qa/STATUS.md、qa/DECISIONS.md、qa/QA4A_REPORT.md、CHECKPOINT.md，再读plan/01_charter.md至05_batch_template.md。以chapters/{zh,en}、assets、registry、appendices、lab、qa/capstone为有效源稿。禁止重跑历史draft/materialize.py、draft/cases.py、draft/appendices.py或旧增量更新器覆盖已深化源稿。

75章、416卡、104实验、433题/语言、56案例、247来源；QA1对账完成；QA2G当前120/120注册主张定向作者证据复核完成（旧SRC-019/149/132重定向，替代证据已复核）。QA3A/B修复C68/C70/C21/C26/C44；QA3C修复C52错误SKU与C72订单键冲突；51/51新指纹全量实验实际退出0。QA4A全446 SVG栅格化、浏览器几何筛查、433双语答案字面筛查、离线两视口三语言模式与交互、资产使用范围预检通过/处置；未完成全书独立审查或法律清权。

下一批QA4B：继续剩余技术、教学、双语语义及案例权利的逐项审查；图形接触表剩余抽样及图义；构建完整PDF/EPUB候选及独立答案册。真实origin持久化仍阻塞、独立专业审查尚未完成。先修实际问题并记录差异，不得把局部检查等同全书验收。历史问题清单中的早期数量和访问状态以当前报告为准。

构建：安装requirements.txt；python qa/reconcile_qa1.py；python qa/validate.py；python build.py；python qa/qa2_static.py；node qa/storage_qa2a.js；python qa/asset_preflight_qa2g.py。回归 python qa/regress_qa2.py（按指纹续跑）。QA4A脚本：python qa/answer_numeric_qa4a.py、python qa/render_all_qa4a.py、python qa/svg_geometry_qa4a.py、python qa/browser_qa4a_offline.py、python qa/qa4a_rights_inventory.py（额外依赖 Pillow、CairoSVG、Playwright、Chromium及CJK字体；真实URL与存储另测）。历史PDF/EPUB为分篇，不作定稿。

最新覆盖说明：v0.62 已完成双语分别独立的 EPUB、答案册 PDF/HTML 候选，详 `qa/QA4B_REPORT.md`。`python publish.py zh --epub-only`（en 同理），`--answers-only` 构建答案册，`python qa/publication_qa4b.py` 结构核验。依赖 Pandoc、WeasyPrint、lxml、PyMuPDF、Noto CJK 字体。下一 QA4C：全书 PDF 分段构建，检查 PDF/EPUB 实际渲染、链接及剩余专项语义与视觉/版权。旧版单次PDF构建200秒超时，不得标记完成。不要以 EPUB 候选的结构 PASS 代替 EPUBCheck 或设备验收。

最新覆盖说明：v0.63 已分段完成中文740页及英文878页全书PDF候选（75章、六附录、两毕业练习），全文PDF检查及1618页低分辨率栅格化通过。详 qa/QA4C_REPORT.md。构建 `python publish_pdf.py all`（可按语言单独执行，分段缓存可续跑）；复验 `python qa/publication_qa4c.py --raster`。旧v0.62 EPUB及答案册保持有效候选版本。下一 QA4D：剩余逐章语义、权利、逐页视觉/设备验证及独立审查；不扩大正文。

最新覆盖说明：v0.64 QA4D1 修复HTML毕业题卷/评分合同缺失及移动端进度；2,022 PDF内部链接标签与书签目标一致；27对fenced代码等义筛查、两EPUB顺序与题目覆盖、117答案册页及150命名目录链接验证通过。见qa/QA4D1_REPORT.md。下一QA4D2；未到最终作者验收。

最新覆盖说明：v0.65 QA4D2 修复7章直接前置登记与K59-01/02循环，416卡拓扑通过，19组SVG数字差异筛查处置；双语HTML/EPUB v0.65已重建。v0.63完整PDF仍有旧K59-01前置，下一QA4D3须同步PDF，继续剩余语义/视觉/权利和独立审查。75章独立审查队列全pending。详qa/QA4D2_REPORT.md。

最新覆盖说明：v0.66 QA4D3 已同步PDF/HTML/EPUB；全量逐页文本、链接与36dpi屏蔽指定区域差分通过，双语三格式2496条卡元数据一致。当前出版文件见exports/candidate/CURRENT_EDITION.json；旧候选保留为历史。下一QA4D4继续语义、图义、视觉、版权专项与实际未通过门禁清单，独立审查尚未实施。详qa/QA4D3_REPORT.md。

最新覆盖说明：v0.67 QA4D4 完成HTML/EPUB全文转写验证、65组表格数值筛查、7个规范交付哈希复核；源稿和v0.66出版候选不变。先读qa/QA4D4_REPORT.md与QA4D4_GATE_MATRIX.md，下一QA4D5真实逐章语义/图义审查及未通过门禁处置；独立审查仍未实施。

最新覆盖说明：v0.68 QA4D5完成C61–C63限定作者语义/图义复核，修复L63-02将调用者摘要当批准凭证的缺陷；51/51新指纹实际执行通过，全部正文及v0.66出版候选不变。真实origin仍被管理员阻止。详qa/QA4D5_REPORT.md；下一QA4D5B，独立审查仍未实施。

最新覆盖说明：v0.69 QA4D5B完成C59/C60/C64–C69限定实验契约复核，修复L66-02工作区与提交证据错绑；51/51新指纹执行通过，6幅C66图目视，出版v0.66不变。详qa/QA4D5B_REPORT.md。下一QA4D5C（C70–C75），独立审查及其他未完成门禁保持开放。

最新覆盖说明：v0.70 QA4D5C 全书104登记实验逐ID回归、两Java标本、C70–75限定复核及C75多退款覆盖修复。规范出版v0.66不变；完整阅读包另交付。先读qa/QA4D5C_REPORT.md与QA4D5C_GATE_MATRIX.md，剩余真实专业独立审查及未通过门禁按原合同处理。

最新覆盖说明：v0.71 EXT01 接收独立模型外审报告，修复三项工具链缺陷及SQLite生命周期，104/104登记实验与2 Java回归通过。优先读qa/EXT01_REPORT.md、EXT01_GATE_MATRIX.md、EXT01_NEXT_REVIEW_TASK.md。运行历史PDF同步构建器必须指定项目外新目录；实验runner默认输出临时目录，指定 --output-dir 时须位于项目外。当前仍未达最终门禁。
