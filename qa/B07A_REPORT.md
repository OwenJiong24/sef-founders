# B07A 阶段报告 · v0.12 · 2026-12-13

基线：SEF_Project_v0.11_B06B.zip，SHA-256 `0945b6b7df7778597770aeac6a12dc16edab85c4d2a8bcb24bd4c926728f2411`；CRC检查通过；已读五份接班文件及编辑、验收合同。因本轮容量将B07拆分，本批完成C33/C34作者深化。

## 产出
- C33: 4851 Han / 2476 English，需求分类、决策表、独立验收、优先级与信息价值。C34: 4721 Han / 2460 English，业务规则到技术规格、历史承诺、双向追踪、测试预言与AI并行工作。其余146份章节源文件逐字节一致。全书34长章/41精简，150352 Han / 81584 English词形。
- 每章6题、3组原创双语SVG（总计新增8题、4组图，另2组图替换）。11新增双语知识卡，175/416；241缺卡。新增L33-02/L34-02。
- SRC-146（2020-11-03 GitLab公司文章，Validating the problem / solution / Introducing dedicated incidents）实读，新增CASE-G030、CL-043/044，现行手册SRC-023实读，时间分隔明确；SWEBOK V4主题搜索可见，直接打开未成功，全文核验保留。无新第三方图片；原文截图只链接。案例附录继承内容与注册表并非完全同步，例如CASE-G029在注册表但不在旧案例附录，终审需核对；本批G030已加入双语附录。
- 修复读者目录的历史误分类：由registry/chapters.tsv状态生成标签，C27–C34正确标为深化稿，样章保留。

## 实际 QA
- `python registry/cards/materialize_b07a.py`：11卡生成，ID、关联、来源检查通过。
- `python qa/validate.py`：通过，75章、416概念、146来源、31案例记录、44主张、272题、141语义图，见qa/validate_v012.log。仅结构配对非独立语义审校。
- `for f in lab/*.py; do python "$f"; done`：退出0，见qa/labs_v012.log。L33-02：10个预期场景通过，零运费正确，真假值缺陷变成500，暂停保持草稿。L34-02：SQLite 3.46.1，错误结果A/B均14，正确A=30、B=14；删除/更新历史政策两项被阻止，其他买家查不到订单，时间边界[False,True,True,False,False]。教学纯函数及内存SQLite，无真实网络、身份、图片、支付、生产数据或迁移。历史Java未重跑。
- 12幅SVG解析、CairoSVG渲染及双语缩略图目视通过；qa/b07a_figures_zh.png、qa/b07a_figures_en.png。未检查全部旧图。
- `python draft/appendices.py; python build.py`成功，整书HTML 3376942字节；75章DOM、12幅目标图和目录状态检查通过。未重导PDF/EPUB。
- `timeout 30s python qa/browser_test_b07a.py`的日志打印PASS，覆盖语言、测验、缩放、搜索、已读计数、12幅图解码、1440桌面及390移动端宽度、无脚本异常；外层执行工具超时，未确认完整进程清洁退出，不标为完整浏览器通过。跨会话存储及全书人工交互待测。
- 未进行独立专家或独立模型审查，不标ACCEPTED。未执行最终出版门禁。现有深度、证据、第三方素材许可、旧图和卡片缺口保留。

下一批 B07B C35–37，随后B08–B14，不需常规人工审批。
