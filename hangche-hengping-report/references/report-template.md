# 【行车横评】报告 XML 模板

> 用法：按下文顺序拼接成 `report.xml`，把 `{{…}}` 占位符替换成本次数据。示例数字全部取自基准报告《【行车横评】主线V4.1与FSD V14-广深-202612》，只用于说明写法，**不得当成本次事实沿用**。
> 语法细节见 `feishu-xml.md`；文风与措辞见 `writing-style.md`；数据口径见 `data-mapping.md`。

## 0. 整体骨架

```
<title>【行车横评】{{主线V4.1}}与{{FSD V14}}-{{广深}}-{{202612}}</title>
<callout>  首屏结论：行车性能（4 行）+ 功能专项（3 条）
<img>      03_城区与高快NOA_MPCI_MPI对比.png
<h1> 对标方案
  <h2> 对标车辆及版本        → 3 列表
  <h2> 对标时间及路线        → 6 列表
<h1> 主观评价
  <callout> 城区（数据总评 + 3 点）＋ 高速（数据总评 + 3 点）
  <img>     01_用户画像_特斯拉_vs_蓝山C01T.png
  <h2> 主观评价总览          ← 为保证层级连续补的二级标题，只做容器
    <h3> 主观评价数据看板     （样例为空标题占位）
    <h3> 专项场景产品评价
      <h4> 1. 倒车博弈相关   → quote + 子场景（排名/综合评价 + 3 列表）
      <h4> 2. 行泊一体       → 排名 + quote + 3 个专项（3 列表）
      <h4> 3. 靠边停车       → 排名 + 综合评价 + 3 列表
      <h4> 4. 单/多把掉头    → 排名 + 综合评价 + 3 列表
      <h4> 5. 特斯拉FSD亮眼场景 → 4 列表
<h1> 客观评价
  <img>     02_客观评价_接管指标对比.png
  <sheet>   空白表（创建后写入 KPI 汇总表）
<h1> 高优TOP问题
  <blockquote> 问题视图：BI面板-缺陷列表
  <h2> 蓝山-{{主线4.1}}-行车  → 7 列表
  <h2> 蓝山-{{主线4.1}}-专项  → 7 列表
<h1> 附录
  <h2> 附录资料              ← 补齐的二级标题，自动编号 5.1
    <h3> 5.1.1 ~ 5.1.6       → 相关文档 cite（标题即文档名）
    <h3> 5.1.7 测试&安全员资源协调及分配表 → 7 列表
```

**编号约定（必须一致）**

- `h1 / h2 / h3` 一律 `<h1 seq="auto">标题文字</h1>`，**不手写编号**，由飞书自动生成 `1.`、`1.1`、`2.1.1`、`5.1.7`。
- `h4` 不写 `seq`，手写 `1. 倒车博弈相关` … `5. 特斯拉FSD亮眼场景`。
- 飞书要求标题层级连续（h1 不能直接跳 h3）。原样例省略了 `2.1`、`5.1` 的二级标题，模板用「主观评价总览」「附录资料」两个 h2 补位，编号结果与原样例完全一致：`2.1.1`、`2.1.2`、`5.1.1`~`5.1.7`。

---

## 1. 标题 + 首屏结论 callout + 指标看板图

```xml
<title>【行车横评】{{主线V4.1}}与{{FSD V14}}-{{广深}}-{{202612}}</title>

<callout emoji="💡" background-color="light-purple" border-color="purple">
<ul>
<li><b>行车性能</b>：
<ul>
<li><span text-color="blue">城区MPCI：蓝山（{{104}} km/次）> 特斯拉（{{52}} km/次）</span></li>
<li><span text-color="blue">城区MPI：蓝山（{{7.4}} km/次）> 特斯拉（{{2.7}} km/次）</span></li>
<li><span text-color="green">高快MPCI：蓝山（{{262}} km/次）= 特斯拉（{{262}} km/次）</span></li>
<li><span text-color="green">高快MPI：蓝山（{{87.3}} km/次）> 特斯拉（{{37.4}} km/次）</span></li>
</ul></li>
<li><b>功能专项</b>：
<ul>
<li><b>{{窄路倒车博弈}}</b>：{{特斯拉响应丝滑，<b>换挡也很顺畅</b>，一般是在距离对方车头<b>5~10m左右就识别并开始倒车</b>，整体感觉比较舒适；蓝山给人感觉比较<b>迟钝</b>，倒车响应不够快，识别到了但是一般要停顿2~3s才开始挂R挡倒车；}}</li>
<li><b>{{靠边停车}}</b>：{{…}}</li>
<li><b>{{单/多把掉头}}</b>：{{…}}</li>
</ul></li>
</ul>
</callout>

<img path="@./charts/03_城区与高快NOA_MPCI_MPI对比.png" align="center" name="03_城区与高快NOA_MPCI_MPI对比.png"/>
```

填写规则：

- 标题三段式：`【行车横评】{自家版本}与{竞品版本}-{区域简称}-{年月}`。版本照团队习惯写（`主线V4.1`、`FSD V14`），区域可用 `广深`，年月用 `YYYYMM`。
- 首屏 callout 固定两块：**行车性能**（4 行定量）+ **功能专项**（3 条定性对比，按本期实际专项增删改，保持「竞品表现；自车表现」的对举句式）。
- 城区两行用 `<span text-color="blue">`，高快两行用 `<span text-color="green">`，整行（含指标名、数值、单位、括号）都在 span 内。
- 比较符号照实写 `>` / `<` / `=`；数字带单位 `km/次`，与图 03 的数值一一对应。
- callout 里只能放 `p / ul / ol / li / 行内标签`，**不能放 table、img**。
- 图 03 紧跟在首屏 callout 之后，居中。`path` 用相对工作目录的 `@./charts/...`。

---

## 2. 1. 对标方案

### 2.1 对标车辆及版本（3 列表）

```xml
<h1 seq="auto">对标方案</h1>
<h2 seq="auto">对标车辆及版本</h2>
<table>
<colgroup><col width="130"/><col width="397"/><col width="393"/></colgroup>
<thead>
<tr>
<th background-color="light-gray" vertical-align="top"><p align="center">对比项</p></th>
<th background-color="light-gray" vertical-align="top"><p align="center"><b>蓝山 C01T</b></p></th>
<th background-color="light-gray" vertical-align="top"><p align="center"><b>特斯拉 Model 3</b></p></th>
</tr>
</thead>
<tbody>
<tr><td vertical-align="top"><p>车型年份</p></td><td vertical-align="top"><p>{{2026款蓝山}}</p></td><td vertical-align="top"><p>{{焕新款 Model 3}}</p></td></tr>
<tr><td vertical-align="top"><p><b>智驾方案</b></p></td><td vertical-align="top"><p>{{Deeproute}}</p></td><td vertical-align="top"><p>{{Tesla FSD（纯视觉）}}</p></td></tr>
<tr><td vertical-align="top"><p>芯片方案</p></td><td vertical-align="top"><p>{{Thor-U}}</p></td><td vertical-align="top"><p>{{HW4.0}}</p></td></tr>
<tr><td vertical-align="top"><p>算力</p></td><td vertical-align="top"><p>{{700 TOPS}}</p></td><td vertical-align="top"><p>{{300~500 TOPS}}</p></td></tr>
<tr><td vertical-align="top"><p><b>软件版本</b></p></td><td vertical-align="top"><p>{{主线4.1版本}}</p></td><td vertical-align="top"><p>{{FSD V14.3.8}}</p></td></tr>
<tr><td vertical-align="top"><p>传感器配置</p></td><td vertical-align="top"><p>{{视觉 + 激光雷达}}</p></td><td vertical-align="top"><p>{{纯视觉}}</p></td></tr>
</tbody>
</table>
```

- 固定 6 行：车型年份、**智驾方案**、芯片方案、算力、**软件版本**、传感器配置（加粗只在「智驾方案」「软件版本」两项）。
- 表头浅灰底 `light-gray`、三列文字居中加粗车名；正文 `vertical-align="top"`。

### 2.2 对标时间及路线（6 列表）

```xml
<h2 seq="auto">对标时间及路线</h2>
<table>
<colgroup><col width="90"/><col width="120"/><col width="282"/><col width="119"/><col width="90"/><col width="220"/></colgroup>
<thead>
<tr>
<th background-color="light-gray" vertical-align="top"><p>日期</p></th>
<th background-color="light-gray" vertical-align="top"><p>道路类型</p></th>
<th background-color="light-gray" vertical-align="top"><p>对标路线</p></th>
<th background-color="light-gray" vertical-align="top"><p>城市/省份</p></th>
<th background-color="light-gray" vertical-align="top"><p>里程</p></th>
<th background-color="light-gray" vertical-align="top"><p>重点测试内容</p></th>
</tr>
</thead>
<tbody>
<tr><td><p>{{12.18白天}}</p></td><td><p>{{城市NOA}}</p></td><td><p>{{深圳专项+考点对标}}</p></td><td><p>{{深圳}}</p></td><td><p>{{/}}</p></td><td rowspan="2"><p>{{主要覆盖专项内容，包含停车场漫游、窄路倒车博弈、路边停车；夜间高快去广州；}}</p></td></tr>
<tr><td vertical-align="top"><p>{{12.18夜间}}</p></td><td vertical-align="top"><p>{{高快NOA}}</p></td><td vertical-align="top"><p>{{深圳-广州直达路线}}</p></td><td vertical-align="top"><p>{{深圳 -&gt; 广州}}</p></td><td vertical-align="top"><p>{{144km}}</p></td></tr>
<tr><td vertical-align="top"><p>{{12.19白天}}</p></td><td vertical-align="top"><p>{{城区NOA}}</p></td><td vertical-align="top"><p>{{广州城区对标准出路线2-1、2-2、2-3}}</p></td><td vertical-align="top"><p>{{广州}}</p></td><td vertical-align="top"><p>{{104km}}</p></td><td rowspan="2" vertical-align="top"><p>{{主要考验车辆在非机混合、窄路通行、选道效率、高架通行场景下的通行能力；}}</p></td></tr>
<tr><td><p>{{12.19夜间}}</p></td><td><p>{{高快NOA}}</p></td><td><p>{{广州-深圳直达路线}}</p></td><td><p>{{广州 -&gt; 深圳}}</p></td><td vertical-align="top"><p>{{118km}}</p></td></tr>
</tbody>
</table>
```

- 一行一段测试；同一天「白天专项 + 夜间高快」的「重点测试内容」用 `rowspan="2"` 合并，只写在第一行，第二行不再写这一格。
- 箭头 `->` 必须转义为 `-&gt;`；无里程写 `/`。
- 里程只在这里出现；城区、高快各自的合计里程要与图 03 的「单车里程」一致。

---

## 3. 2. 主观评价

### 3.1 主观评价 callout + 用户画像图

```xml
<h1 seq="auto">主观评价</h1>
<callout emoji="💡" background-color="light-purple" border-color="purple">
<p><b>城区：</b></p>
<p>本次{{104}}km的城区对标测试中，<b>{{C01T的MPCI（104 vs 52 km/次）为特斯拉的2倍，MPI（7.4 vs 2.7 km/次）约为特斯拉的2.7倍}}</b>，{{整体表现优于特斯拉}}；</p>
<ol>
<li>{{C01T在国内交规适应性、导航选路及通行稳定性方面整体更有优势。特斯拉错路及红绿灯应对问题较多，其中错路接管达14次，是影响本次通行体验的主要问题；蓝山压实线问题相对较多，需重点关注。}}</li>
<li>{{C01T与特斯拉的主要差距在于<b>控车能力和驾驶拟人性</b>。特斯拉横纵向响应更快，起步、绕行及掉头更加果断，但部分场景下的重刹、过度礼让也会影响整体体验。}}</li>
<li>{{功能完整性方面，C01T在闸机通行、靠边停车及终点通行能力上仍有提升空间，特斯拉在停车场通行控制的表现相对更成熟，但漫游及终点找车位在复杂停车场的可用性不高。}}</li>
</ol>
<p><b>高速：</b></p>
<p>本次{{262}}km的高快对标测试中，<b>{{两车MPCI均为262km/次，C01T的MPI为87.3km/次，高于特斯拉的37.4km/次，约为其2.3倍（高约133%）}}</b>；</p>
<ol>
<li>{{C01T在通行效率方面优于特斯拉，变道更加积极，时机把握合理。特斯拉存在长时间跟随慢车、变道决策偏晚、限速跑不满问题。}}</li>
<li>{{C01T与特斯拉的主要差距在于<b>高速横纵向控制的平顺性</b>，C01T仍存在非预期点刹、方向盘频繁微调的问题，特斯拉整体驾乘体验更好。}}</li>
<li>{{安全方面，C01T仍需重点关注危险变道及跨多车道变道问题，特斯拉则主要存在压实线变道及收费站冲杆风险。}}</li>
</ol>
</callout>

<img path="@./charts/01_用户画像_特斯拉_vs_蓝山C01T.png" align="center" name="01_用户画像_特斯拉_vs_蓝山C01T.png"/>
```

- 固定「城区：」「高速：」两段，每段 = 1 句数据总评 + 3 条编号结论（有序列表 3 条，不要多也不要少）。
- 数据总评模板：`本次{里程}km的{城区/高快}对标测试中，**{MPCI/MPI 对比与倍数}**，{整体判断}；`——倍数句要自己从数字算（`为特斯拉的2倍`、`约为其2.3倍（高约133%）`）。
- 3 条结论的顺序：① 整体优势 / 主要失分项 → ② `C01T与特斯拉的主要差距在于**…**` → ③ 功能完整性 / 安全关注点。句子尽量压成 1~2 句，带具体次数或场景，加粗只给核心判断词。
- 画像图紧跟在 callout 之后；画像卡片的文案按 `writing-style.md` 的「拟人化画像」规则写进 `report_data.json` 的 `persona_cards`。

### 3.2 2.1.1 主观评价数据看板

```xml
<h2 seq="auto">主观评价总览</h2>
<h3 seq="auto">主观评价数据看板</h3>
```

- 基准样例里这一节是空标题（预留位）：有主观评分/看板素材就放在 h3 之后；没有就保留空标题，不要删、不要补占位文字。

### 3.3 2.1.2 专项场景产品评价 —— 倒车博弈相关

```xml
<h3 seq="auto">专项场景产品评价</h3>
<h4>1. 倒车博弈相关</h4>
<blockquote><p><cite type="doc" doc-id="{{倒车博弈专项文档 token}}"/></p></blockquote>

<ol><li><b>{{顶牛场景}}</b></li></ol>
<ul>
<li><b>实测排名：{{特斯拉 > C01T}}</b></li>
<li><b>综合评价：</b>{{特斯拉响应丝滑，<b>换挡也很顺畅</b>，一般是在距离对方车头<b>5~10m左右就识别并开始倒车</b>，整体感觉比较舒适；C01T给人感觉比较<b>迟钝</b>，倒车响应不够快，识别到了但是一般要停顿2~3s才开始挂R挡倒车；}}</li>
</ul>
<table>
<colgroup><col width="200"/><col width="400"/><col width="220"/></colgroup>
<thead>
<tr>
<th background-color="light-gray" vertical-align="top"><p>车型及版本</p></th>
<th background-color="light-gray" vertical-align="top"><p>场景表现</p></th>
<th background-color="light-gray" vertical-align="top"><p>视频/缺陷</p></th>
</tr>
</thead>
<tbody>
<tr>
<td rowspan="2" vertical-align="top"><p><b>蓝山 C01T</b>｜{{主线}}</p><p></p></td>
<td rowspan="2" vertical-align="top"><p>{{场景表现}}</p></td>
<td vertical-align="top"><bookmark name="drplatform.deeproute.cn" href="{{诊断链接1}}"></bookmark></td>
</tr>
<tr>
<td vertical-align="top"><bookmark name="drplatform.deeproute.cn" href="{{诊断链接2}}"></bookmark></td>
</tr>
<tr>
<td rowspan="2" vertical-align="top"><p>{{特斯拉｜FSD}}</p></td>
<td rowspan="2" vertical-align="top"><p>{{场景表现}}</p></td>
<td vertical-align="top"><figure view-type="Card"><source path="@./videos/{{视频文件名1}}.mp4" name="{{视频文件名1}}.mp4"/></figure></td>
</tr>
<tr>
<td><figure view-type="Card"><source path="@./videos/{{视频文件名2}}.mp4" name="{{视频文件名2}}.mp4"/></figure></td>
</tr>
</tbody>
</table>
```

倒车博弈的子场景按实测顺序列（样例：顶牛场景 / 跟车时前车倒车 / 倒车起步）。其他 h4 专项沿用同一套写法：

| h4 标题 | 开头元素 | 子结构 |
|---|---|---|
| `2. 行泊一体` | `<ul><li><b>实测排名：…</b></li></ul>` + quote 专项文档 | 依次 `起点专项` / `终点专项` / `地库/园区闸机通行漫游专项`，每个是一个 `<ol><li><b>…</b></li></ol>` + 3 列表 |
| `3. 靠边停车` | `<ul><li><b>实测排名：…</b></li></ul>` + `<p><b>综合评价：</b>…</p>` | 3 列表（竞品分「终点：」「途经点：」两行时用 rowspan 拆 2 行） |
| `4. 单/多把掉头` | `<ul><li><b>实测排名：…</b></li></ul>` + `<p><b>综合评价：</b>…</p>` | 3 列表 |
| `5. 特斯拉FSD亮眼场景` | 无排名、无 quote | 4 列表（见下） |

**3 列表（车型及版本 / 场景表现 / 视频或缺陷）填写规则**

- 列宽固定 `200 / 400 / 220`；表头浅灰底。
- 「车型及版本」两格固定：`<b>蓝山 C01T</b>｜主线` 与 `特斯拉｜FSD`（亮眼场景表写完整版本号 `特斯拉｜FSD V14.3.8`）。第一格末尾保留一个空段落 `<p></p>`。
- 同一车有多条视频/缺陷：该车占 N 行，车型及版本、场景表现两格 `rowspan="N"`，第三格每条一段；多条用 `<p>…</p>` 或并排 `<figure>`。
- 视频/缺陷列的内容三选一（没有就写 `<p>/</p>`）：
  - 蓝山诊断：`<bookmark name="drplatform.deeproute.cn" href="https://drplatform.deeproute.cn/#/issue/diagnosis?id=…"></bookmark>`
  - 本地视频：`<figure view-type="Card"><source path="@./videos/xxx.mp4" name="xxx.mp4"/></figure>`（已有 token 的视频写 `<source token="…" name="…" mime="video/mp4"/>`）
  - 飞书缺陷链接：`<p><a href="{{缺陷链接}}">{{[缺陷][C01T-…-【…】]缺陷标题}}</a></p>`
- 「场景表现」写实测事实 + 加粗亮点/问题，可带接管类型（安全接管 / 效率接管 / 法规接管）。

### 3.4 特斯拉FSD亮眼场景（4 列表）

```xml
<h4>5. 特斯拉FSD亮眼场景</h4>
<table>
<colgroup><col width="200"/><col width="100"/><col width="300"/><col width="378"/></colgroup>
<thead>
<tr>
<th background-color="light-gray" vertical-align="top"><p>车型及版本</p></th>
<th background-color="light-gray" vertical-align="top"><p>功能</p></th>
<th background-color="light-gray" vertical-align="top"><p>场景表现</p></th>
<th background-color="light-gray" vertical-align="top"><p>视频/缺陷</p></th>
</tr>
</thead>
<tbody>
<tr>
<td rowspan="4" vertical-align="top"><p>{{特斯拉｜FSD V14.3.8}}</p><p></p></td>
<td rowspan="2" vertical-align="top"><p>{{绕行能力}}</p></td>
<td vertical-align="top"><p>{{低矮障碍物绕行幅度相比蓝山更有<b>安心感</b>}}</p></td>
<td vertical-align="top"><figure view-type="Card"><source path="@./videos/{{视频1}}.mp4" name="{{视频1}}.mp4"/></figure></td>
</tr>
<tr>
<td><p>{{连续违停场景，灵活应对动态车辆}}</p></td>
<td><figure view-type="Card"><source path="@./videos/{{视频2}}.mp4" name="{{视频2}}.mp4"/></figure></td>
</tr>
<tr>
<td><p>{{禁停区应对}}</p></td>
<td><p>{{当禁停区前方遇到车辆拥堵时，FSD的策略是在<b>禁停区外围停车等待</b>，<b>符合交规</b>，对于政府、消防通道等设有违法拍照的地段非常友好}}</p></td>
<td><figure view-type="Card"><source path="@./videos/{{视频3}}.mp4" name="{{视频3}}.mp4"/></figure></td>
</tr>
<tr>
<td><p>{{路口拥堵}}</p></td>
<td><p>{{对于拥堵路口，FSD的策略是更符合交通规则的，不会盲目驶入拥堵的路口，而是停在路口前的停止线}}</p></td>
<td><figure view-type="Card"><source path="@./videos/{{视频4}}.mp4" name="{{视频4}}.mp4"/></figure></td>
</tr>
</tbody>
</table>
```

- 列宽 `200 / 100 / 300 / 378`；「车型及版本」通栏 `rowspan` = 总行数；一个「功能」对应多条场景时该格 `rowspan` 合并多条（如「绕行能力」2 条）。

---

## 4. 3. 客观评价

```xml
<h1 seq="auto">客观评价</h1>
<img path="@./charts/02_客观评价_接管指标对比.png" align="center" name="02_客观评价_接管指标对比.png"/>
<sheet type="blank"/>
```

- 先放客观评价大图（`02_客观评价_接管指标对比.png`，由脚本按 `objective_eval` 数据渲染），再放空白嵌入表。
- 创建成功后，从回执 `data.document.new_blocks` 里找到 `block_type == "sheet"` 的 `block_token`（即电子表格 token），按 `sheet` 技能把 KPI 汇总表写入（8 列结构：`城区指标` A–D + `高快指标` E–H，见 `data-mapping.md`），表头加粗/浅灰、列宽适中即可。
- 若要直接复制现成 KPI 表，可改为 `<sheet sheet-id="{{sheet_id}}" token="{{spreadsheet_token}}"/>`（复制已有表格）；写不进嵌入表时，退化为原生 8 列 HTML 表格放在同一位置，并在交付说明里写明。

---

## 5. 4. 高优TOP问题

```xml
<h1 seq="auto">高优TOP问题</h1>
<blockquote><p>问题视图：<a href="{{BI面板缺陷列表 URL}}">BI面板-缺陷列表</a></p></blockquote>

<h2 seq="auto">蓝山-{{主线4.1}}-行车</h2>
<table>
<colgroup><col width="110"/><col width="110"/><col width="372"/><col width="163"/><col width="60"/><col width="80"/><col width="80"/></colgroup>
<thead>
<tr>
<th background-color="light-gray" vertical-align="top"><p>问题大类</p></th>
<th background-color="light-gray" vertical-align="top"><p>问题小类</p></th>
<th background-color="light-gray" vertical-align="top"><p>飞书链接</p></th>
<th background-color="light-gray" vertical-align="top"><p>诊断分析</p></th>
<th background-color="light-gray" vertical-align="top"><p>优先级</p></th>
<th background-color="light-gray" vertical-align="top"><p>负责人</p></th>
<th background-color="light-gray" vertical-align="top"><p>优化排期</p></th>
</tr>
</thead>
<tbody>
<tr>
<td rowspan="2"><p><b>功能异常</b></p></td>
<td rowspan="2"><p>异常降级</p><p></p></td>
<td rowspan="2">
<p><a href="{{缺陷链接1}}">[缺陷][{{C01T-365633599-【4.1-特斯拉对标-1218】}}]{{桥底出来后，NOA功能降级，错路接管}}</a></p>
<p><a href="{{缺陷链接2}}">[缺陷][{{C01T-365324823-【4.1-特斯拉对标-1218】}}]{{前方多个vur及车辆，自车过度礼让不跟随前车行驶，效率接管轻点油门后NOA功能退出}}</a></p>
</td>
<td rowspan="2"><p></p></td>
<td rowspan="2"><p>{{P0}}</p></td>
<td rowspan="2"><p></p></td>
<td rowspan="2"><p></p></td>
</tr>
<tr></tr>
<tr>
<td rowspan="4" vertical-align="top"><p><b>横向规划/控制异常</b></p><p></p></td>
<td rowspan="3" vertical-align="top"><p>选道</p><p></p></td>
<td rowspan="3" vertical-align="top">
<p><a href="{{缺陷链接}}">[缺陷][{{C01T-365480883-【4.1-特斯拉对标-1218】}}]{{左转驶入逆行车道，法规接管}}</a></p>
<p><a href="{{缺陷链接}}">[缺陷][{{C01T-364691713-【4.1-特斯拉对标-1218】}}]{{右转走非机动车道，法规接管}}</a></p>
</td>
<td rowspan="3" vertical-align="top"><p></p></td>
<td rowspan="3" vertical-align="top"><p>{{P0}}</p></td>
<td rowspan="3" vertical-align="top"><p></p></td>
<td rowspan="3" vertical-align="top"><p></p></td>
</tr>
<tr></tr>
<tr></tr>
<tr>
<td><p>掉头</p></td>
<td>
<p><a href="{{缺陷链接}}">[缺陷][{{C01T-365127937-【4.1-特斯拉对标-1218】}}]{{掉头未打满方向，导致三点掉头，右侧二轮车未减速避让，安全接管}}</a></p>
<p><a href="{{缺陷链接}}">[缺陷][{{C01T-365255233-【4.1-特斯拉对标-1218】}}]{{车身出1/3掉头，掉头长时间等待，来回切换档位，方向盘原地来回打。}}</a></p>
</td>
<td><p></p></td>
<td><p>{{P1}}</p></td>
<td><p></p></td>
<td><p></p></td>
</tr>
</tbody>
</table>

<h2 seq="auto">蓝山-{{主线4.1}}-专项</h2>
<table>
<colgroup><col width="110"/><col width="110"/><col width="372"/><col width="163"/><col width="60"/><col width="80"/><col width="80"/></colgroup>
<thead>
<tr>
<th background-color="light-gray" vertical-align="top"><p>问题大类</p></th>
<th background-color="light-gray" vertical-align="top"><p>问题小类</p></th>
<th background-color="light-gray" vertical-align="top"><p>飞书链接</p></th>
<th background-color="light-gray" vertical-align="top"><p>诊断分析</p></th>
<th background-color="light-gray" vertical-align="top"><p>优先级</p></th>
<th background-color="light-gray" vertical-align="top"><p>负责人</p></th>
<th background-color="light-gray" vertical-align="top"><p>优化排期</p></th>
</tr>
</thead>
<tbody>
<tr>
<td rowspan="2"><p><b>倒车博弈</b></p></td>
<td rowspan="2"><p>车头顶牛</p></td>
<td><p><a href="{{缺陷链接}}">[缺陷][{{C01T-364083244-【4.1-特斯拉对标-1218】}}]{{无障碍顶牛场景，对向车刹停后，自车慢慢往后倒车，并且伴随轻微侧偏避让，但是避让幅度把握不好，撞curb风险，安全接管}}</a></p></td>
<td><p></p></td>
<td><p>{{P0}}</p></td>
<td><p></p></td>
<td><p></p></td>
</tr>
<tr>
<td><p><a href="{{缺陷链接}}">[缺陷][{{C01T-363462704-【4.1-特斯拉对标-1218】}}]{{有障碍物顶牛场景，切R挡位较慢，对向车辆顶到车头才切R挡位，自车会绕行后方障碍物，但是一直偏向左边车道，对向车辆通过后，自车正常挂D挡前进；}}</a></p></td>
<td><p></p></td>
<td><p>{{P1}}</p></td>
<td><p></p></td>
<td><p></p></td>
</tr>
</tbody>
</table>
```

**合并与填写规则（7 列表，列宽 `110/110/372/163/60/80/80`）**

1. 先按「问题大类」分组（行车表：功能异常、横向规划/控制异常、变道…；专项表：倒车博弈、行泊一体…），大类格 `rowspan` = 该组总行数。
2. 组内按「问题小类」分行（异常降级 / 选道 / 掉头 / 进入特殊车道 / 车头顶牛 / 地库/园区通行 / 闸机跟车通行…）：
   - 同一小类多条缺陷且**优先级相同** → 小类占 1 行，多条 `<a>` 写在同一格（每链接一段 `<p>`），其他列一起 `rowspan`；
   - 同一小类多条缺陷且**优先级不同** → 小类格 `rowspan="N"`，每条缺陷 1 行，优先级各写各的（参考上面「车头顶牛」2 行 P0/P1）。
3. 因 `rowspan` 被整行占满时，补一个空 `<tr></tr>` 占位（样例原文即如此）。
4. 缺陷链接文字格式固定：`[缺陷][C01T-<缺陷ID>-【<批次>】]<缺陷标题>`，其中批次形如 `4.1-特斯拉对标-1218`，从飞书项目缺陷链接标题原样复制，不改写。
5. 优先级写 `P0` / `P1` / `P2`；「诊断分析」「负责人」「优化排期」没有数据就留空 `<p></p>`（不要编）。
6. BI 面板链接（blockquote 里的「问题视图」）从缺陷列表的筛选视图复制，保持 `问题视图：<a href="…">BI面板-缺陷列表</a>` 文案。

---

## 6. 5. 附录

```xml
<h1 seq="auto">附录</h1>
<h2 seq="auto">附录资料</h2>
<h3 seq="auto"><cite type="doc" doc-id="{{KYQedsvAboYasbxkSJPcr493ndd}}"/></h3>
<h3 seq="auto"><cite type="doc" doc-id="{{RQnDwIYpoimBhhk46yQcmJLCnnd}}"/></h3>
<h3 seq="auto"><cite type="doc" doc-id="{{USoHwkudtifiCOkEGmZcyHMvnue}}"/></h3>
<h3 seq="auto"><cite type="doc" doc-id="{{DMwwwwoCfiuH21kxgG9cyWs7nBb}}"/></h3>
<h3 seq="auto"><cite type="doc" doc-id="{{O3OEdbw5coxV9txZwm9cJcxunug}}"/></h3>
<h3 seq="auto"><cite type="doc" doc-id="{{PgNEwrtiri3QwWk82tmcpFsAnwh}}"/></h3>
<h3 seq="auto">测试&amp;安全员资源协调及分配表</h3>
<table>
<colgroup><col width="200"/><col width="85"/><col width="85"/><col width="185"/><col width="114"/><col width="75"/><col width="75"/></colgroup>
<thead>
<tr>
<th background-color="light-gray" vertical-align="top"><p>车型及版本</p></th>
<th background-color="light-gray" vertical-align="top"><p>车辆资源</p></th>
<th background-color="light-gray" vertical-align="top"><p>车辆地点</p></th>
<th background-color="light-gray" vertical-align="top"><p>安全员</p></th>
<th background-color="light-gray" vertical-align="top"><p>测试同学</p></th>
<th background-color="light-gray" vertical-align="top"><p>运动相机</p></th>
<th background-color="light-gray" vertical-align="top"><p>对讲机</p></th>
</tr>
</thead>
<tbody>
<tr><td vertical-align="top"><p><b>蓝山 C01T</b>｜主线</p></td><td vertical-align="top"><p>{{内部}}</p></td><td vertical-align="top"><p>{{深圳}}</p></td><td vertical-align="top"><p><cite type="user" user-id="{{ou_xxx}}"/></p></td><td vertical-align="top"><p><cite type="user" user-id="{{ou_xxx}}"/></p></td><td vertical-align="top"><p>{{-}}</p></td><td vertical-align="top"><p>{{✅}}</p></td></tr>
<tr><td vertical-align="top"><p>特斯拉｜FSD</p></td><td vertical-align="top"><p>{{租赁}}</p></td><td vertical-align="top"><p>{{深圳}}</p></td><td vertical-align="top"><p><cite type="user" user-id="{{ou_xxx}}"/></p></td><td vertical-align="top"><p><cite type="user" user-id="{{ou_xxx}}"/></p></td><td vertical-align="top"><p>{{✅}}</p></td><td vertical-align="top"><p>{{✅}}</p></td></tr>
</tbody>
</table>
```

- 5.1.1 ~ 5.1.6 顺序固定：倒车博弈专项测试 → 行泊一体专项测试 → 指标KPI统计 → 考点场景表现记录 → 对标路线 → 行泊一体对标方案与操作手册；每期换成当期文档链接/标题。
- `<cite type="doc" doc-id="…"/>` 会渲染为文档标题（wiki 链接的 token 也填在这里）。若创建时报 cite 解析失败，改用 `<h3 seq="auto"><a href="{{文档URL}}">{{文档标题}}</a></h3>`。
- 5.1.7 标题里的 `&` 写成 `&amp;`；@人 用 `<cite type="user" user-id="ou_…"/>`（不要用纯文本名字冒充）；有设备打 `✅`，没有写 `-`。
- 表后不写任何总结段落；文档到此结束。
