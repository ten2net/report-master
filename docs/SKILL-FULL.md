# report-master

专业评估报告生成大师 - 从数据到交付的全流程报告工程化解决方案

---

## 概述

**report-master** 是一个企业级专业评估报告生成技能，集成了：
- 📊 多源数据融合与智能分析
- 📝 结构化报告自动生成
- 🔍 内置质量循环审核
- 📋 行业标准模板库
- 🎯 一键多格式输出

### 适用场景

| 场景 | 说明 |
|------|------|
| 技术评估报告 | EMC评估、安全评估、环评、能评 |
| 可行性研究报告 | 项目可研、方案论证 |
| 影响评估报告 | 电磁影响、环境影响、社会影响 |
| 检测/检验报告 | 产品检测、系统测试 |
| 咨询评估报告 | 尽职调查、风险评估 |

### 核心特性

```
┌─────────────────────────────────────────────────────────────┐
│                     Report-Master 核心架构                  │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  ┌──────────────┐    ┌──────────────┐    ┌──────────────┐  │
│  │  数据引擎    │───→│  智能分析    │───→│  报告生成    │  │
│  │  Data Engine │    │  Analytics   │    │  Generator   │  │
│  └──────────────┘    └──────────────┘    └──────────────┘  │
│         │                   │                   │          │
│         ↓                   ↓                   ↓          │
│  ┌─────────────────────────────────────────────────────┐  │
│  │              质量循环审核 (GPQCP)                    │  │
│  │         6步审核 + 3级验证 + 4类分级                  │  │
│  └─────────────────────────────────────────────────────┘  │
│                             │                              │
│                             ↓                              │
│  ┌─────────────────────────────────────────────────────┐  │
│  │              多格式输出引擎                          │  │
│  │    Word (.docx) / PDF / Markdown / HTML / 飞书Doc    │  │
│  └─────────────────────────────────────────────────────┘  │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

---

## 安装

```bash
# 通过 skillhub 安装（推荐）
skillhub install report-master

# 或通过 clawhub 安装
clawhub install report-master
```

### 依赖要求

- Python >= 3.9
- 已安装 doccraft / docx-generator / data-report-generator 技能
- 飞书授权（如需输出到飞书文档）

---

## 快速开始

### 1. 初始化报告项目

```bash
report-master init --name "海上风电EMC评估" --type emc-assessment
```

这将创建项目结构：
```
my-report-project/
├── config.yaml          # 项目配置
├── templates/           # 模板文件
│   ├── cover.docx       # 封面模板
│   ├── chapter-*.md     # 章节模板
│   └── styles.json      # 样式配置
├── data/                # 数据文件
│   ├── raw/             # 原始数据
│   └── processed/       # 处理后数据
├── assets/              # 图片、图表等资源
├── output/              # 输出目录
└── quality/             # 质量审核记录
```

### 2. 配置报告参数

编辑 `config.yaml`：

```yaml
report:
  name: "XXX海上风电场EMC影响评估报告"
  type: emc-assessment
  version: "v1.0"
  
metadata:
  client: "XXX能源有限公司"
  project_code: "EMC-2024-001"
  classification: "内部资料"  # 密级
  
authors:
  - name: "张三"
    role: "技术负责人"
    signature: true
  - name: "李四"
    role: "审核人"
    signature: true

standards:
  - "GJB 151B-2013"
  - "GJB 152A-97"
  - "GB/T 17626 系列"

quality:
  level: strict  # strict/normal/basic
  auto_check: true
  cross_validation: true
```

### 3. 生成报告

```bash
# 生成完整报告
report-master generate --config config.yaml --output output/

# 生成特定章节
report-master generate --chapter 3 --chapter 4

# 生成并自动审核
report-master generate --quality-check full
```

---

## 核心功能

### 功能1: 智能数据融合

**支持数据源**：
- CSV / Excel 表格数据
- JSON / YAML 结构化数据
- 数据库查询结果
- API接口数据
- 仿真软件输出（FEKO/CST/MATLAB）

**示例**：

```yaml
# config.yaml 数据源配置
data_sources:
  radar_params:
    type: csv
    path: data/raw/radar_parameters.csv
    mapping:
      name: "雷达名称"
      frequency: "工作频率(GHz)"
      power: "发射功率(kW)"
      
  simulation_results:
    type: json
    path: data/processed/feko_output.json
    extractor: "$.results.rcs_data"
    
  wind_farm_layout:
    type: database
    connection: "postgresql://..."
    query: "SELECT * FROM turbine_positions WHERE project_id = '001'"
```

### 功能2: 自动化图表生成

**内置图表类型**：

| 类型 | 用途 | 示例 |
|------|------|------|
| 时序图 | 趋势分析 | 干扰电平随时间变化 |
| 散点图 | 相关性分析 | RCS vs 方位角 |
| 热力图 | 空间分布 | 遮蔽区域分布 |
| 雷达图 | 多维度评估 | 综合影响评估 |
| 三维图 | 空间展示 | 风电场三维布局 |
| 甘特图 | 进度展示 | 项目时间线 |

**配置示例**：

```yaml
charts:
  screening_zone_map:
    type: polar
    data_source: simulation_results.screening_data
    title: "雷达遮蔽区域分析"
    x_axis: "方位角(°)"
    y_axis: "遮蔽角(°)"
    color_map: "jet"
    save_path: "assets/charts/screening_zone.png"
    
  rcs_variation:
    type: line
    data_source: simulation_results.rcs_data
    title: "风电机组RCS时变特性"
    multi_series: true
    legend: ["叶片", "塔筒", "机舱"]
```

### 功能3: 结构化章节生成

**报告结构配置**：

```yaml
structure:
  - id: "01"
    title: "项目概述"
    template: "chapter-01-overview.md"
    required: true
    
  - id: "02"
    title: "评估依据与方法"
    template: "chapter-02-methodology.md"
    required: true
    
  - id: "03"
    title: "电磁环境现状"
    template: "chapter-03-baseline.md"
    data_binding:
      - source: radar_params
        section: 3.1
      - source: comm_stations
        section: 3.2
    required: true
    
  - id: "04"
    title: "影响分析"
    template: "chapter-04-impact.md"
    subsections:
      - id: "04-01"
        title: "雷达探测性能影响"
        responsible: "radar-expert"
      - id: "04-02"
        title: "通信系统干扰分析"
        responsible: "comm-expert"
    required: true
    
  - id: "05"
    title: "缓解措施"
    template: "chapter-05-mitigation.md"
    required: true
    
  - id: "06"
    title: "结论与建议"
    template: "chapter-06-conclusion.md"
    required: true
    auto_generate: true  # 基于前文自动生成
```

### 功能4: 内置质量循环审核

**自动质量检查**：

```bash
# 执行完整质量审核
report-master quality-check --level strict

# 检查特定维度
report-master quality-check --dimension data-consistency
report-master quality-check --dimension standard-compliance
report-master quality-check --dimension calculation-accuracy
```

**输出质量报告**：

```
《质量审核报告》
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
审核时间: 2024-03-20 14:30:00
审核级别: Strict

总体评分: 87/100 【B级】

问题统计:
• 🔴 致命问题: 0
• 🟠 严重问题: 2
• 🟡 一般问题: 5
• 🟢 优化建议: 3

详细问题列表:
...

整改建议:
...
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

### 功能5: 多格式输出

```bash
# Word文档（默认）
report-master export --format docx

# PDF（需安装依赖）
report-master export --format pdf

# Markdown
report-master export --format md

# 飞书文档
report-master export --format feishu-doc \
  --folder-token "fld_xxx" \
  --title "XXX评估报告"

# 批量输出
report-master export --format all
```

---

## 模板系统

### 模板语法

使用 Jinja2 模板引擎：

```markdown
# {{ report.title }}

## 1. 项目概况

项目名称：**{{ metadata.project_name }}**
委托单位：{{ metadata.client }}
评估单位：{{ metadata.organization }}

## 2. 评估对象

本次评估涉及 {{ data.turbines | length }} 台风电机组，
总装机容量 {{ data.total_capacity }} MW。

{% for turbine in data.turbines %}
### 2.{{ loop.index }} {{ turbine.name }}

- 机型：{{ turbine.model }}
- 轮毂高度：{{ turbine.hub_height }} m
- 叶片长度：{{ turbine.blade_length }} m
- 坐标：({{ turbine.lon }}, {{ turbine.lat }})

{% endfor %}

## 3. 计算结果

根据仿真分析，风电场对雷达的遮蔽角为 
{{ results.screening_angle }}°，
盲区占比 {{ results.blind_zone_ratio | percent }}。

{% if results.blind_zone_ratio > 0.05 %}
⚠️ **注意**：盲区占比超过5%，建议采取缓解措施。
{% endif %}

{{ insert_chart('screening_zone_map') }}

{{ insert_table('rcs_summary', caption='风电机组RCS统计表') }}
```

### 内置模板库

```bash
# 列出可用模板
report-master template list

# 使用内置模板
report-master init --template emc-assessment
report-master init --template environmental-eia
report-master init --template safety-assessment
report-master init --template feasibility-study

# 自定义模板
report-master template create --name my-template --based-on emc-assessment
```

---

## 质量循环集成

### 配置质量审核

```yaml
quality:
  # 审核级别
  level: strict  # strict / normal / basic
  
  # 启用/禁用检查项
  checks:
    completeness: true
    data_consistency: true
    calculation_accuracy: true
    standard_compliance: true
    logical_coherence: true
    expression_normative: true
    
  # 交叉验证配置
  cross_validation:
    enabled: true
    experts:
      - domain: radar
        reviewer: "鹰眼"
      - domain: communication
        reviewer: "信使"
      - domain: simulation
        reviewer: "代码大师"
        
  # 自动修复建议
  auto_suggest: true
  
  # 问题分级阈值
  thresholds:
    critical: 0      # 致命问题允许数量
    major: 2         # 严重问题允许数量
    minor: 10        # 一般问题允许数量
```

### 质量审核工作流

```bash
# 1. 生成报告
report-master generate

# 2. 自验证
report-master quality-check --stage self

# 3. 同行评审
report-master quality-check --stage peer

# 4. 独立审核
report-master quality-check --stage audit

# 5. 生成质量意见书
report-master quality-report --output quality/QA-report.md
```

---

## 协作与版本管理

### 飞书集成

```bash
# 同步到飞书知识库
report-master sync --to feishu-wiki \
  --space-id "xxx" \
  --parent-node "xxx"

# 创建协作任务
report-master task create \
  --title "审核第4章" \
  --assignee "ou_xxx" \
  --due "2024-03-25"

# 发送进度通知
report-master notify --channel feishu \
  --message "第3章已完成初稿，请审核"
```

### Git集成

```bash
# 提交报告版本
report-master git commit --message "完成第4章编写" --tag v0.3

# 对比版本差异
report-master git diff v0.2 v0.3

# 查看变更历史
report-master git log
```

---

## API接口

### Python API

```python
from report_master import ReportEngine, QualityChecker

# 初始化报告引擎
engine = ReportEngine(config_path="config.yaml")

# 加载数据
engine.load_data("radar_params", "data/radar.csv")
engine.load_data("simulation", "data/feko.json")

# 生成报告
doc = engine.generate()

# 质量检查
checker = QualityChecker(level="strict")
result = checker.check(doc)

if result.passed:
    # 输出到Word
    doc.export("output/report.docx")
    
    # 同步到飞书
    doc.sync_to_feishu(folder_token="fld_xxx")
else:
    # 输出问题清单
    result.export_issues("quality/issues.json")
```

### CLI 完整命令参考

```bash
# 项目初始化
report-master init [OPTIONS]
  --name TEXT              项目名称
  --type TEXT              报告类型
  --template TEXT          模板名称
  --output-dir PATH        输出目录

# 报告生成
report-master generate [OPTIONS]
  --config PATH            配置文件路径
  --chapter TEXT           指定章节（可多次）
  --data-dir PATH          数据目录
  --output PATH            输出文件
  --quality-check TEXT     质量检查级别
  
# 质量审核
report-master quality-check [OPTIONS]
  --config PATH            配置文件
  --level TEXT             审核级别
  --dimension TEXT         检查维度
  --stage TEXT             审核阶段
  --output PATH            输出路径
  
# 格式导出
report-master export [OPTIONS]
  --input PATH             输入文件
  --format TEXT            输出格式
  --output PATH            输出路径
  
# 数据管理
report-master data [OPTIONS] COMMAND
  import                   导入数据
  validate                 验证数据
  transform                转换数据
  
# 模板管理
report-master template [OPTIONS] COMMAND
  list                     列出模板
  create                   创建模板
  edit                     编辑模板
  
# 飞书集成
report-master feishu [OPTIONS] COMMAND
  upload                   上传到云空间
  create-doc               创建云文档
  sync-wiki                同步到知识库
```

---

## 最佳实践

### 实践1: 数据驱动报告

```python
# 将数据与报告分离，便于更新
config.yaml:
  data_binding:
    - source: "wind_farm_data"
      target: "chapter_2_1"
      auto_update: true

# 数据更新后自动重生成
report-master generate --update-data-only
```

### 实践2: 渐进式质量管控

```bash
# 每完成一章即进行质量检查
for chapter in 01 02 03 04 05 06; do
  report-master generate --chapter $chapter
  report-master quality-check --chapter $chapter --quick
done

# 最终完整审核
report-master quality-check --full
```

### 实践3: 模板继承与复用

```yaml
# base-template.yaml
templates:
  base:
    styles: "styles/standard.json"
    header: "templates/header.md"
    footer: "templates/footer.md"
    
  emc-assessment:
    extends: base
    chapters: ["01", "02", "03", "04", "05", "06"]
    standards: ["GJB 151B", "GJB 152A"]
    
  wind-farm-emc:
    extends: emc-assessment
    custom_charts: ["screening_map", "rcs_analysis"]
```

---

## 故障排查

### 常见问题

**Q: 生成报告时提示"数据绑定失败"**
```bash
# 检查数据格式
report-master data validate --source radar_params

# 查看数据映射
report-master data inspect --source radar_params
```

**Q: 质量检查不通过但无法定位问题**
```bash
# 详细输出问题位置
report-master quality-check --verbose --output debug/

# 查看具体章节问题
report-master quality-check --chapter 04 --dimension calculation
```

**Q: 飞书同步失败**
```bash
# 检查授权状态
report-master feishu auth status

# 重新授权
report-master feishu auth refresh
```

---

## 开发路线图

### v1.0 (当前版本)
- ✅ 基础报告生成
- ✅ 质量循环审核
- ✅ 多格式输出
- ✅ 飞书集成

### v1.1 (计划中)
- 🚧 AI辅助写作
- 🚧 智能图表推荐
- 🚧 协作批注功能

### v1.2 (规划中)
- 📋 多语言支持
- 📋 自定义审核规则
- 📋 高级数据可视化

---

## 许可证

MIT License

---

## 支持与反馈

- 📧 邮箱：support@greatwall-digital.com
- 💬 飞书群：长城数字技术支持
- 📖 文档：https://docs.greatwall-digital.com/report-master

---

> **让每一份专业评估报告都成为精品！**
> 
> **从数据到交付，report-master 全程护航。**
