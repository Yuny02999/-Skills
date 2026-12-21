# 数据来源与取数口径

> 基准样例（202612 广深）用到的数据源清单、字段口径、`report_data.json` 结构和取数命令都在这里。换一期报告时按同样的路径找当期的链接。

## 1. 章节 ← 数据源对照

| 报告位置 | 内容 | 数据来源 |
|---|---|---|
| 标题 / 1.1 对标车辆及版本 | 车型、智驾方案、芯片、算力、软件版本、传感器 | 用户输入；或沿用上期配置（版本号必须用本期） |
| 1.2 对标时间及路线 | 日期、道路类型、路线、城市、里程、重点测试内容 | 当期「对标路线」文档 / 测试排期 |
| 首屏 callout 行车性能 + 图 03 + 3 客观评价图 | MPCI / MPI / 四类接管次数 / 紧急接管构成 / 全指标明细 | 「指标KPI统计」飞书表格的 `汇总` + 分段原始表 |
| 首屏 callout 功能专项 + 2.1.2 专项场景产品评价 | 实测排名、综合评价、场景表现、视频/缺陷 | 专项测试文档（倒车博弈、行泊一体等）、考点场景表现记录、测试视频、drplatform 诊断链接 |
| 2 主观评价 callout | 城区/高速数据总评 + 3 点结论 | 由 KPI 统计 + 专项结论归纳（数据必须与 `汇总` 一致） |
| 图 01 用户画像 | 两车拟人化卡片文案 | 依据本次主观评价/专项结论写（见 writing-style.md §2.3） |
| 4 高优TOP问题 | BI 面板链接、缺陷链接、大类/小类、优先级、负责人、排期 | drplatform「BI面板-缺陷列表」+ 飞书项目缺陷 |
| 5 附录 | 6 篇相关文档 + 资源分配表（安全员、测试同学、设备） | 当期文档链接；人员用 open_id `@` |

## 2. KPI 表格取数（核心）

**表结构**（《指标KPI统计-深圳/广州》，wiki 链接指向一个飞书电子表格）：

| sheet 名 | 用途 |
|---|---|
| `汇总` | 城区 + 高快全部评价指标（km/次），**图 02、图 03、客观评价嵌入表都用它** |
| `模板` | 单段测试录入模板（功能模块（权重）\| 评价指标 \| 蓝山 C01T \| 特斯拉） |
| 分段原始表（如 `广州城区_1219`、`高速_1218`、`高速_1219`） | 每段路的**各指标发生次数**（非 km/次），用来算四类接管次数与占比 |
| `汇总附录` | 附录明细（如有） |

**`汇总` sheet 版式**（20 列）：

- 第 1 行：`城区指标`（A1）、`高速指标`（E1）分组大标题；第 2 行：`问题分类 | 评价指标（km/次） | 蓝山 C01T | 特斯拉`，E–H 列同构。
- A–D = 城区，E–H = 高快；A 列「问题分类」只在每组第一行出现，读取时**向下填充**。
- 类别与指标名固定：
  - `所有接管 / 所有接管MPI`
  - `安全 / 紧急接管MPCI`，安全明细：危险变道、减速不足、速度过快、绕行幅度不合理、非预期急刹、非预期点刹
  - `合规 / 合规接管MPRI`，合规明细：超速行驶、压实线、误进特殊车道、闯红灯、逆行
  - `效率 / 效率接管MPEI`，效率明细：错路/偏航、变道不及时、无效变道、来回变道、变道取消/返回、限速跑不满、博弈让行过度、误绕行、绕行不及时、莫名降速、提速慢、起步晚、不起步
  - `系统功能 / 系统功能类总指标`，系统功能明细：功能异常退出、功能异常降级
  - `补充指标`：多把掉头失败、闯黄灯、路口选道错误、不按导航行驶、过度礼让VRU、红绿灯通行失败、收费站、无故方向盘晃动
  - 最后一行 `里程`：`104.0km` / `262.0km`（取数字）
- 口径校验：`MPCI = 里程 ÷ 紧急接管次数`，`MPI = 里程 ÷ 所有接管次数`；数值为一位小数。

**取数命令**（云电脑/本地有 lark-cli 时）：

```bash
lark-cli sheets +csv-get --url "<指标KPI统计 wiki 链接>" --sheet-name "汇总" --as user --output-path ./work/kpi_汇总.json
lark-cli sheets +csv-get --url "<指标KPI统计 wiki 链接>" --sheet-name "广州城区_1219" --as user --output-path ./work/kpi_广州城区_1219.json
```

- `--output-path` 存下的 JSON 里 `csv` 字段是完整 CSV；也可以直接用 `--format csv` 输出到 stdout。
- 若给的是 `/sheets/` 链接或 spreadsheet token，用 `--spreadsheet-token <token> --sheet-id <sheet_id>` 代替 `--url`。
- 分段原始表的 `接管类` 行给出每段的次数：

```
功能模块（权重）,评价指标,蓝山 C01T,特斯拉
接管类,所有接管,14,39
,紧急接管,1,2
,合规接管,7,12
,效率接管,4,11
,错路接管,2,14
```

**图 03（kpi_dashboard）字段来源**

| JSON 字段 | 来源 |
|---|---|
| `title` / `mileage_km` | `城区 NOA` ←`汇总` A–D 的里程；`高快 NOA` ←E–H 的里程 |
| `cars[].mpci` / `mpi` | `汇总`：`紧急接管MPCI`、`所有接管MPI` |
| `cars[].emergency_count` / `total_count` | 分段原始表 `接管类`：`紧急接管`、`所有接管`，**同一道路类型各段求和**（如高快 = 高速_1218 + 高速_1219） |
| `cars[].categories` | 分段原始表 `接管类`：`紧急接管` / `合规接管` / `效率接管` / `错路接管` 求和 |
| `cars[].emergency_scenes` | 紧急接管对应的具体场景（从缺陷/测试记录里找，如 `多把掉头失败 1`、`减速不足 1`、`靠边停车 1`、`危险变道 1`、`收费站冲杆 1`）；场景名照测试记录写 |
| `cars[].name/vendor/version` | `蓝山 C01T / DeepRoute / 主线 V4.1`、`特斯拉 Model 3 / Tesla / FSD V14.3.8`（按本期改版本） |

**图 02（objective_eval）字段来源**：全部来自 `汇总`（城区列 = `city`，高快列 = `highway`）。

| sections[].name | 行（按此顺序） |
|---|---|
| `指标总览` | 所有接管MPI、紧急接管MPCI、合规接管MPRI、效率接管MPEI、系统功能类总指标、多把掉头失败 |
| `安全明细` | 安全明细 6 项（危险变道 → 非预期点刹） |
| `合规明细` | 合规明细 5 项（超速行驶 → 逆行） |
| `效率明细` | 效率明细 13 项（错路/偏航 → 不起步） |
| `系统功能明细` | 功能异常退出、功能异常降级 |
| `补充指标明细` | 补充指标 7 项（闯黄灯 → 无故方向盘晃动，**不含**多把掉头失败） |

- 每行格式 `[指标名, 蓝山 C01T 值, 特斯拉 值]`，数值照 `汇总` 原值。
- 标题固定：`蓝山C01T与特斯拉接管指标对比`；副标题 `城区及高快 · 评价指标单位为 km/次`；`car_names: ["蓝山 C01T", "特斯拉"]`。

**嵌入 KPI 表（3 客观评价里的 sheet）**：8 列，对应 `汇总` 的 A–H 列：

```
第 1 行：城区指标 |  |  |  | 高快指标 |  |  | 
第 2 行：问题分类 | 评价指标（km/次）| 蓝山 C01T | 特斯拉 | 问题分类 | 评价指标（km/次）| 蓝山 C01T | 特斯拉
第 3~41 行：各指标数据（分类空值照原表或补全）
第 42 行：里程 | 104 |  |  | 里程 | 262 |  |
```

## 3. report_data.json

完整可运行样例见 `references/sample_report_data.json`（即基准报告的真实数据，可直接拿来试跑脚本）。

```jsonc
{
  "kpi_dashboard": {
    "sections": [
      {
        "title": "城区 NOA", "mileage_km": 104,
        "cars": [
          {"name": "蓝山 C01T", "vendor": "DeepRoute", "version": "主线 V4.1",
           "mpci": 104, "mpi": 7.4, "emergency_count": 1, "total_count": 14,
           "categories": {"紧急": 1, "合规": 7, "效率": 4, "错路": 2},
           "emergency_scenes": [{"scene": "多把掉头失败", "count": 1}]},
          {"name": "特斯拉 Model 3", "vendor": "Tesla", "version": "FSD V14.3.8",
           "mpci": 52, "mpi": 2.7, "emergency_count": 2, "total_count": 39,
           "categories": {"紧急": 2, "合规": 12, "效率": 11, "错路": 14},
           "emergency_scenes": [{"scene": "减速不足", "count": 1}, {"scene": "靠边停车", "count": 1}]}
        ]
      },
      {"title": "高快 NOA", "mileage_km": 262, "cars": ["…同上结构…"]}
    ]
  },
  "objective_eval": {
    "title": "蓝山C01T与特斯拉接管指标对比",
    "subtitle": "城区及高快 · 评价指标单位为 km/次",
    "car_names": ["蓝山 C01T", "特斯拉"], "city_mileage": 104, "highway_mileage": 262,
    "sections": [
      {"name": "指标总览", "city": [["所有接管MPI", 7.4, 2.7], ["…", 0, 0]],
       "highway": [["所有接管MPI", 87.3, 37.4], ["…", 0, 0]]}
    ]
  },
  "persona_cards": {
    "left":  {"header": "特斯拉 Model 3 · FSD V14.3.8", "tag": "主观画像", "title": "路痴的老司机",
              "paragraphs": ["第1段…", "第2段…"], "highlight": "加粗金句…", "fit": "适合…；…的人，…。"},
    "right": {"header": "蓝山 C01T · 主线 V4.1", "tag": "本次对象", "title": "慢半拍的实在大叔",
              "paragraphs": ["…", "…"], "highlight": "…", "fit": "…"}
  }
}
```

渲染命令（在报告的临时工作目录执行，输出到 `./charts`）：

```bash
python3 <skill>/scripts/render_charts.py --data ./report_data.json --outdir ./charts
# 只重渲染某张：--only kpi,objective,persona
```

依赖：`python3` + `playwright` + 本机 Chromium（脚本会自动找 `/usr/local/bin/chromium` 或 PATH 里的 chromium/google-chrome；也可用环境变量 `REPORT_CHROMIUM` 指定）。

## 4. 专项测试与视频/缺陷链接

| 素材 | 来源 / 形态 | 写进哪里 |
|---|---|---|
| 倒车博弈专项测试 | wiki/docx，如《12月对标-倒车博弈测试（特斯拉）》 | `<h4>1. 倒车博弈相关</h4>` 下的 `<blockquote><cite .../></blockquote>` |
| 行泊一体专项测试 | wiki，如《12月对标-行泊一体专项测试（特斯拉）》 | `<h4>2. 行泊一体</h4>` 下的 quote |
| 考点场景表现记录 | 多维表格《对标-考点场景表现记录-深圳/广州》 | 专项排名/场景表现的依据 |
| 对标路线 / 行泊一体对标方案与操作手册 | docx / wiki | 附录 5.1.5 / 5.1.6；1.2 路线表 |
| 特斯拉侧视频 | 测试同学/运动相机录制的 mp4（本地） | `<figure view-type="Card"><source path="@./videos/xx.mp4" name="xx.mp4"/></figure>` |
| 蓝山诊断链接 | drplatform：`https://drplatform.deeproute.cn/#/issue/diagnosis?id=<issueId>&online=online&tripName=<tripName>` | `<bookmark name="drplatform.deeproute.cn" href="…"></bookmark>` |
| 飞书项目缺陷链接 | `https://project.feishu.cn/iffcom/<projectToken>/detail/<detailId>`，链接标题形如 `[缺陷][C01T-<id>-【<批次>】]<标题>` | 4 高优TOP问题的「飞书链接」列；专项表里也可用作「视频/缺陷」 |

注意：
- 视频优先读用户给的文件/链接或专项文档里的视频；文档中已有视频 token 时可直接 `<source token="…" name="…" mime="video/mp4"/>` 复用。
- 诊断/缺陷链接必须来自真实测试记录，**禁止拼接或编造 id**；拿不到就写 `/` 或留空。
- 每期专项测试文档的数量和名称可能变化：按当期实际文档改 h4 下的 quote 和附录 5.1.x。

## 5. 高优TOP问题取数

- 页面入口：drplatform BI 面板缺陷列表，链接形如
  `https://drplatform.deeproute.cn/#/issue?c=YR_C01T_26&it=MANUAL_TAG%7CDR_CRASH&t=<开始ISO>%7E<结束ISO>`（UTC 时间，含首尾）。
- 缺陷字段：`问题大类`（功能异常 / 横向规划/控制异常 / 变道 / 倒车博弈 / 行泊一体 …）、`问题小类`（异常降级 / 选道 / 掉头 / 进入特殊车道 / 车头顶牛 / 地库/园区通行 / 闸机跟车通行 …）、`飞书链接`、`诊断分析`、`优先级`（P0/P1/P2）、`负责人`、`优化排期`。
- 分两张表：`4.1 蓝山-{{主线4.1}}-行车`（行车类问题）与 `4.2 蓝山-{{主线4.1}}-专项`（专项类问题）。
- 无内容的列不要造数据：留空 `<p></p>`。

## 6. 附录与资源分配表

基准样例的 6 篇引用（换期时替换为当期文档，或者按当期实际清单增删）：

| 序 | 文档 | token（样例） |
|---|---|---|
| 5.1.1 | 12月对标-倒车博弈测试（特斯拉） | docx `KYQedsvAboYasbxkSJPcr493ndd` |
| 5.1.2 | 12月对标-行泊一体专项测试（特斯拉） | wiki `RQnDwIYpoimBhhk46yQcmJLCnnd` |
| 5.1.3 | 指标KPI统计-深圳/广州 | wiki `USoHwkudtifiCOkEGmZcyHMvnue`（实际是电子表格） |
| 5.1.4 | 对标-考点场景表现记录-深圳/广州 | wiki `DMwwwwoCfiuH21kxgG9cyWs7nBb`（多维表格 table `tblTP8kCFp6qzweu`，view `vew3uWjsd6`） |
| 5.1.5 | 特斯拉纯视觉V14版本对标路线 | docx `O3OEdbw5coxV9txZwm9cJcxunug` |
| 5.1.6 | 特斯拉行泊一体对标方案与操作手册 | wiki `PgNEwrtiri3QwWk82tmcpFsAnwh` |

资源分配表（5.1.7，7 列）：`车型及版本 | 车辆资源 | 车辆地点 | 安全员 | 测试同学 | 运动相机 | 对讲机`。
- 车型及版本：`**蓝山 C01T**｜主线`、`特斯拉｜FSD`；车辆资源：`内部` / `租赁`；地点：`深圳` / `广州`。
- 安全员、测试同学：用 `<cite type="user" user-id="ou_…"/>` @人；不知道 open_id 时先按 `lark-contact` 技能用姓名/邮箱解析，**不要用纯文本名字代替**。
- 运动相机 / 对讲机：有就 `✅`，没有写 `-`。

## 7. 建议的工作目录

```
<work_dir>/
├── report_data.json          # 图数据（脚本输入）
├── charts/                   # 脚本输出 3 张 PNG
├── videos/                   # 本期视频素材（如有）
├── report.xml                # 文档草稿（docs +create --doc-format xml --content @./report.xml）
└── drafts/                   # 其他中间文件
```
