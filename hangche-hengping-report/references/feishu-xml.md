# 飞书文档 XML 速查（行车横评用到的写法）

> 以 `lark-doc` 技能的 `references/lark-doc-xml.md` 为准；这里只列本报告模板实际用到的语法和易错点。写 XML 时全部用**半角英文符号**，文本内容里的 `& < >` 要转义。

## 1. 标题与自动编号

```xml
<title>【行车横评】主线V4.1与FSD V14-广深-202612</title>
<h1 seq="auto">对标方案</h1>
<h2 seq="auto">对标车辆及版本</h2>
<h2 seq="auto">对标时间及路线</h2>
<h1 seq="auto">主观评价</h1>
<h2 seq="auto">主观评价总览</h2>
<h3 seq="auto">主观评价数据看板</h3>
<h3 seq="auto">专项场景产品评价</h3>
<h4>1. 倒车博弈相关</h4>
```

- 标题只写文字，不写「1.」「1.1」；`seq="auto"` 自动编号。
- **层级必须连续**：h1 之后只能是 h2 或同级 h1，不能直接出现 h3（原样例的 2.1.1 是省略了 2.1 的二级标题，模板用「主观评价总览」「附录资料」补位）。
- `h4` 不要写 `seq`，手写 `1. 倒车博弈相关` … `5. 特斯拉FSD亮眼场景`。
- 文档有且只有一个 `<title>`，放在最前面。

## 2. 高亮块 callout 与彩色文字

```xml
<callout emoji="💡" background-color="light-purple" border-color="purple">
<ul>
<li><b>行车性能</b>：
<ul>
<li><span text-color="blue">城区MPCI：蓝山（104 km/次）> 特斯拉（52 km/次）</span></li>
<li><span text-color="green">高快MPI：蓝山（87.3 km/次）> 特斯拉（37.4 km/次）</span></li>
</ul></li>
</ul>
<p><b>城区：</b></p>
<ol><li>第一条</li><li>第二条</li><li>第三条</li></ol>
</callout>
```

- 属性值：`background-color` 只能 `light-{红橙黄绿蓝紫灰}` 或 `medium-gray`；`border-color` 用基础色相（`purple`）；`text-color` 用基础色相（`blue`、`green` 等）。
- callout 内只允许 `p`、`ol`、`ul`、`checkbox` 和行内标签（b/span/a/br/em…），**禁止 table、img、figure、sheet、h1-h9、hr、grid、whiteboard**。
- 嵌套列表写在 `<li>` 内：`<li>父项<ul><li>子项</li></ul></li>`。
- 有序列表 `<ol><li>…</li></ol>` 默认自动编号，`seq` 只写在 `<li>` 上；单条列表写 `<ol><li><b>顶牛场景</b></li></ol>` 即渲染为「1. 顶牛场景」。

## 3. 表格

```xml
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
<td rowspan="2" vertical-align="top"><p><b>蓝山 C01T</b>｜主线</p><p></p></td>
<td rowspan="2" vertical-align="top"><p>场景表现…</p></td>
<td vertical-align="top"><bookmark name="drplatform.deeproute.cn" href="https://…"></bookmark></td>
</tr>
<tr>
<td vertical-align="top"><bookmark name="drplatform.deeproute.cn" href="https://…"></bookmark></td>
</tr>
</tbody>
</table>
```

- 列宽靠 `<colgroup><col width="..."/>`（各表宽度见 `report-template.md`），紧跟 `<table>`。
- 表头统一 `<th background-color="light-gray" vertical-align="top"><p>表头字</p></th>`；「对标车辆及版本」表的三列表头文字加 `<p align="center">` 并给车名加 `<b>`。
- 合并：`rowspan="N"` 只写在第一行那一格，被合并的后续行**不再写这一格**；如果整行都被合并掉，补一个空 `<tr></tr>`。
- 空单元格必须占位：`<p></p>`。
- 每个单元格里的文字都包在 `<p>` 里；多段就多个 `<p>`。
- `th/td` 支持 `vertical-align="top|middle|bottom"`。

## 4. 链接类元素

```xml
<!-- 普通超链接（缺陷） -->
<p><a href="https://project.feishu.cn/iffcom/681329d725ac1e8647ae80bd/detail/7217433168">[缺陷][C01T-363718107-【4.1-特斯拉对标-1218】]折叠闸机识别一直为关闭状态，自车顿挫，不起步，效率接管</a></p>

<!-- 网页书签（蓝山 drplatform 诊断） -->
<bookmark name="drplatform.deeproute.cn" href="https://drplatform.deeproute.cn/#/issue/diagnosis?id=363442290&online=online&tripName=YR-C01T-26_20261218_031920"></bookmark>

<!-- 引用云文档（自动显示文档标题，可作 h3 标题） -->
<blockquote><p><cite type="doc" doc-id="XHTOwHZM6i9nDakwNoScZp2DnGe"/></p></blockquote>
<h3 seq="auto"><cite type="doc" doc-id="KYQedsvAboYasbxkSJPcr493ndd"/></h3>

<!-- @人 -->
<cite type="user" user-id="ou_36c248f23b37a98f2aa2e3abc12fc503"/>
```

- `<bookmark>` 必须带 `name` 和 `href`，中间不要写文字；href 里的 `&` 要写成 `&amp;`（如果链接本身带参数）。
- `<cite type="doc">` 的 `doc-id` 填 docx token 或 wiki 节点 token；解析失败时退回 `<a href="wiki 链接">文档标题</a>`。
- `<cite type="user">` 必须用真实 `user-id`（open_id），不能用名字冒充 @人。
- 引用块：`<blockquote><p>问题视图：<a href="…">BI面板-缺陷列表</a></p></blockquote>`。

## 5. 图片、视频、嵌入表格

```xml
<!-- 本地图片（路径相对当前工作目录） -->
<img path="@./charts/03_城区与高快NOA_MPCI_MPI对比.png" align="center" name="03_城区与高快NOA_MPCI_MPI对比.png"/>

<!-- 视频卡片：本地 mp4 -->
<figure view-type="Card"><source path="@./videos/三点式掉头.mp4" name="三点式掉头.mp4"/></figure>

<!-- 视频卡片：复用已有 video token -->
<figure view-type="Card"><source token="OPrRbLYYkoRHHWx4k81cU6x8ngd" name="三点式掉头.mp4" mime="video/mp4"/></figure>

<!-- 嵌入空白电子表格（创建后从回执 new_blocks 拿 block_token 再写数据） -->
<sheet type="blank"/>
```

- 图片路径：CWD 内用 `@./相对路径`；其他目录用 `@绝对路径`。单图 ≤ 20 MiB。
- `<figure view-type="Card">` 内放 `<source .../>`，一个 figure 一个视频。

## 6. 转义与常见错误

| 场景 | 写法 |
|---|---|
| 大于/小于 | `>` → `&gt;`，`<` → `&lt;`；`>` 在纯文本里可写可不写，但 `->` 必须写成 `-&gt;` |
| 和号 | `&` → `&amp;`（如 `测试&amp;安全员资源协调及分配表`、带 `&` 的 URL） |
| 换行 | 同一单元格/段落内换行用 `<br/>`，不要直接敲回车 |
| 中文引号 | 直接写 `“ ”`，不要用 `&quot;` |
| 属性 | 必须 `name="value"`，禁止省略引号；属性值里的引号用 `&quot;` |
| Markdown 语法 | XML 里**不能**写 `**加粗**`、`# 标题`、`- 列表`，要用 `<b>`、`<h1>`、`<ul><li>` |

**易错点清单**

1. 在 `<callout>` 里塞了 `<img>` 或 `<table>` → 报错；图片放 callout 外面（紧跟其后）。
2. h1 后直接写 h3 → 标题层级不连续；用 h2 补位。
3. `rowspan` 的第二行又写了一遍被合并的 `<td>` → 表格错位；被合并的格只写一次，整行被占满时写 `<tr></tr>`。
4. 合并单元格导致行数对不上 → 校验：每个 `<tr>` 的 `td` 数 + 上方未结束的 rowspan 覆盖数 = 列数。
5. 空白单元格没写 `<p></p>` → 单元格缺失。
6. `<ol>` 上写 `seq` → 属性应只写在 `<li>` 上。
7. 草稿文件直接放 Markdown 代码围栏（```xml）→ `report.xml` 只放纯 XML，从 `<title>` 开始。