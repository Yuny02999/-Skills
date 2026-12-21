---
name: hangche-hengping-report
description: 生成【行车横评】智驾对标报告（飞书云文档 + 3 张配图 + 嵌入 KPI 表），版式与文风 1:1 复刻《【行车横评】主线V4.1与FSD V14-广深-202612》。当用户要求“生成/写行车横评报告”“行车对标报告”“主线VX.X与FSD VXX 横评”“广深（深圳/广州）城区+高快月度对标报告”，或给出 KPI 指标统计表、专项测试记录、BI 缺陷列表、对标路线并要求按模板出报告时使用。产出固定五章：1 对标方案、2 主观评价（含拟人化用户画像、专项场景产品评价）、3 客观评价、4 高优TOP问题、5 附录。
---

# 行车横评报告生成

把一期智驾对标测试（蓝山 C01T · 主线 vs 特斯拉 Model 3 · FSD，城区 + 高快）的数据，做成公司标准【行车横评】飞书云文档。

**一件成品 = 1 篇飞书云文档 + 3 张 PNG 配图 + 1 张嵌入 KPI 表**，结构与文风必须和基准报告《【行车横评】主线V4.1与FSD V14-广深-202612》一致。

## 交付物

| 产物 | 文件名 | 说明 |
|---|---|---|
| 指标看板图 | `charts/03_城区与高快NOA_MPCI_MPI对比.png` | 首屏 callout 下方（脚本渲染） |
| 用户画像图 | `charts/01_用户画像_特斯拉_vs_蓝山C01T.png` | 2 主观评价 callout 下方（脚本渲染） |
| 客观评价图 | `charts/02_客观评价_接管指标对比.png` | 3 客观评价 首图（脚本渲染） |
| 报告文档 | 飞书云文档，标题 `【行车横评】{自家版本}与{竞品版本}-{区域}-{年月}` | `lark-cli docs +create --doc-format xml` |
| 嵌入 KPI 表 | 文档内 `<sheet type="blank"/>` | 创建后写入 8 列汇总表 |

## 参考文件（按需读，别一次全塞进上下文）

| 文件 | 什么时候读 |
|---|---|
| `references/report-template.md` | **写文档前必读**：五章完整 XML 模板、列宽、合并规则、占位符填写说明 |
| `references/writing-style.md` | **写任何文字前必读**：文风总纲、各节句式、拟人画像写法、高频词、原文 few-shot、正反例 |
| `references/data-mapping.md` | 取数与拼 `report_data.json` 时：KPI 表版式、字段口径、JSON schema、样例 token |
| `references/feishu-xml.md` | 拼 XML 不确定语法时：callout / 表格 rowspan / bookmark / cite / figure / sheet 速查 |
| `references/sample_report_data.json` | 想试跑脚本或对照数据格式时（基准报告真实数据） |
| `references/examples/*.png` | 想看 3 张成品的版式对照时（若该目录下没有图，用 `references/sample_report_data.json` 跑一遍脚本即可生成） |
| `lark-doc` 技能（`SKILL.md` + `references/lark-doc-create-workflow.md`、`lark-doc-xml.md`） | 创建飞书文档前**必须**按它走 |

## 输入核对（开工前 1 分钟）

从用户消息、附件、链接里找齐；找不到的去数据源里取（见 `data-mapping.md`）；仍缺就问用户或留占位，**绝不编造数字、链接、排名、结论**。

1. **基本信息**：自家版本（如 主线V4.1）、竞品版本（如 FSD V14.3.8）、区域（广深）、年月（202612）；对标车辆及版本表、对标时间及路线表。
2. **KPI 数据**：城区 / 高快 的 `汇总` 表（MPCI、MPI 及分类明细、里程）+ 分段原始表（接管四类次数、紧急接管场景）。
3. **专项素材**：倒车博弈 / 行泊一体 / 靠边停车 / 单多把掉头 / 竞品亮眼场景 —— 实测排名、综合评价、每车场景表现、视频或诊断/缺陷链接。
4. **高优 TOP 问题**：BI 面板缺陷列表链接 + 各缺陷（大类、小类、链接标题、优先级、负责人、排期）。
5. **附录**：6 篇相关文档（当期 token）+ 资源分配表（安全员、测试同学、相机、对讲机）。
6. **画像文案**：两车人设名、两段描述、金句、适合谁（按 `writing-style.md` §2.3 写）。

## 工作流

### Step 1 · 读材料、对口径

- 读 `data-mapping.md`，按表把用户给的链接/附件归位到各章节。
- KPI 表用 `lark-cli sheets +csv-get --url "<KPI wiki 链接>" --sheet-name "汇总" --as user --output-path ./work/kpi_汇总.json` 取数（结果写进 JSON，CSV 文本是其中一个字段；分段原始表同理，换 `--sheet-name`）。
- 专项材料直接读对应飞书文档（`lark-doc` 的 `docs +fetch`）；视频/缺陷链接只用材料里真实出现的。
- 口径自检：`MPCI = 里程 ÷ 紧急接管次数`，`MPI = 里程 ÷ 所有接管次数`；城区里程、高快里程在 1.2 表、图 03、客观评价图、KPI 表里必须一致。

### Step 2 · 生成 3 张配图

1. 在报告工作目录写 `report_data.json`（`kpi_dashboard` / `objective_eval` / `persona_cards` 三段，schema 和字段来源见 `data-mapping.md` §2–3）。
2. 运行：

```bash
python3 <本技能目录>/scripts/render_charts.py --data ./report_data.json --outdir ./charts
```

3. 用 Read 打开 3 张图核对：数字与 KPI 表一致、文案正确、版式无溢出/截断。需要局部重渲染加 `--only kpi,objective,persona`。

### Step 3 · 写 report.xml

- 先读 `report-template.md`，按第 1~6 节逐段复制模板并替换占位符；文字按 `writing-style.md` 写；语法按 `feishu-xml.md` 核对。
- 草稿写到工作目录 `report.xml`（纯 XML，从 `<title>` 开始，UTF-8，不要 Markdown 代码围栏）。
- 涉及视频时先把 mp4 放到 `./videos/`，XML 用 `path="@./videos/xx.mp4"`；已有 token 的视频用 `<source token="…" name="…"/>`。
- 写完自查：标题层级连续（h1→h2→h3→h4）、表格行数/rowspan 对齐、空单元格 `<p></p>`、`&`/`->` 转义。

### Step 4 · 创建飞书文档

按 `lark-doc` 技能的创建工作流（`docs +create`）执行：

```bash
cd <report_workdir>
lark-cli docs +create --doc-format xml --content @./report.xml --as user
```

- 检查返回 `ok=true`、`warnings` 为空/可接受；记下 `data.document.url`、`document_id`，以及 `data.document.new_blocks` 里 `block_type == "sheet"` 的 `block_token`。
- 若创建失败：按报错修 XML（常见：callout 里放了 img/table、标题跳级、rowspan 行数不对、cite 解析失败 → 改用 `<a>`），修完再建，不要重复建多篇。

### Step 5 · 写入嵌入 KPI 表

- 用 `sheet` 技能 / `lark-cli sheets` 往 `block_token` 对应的电子表格写 8 列汇总表（`城区指标` A–D + `高快指标` E–H，结构见 `data-mapping.md` §2 末尾）。
- 写完读回确认：行列数、表头、里程行正确即可；写不进去时改用原生 8 列 HTML 表格替代，并在回复里说明。

### Step 6 · 自检并交付

逐条对照下面清单；然后用 `present_files` 交付文档链接（可顺带 3 张图）。最终回复用 3~6 行说明：报告标题、核心结论（1 句数据 + 1 句功能专项）、文档已生成。

## 文档骨架（顺序与编号必须一致）

```
【行车横评】{主线版本}与{竞品版本}-{区域}-{年月}
💡 callout：行车性能（城区MPCI/城区MPI 蓝色 + 高快MPCI/高快MPI 绿色）+ 功能专项（3 条）
🖼 03_城区与高快NOA_MPCI_MPI对比.png
1. 对标方案
  1.1 对标车辆及版本        3 列：对比项 | 蓝山 C01T | 特斯拉 Model 3
  1.2 对标时间及路线        6 列：日期 | 道路类型 | 对标路线 | 城市/省份 | 里程 | 重点测试内容
2. 主观评价
  💡 callout：城区（数据总评 + 3 条）＋ 高速（数据总评 + 3 条）
  🖼 01_用户画像_特斯拉_vs_蓝山C01T.png
  2.1 主观评价总览（补位的 h2）
    2.1.1 主观评价数据看板     原样例为空标题占位
    2.1.2 专项场景产品评价
      1. 倒车博弈相关          quote + 子场景（实测排名 / 综合评价 + 3 列表）
      2. 行泊一体              实测排名 + quote + 起点/终点/地库园区闸机漫游专项
      3. 靠边停车              实测排名 + 综合评价 + 3 列表
      4. 单/多把掉头           实测排名 + 综合评价 + 3 列表
      5. 特斯拉FSD亮眼场景     4 列：车型及版本 | 功能 | 场景表现 | 视频/缺陷
3. 客观评价
  🖼 02_客观评价_接管指标对比.png
  <sheet> 汇总 KPI 表（8 列）
4. 高优TOP问题
  quote：问题视图：BI面板-缺陷列表
  4.1 蓝山-{主线4.1}-行车      7 列：问题大类 | 问题小类 | 飞书链接 | 诊断分析 | 优先级 | 负责人 | 优化排期
  4.2 蓝山-{主线4.1}-专项      7 列（同构）
5. 附录
  5.1 附录资料（补位的 h2）
    5.1.1 ~ 5.1.6 相关文档 cite
    5.1.7 测试&安全员资源协调及分配表   7 列：车型及版本 | 车辆资源 | 车辆地点 | 安全员 | 测试同学 | 运动相机 | 对讲机
```

## 硬性规则

**格式**
- 标题：`【行车横评】{自家版本}与{竞品版本}-{区域}-{年月}`，例：`【行车横评】主线V4.1与FSD V14-广深-202612`。
- `h1/h2/h3` 全部 `seq="auto"` 自动编号，不手写编号；`h4` 手写 `1.`~`5.`。层级必须连续（h1→h2→h3→h4）。
- 两个 callout（首屏摘要、主观评价）都用 `emoji="💡" background-color="light-purple" border-color="purple"`；首屏「城区」两行 `<span text-color="blue">`，「高快」两行 `<span text-color="green">`。
- 表头浅灰底 `light-gray`；列宽照 `report-template.md` 的 `<colgroup>`；`rowspan` 合并后不再写被合并格，整行被占满补 `<tr></tr>`；空单元格写 `<p></p>`。
- 3 列专项表列宽 `200/400/220`；亮眼场景 4 列表 `200/100/300/378`；TOP 问题 7 列表 `110/110/372/163/60/80/80`；资源表 `200/85/85/185/114/75/75`。
- 视频：`<figure view-type="Card"><source path="@./videos/xx.mp4" name="xx.mp4"/></figure>`；蓝山诊断：`<bookmark name="drplatform.deeproute.cn" href="…"></bookmark>`；无内容写 `/`。
- 不写基准报告没有的章节、结语、致谢、文末参考列表；不额外加 emoji 或多余编号。

**内容**
- 数据必须能回溯到输入：KPI 数字对 `汇总` 表，排名/评语对专项材料，缺陷对 BI 列表。缺数据 → 留空或标「待补充」，不编造。
- 文风照 `writing-style.md`：结论先行、对举比较（`蓝山（104 km/次）> 特斯拉（52 km/次）`）、具体到场景/次数/距离/秒、关键判断词加粗、句末常用分号。
- 称呼统一：`C01T` / `蓝山` / `蓝山 C01T`，`特斯拉` / `FSD`；表内「车型及版本」写 `蓝山 C01T｜主线`、`特斯拉｜FSD`。
- 面向领导的拟人化画像（图 01）必做：两张卡、人设名 + 两段 + 加粗金句 + 适合谁。

## 交付前自检

- [ ] 5 个 h1 齐全且顺序正确；编号为 1.、1.1、1.2、2.、2.1.1、2.1.2、3.、4.、4.1、4.2、5.、5.1.1~5.1.7
- [ ] 首屏 callout 的 MPCI/MPI 与图 03、图 02、KPI 表完全一致；城区/高快里程一致
- [ ] 3 张图已插入：首屏后（03）、主观评价后（01）、客观评价（02），用 `align="center"`，路径 `@./charts/…`
- [ ] 2 主观评价 callout 每段 1 句数据总评 + 3 条编号；2.1.2 五个 h4 齐全，每专项有「实测排名」+ 3 列表；亮眼场景为 4 列表
- [ ] 4.1/4.2 缺陷链接文字保持 `[缺陷][C01T-…-【…】]…` 原样，优先级/空列处理正确
- [ ] 5.1.1~5.1.6 文档引用齐全，5.1.7 资源表 7 列、@人用 `<cite type="user">`
- [ ] `docs +create` 回执 `ok=true`、已检查 warnings；嵌入表已写入并读回确认
- [ ] 文档没有原文之外的章节/总结/编造内容
