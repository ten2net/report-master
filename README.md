# Report Master

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.9+](https://img.shields.io/badge/python-3.9+-blue.svg)](https://www.python.org/downloads/)
[![GitHub Stars](https://img.shields.io/github/stars/ten2net/report-master?style=social)](https://github.com/ten2net/report-master)

**专业评估报告生成大师** —— 从数据到交付的全流程报告工程化解决方案

[English](README_EN.md) | [简体中文](README.md)

---

## 🎯 项目简介

Report Master 是一个企业级专业评估报告生成框架，集成了：

- 📊 **多源数据融合** —— 支持 CSV/Excel/JSON/数据库/API 等多种数据源
- 📝 **结构化报告生成** —— 基于 Jinja2 模板引擎的灵活文档构建
- 🔍 **内置质量循环审核** —— GPQCP (通用评估报告质量循环工作程序)
- 📋 **行业标准模板库** —— EMC评估/环评/安全评估/可研报告等
- 🎯 **一键多格式输出** —— Word/PDF/Markdown/HTML/飞书文档

### 适用场景

| 场景 | 说明 |
|------|------|
| 技术评估报告 | EMC评估、安全评估、环评、能评 |
| 可行性研究报告 | 项目可研、方案论证 |
| 影响评估报告 | 电磁影响、环境影响、社会影响 |
| 检测/检验报告 | 产品检测、系统测试 |
| 咨询评估报告 | 尽职调查、风险评估 |

---

## 🚀 快速开始

### 安装

```bash
# 克隆仓库
git clone https://github.com/ten2net/report-master.git
cd report-master

# 安装依赖
pip install -r requirements.txt

# 安装 report-master
pip install -e .
```

### 一分钟上手

```bash
# 1. 初始化报告项目
report-master init --name "海上风电EMC评估" --type emc-assessment

# 2. 编辑配置 config.yaml
# 设置数据源、报告结构、质量标准等

# 3. 生成报告并自动审核
report-master generate --quality-check strict

# 4. 导出多格式
report-master export --format docx,pdf
```

---

## 📖 核心特性

### 1. 多源数据融合 (Data Fusion)

```yaml
# config.yaml 示例
data_sources:
  radar_params:
    type: csv
    path: data/radar_parameters.csv
    
  simulation_results:
    type: json
    path: data/feko_output.json
    
  wind_farm_layout:
    type: database
    connection: "postgresql://..."
    query: "SELECT * FROM turbines"
```

### 2. 智能图表生成 (Chart Generation)

支持 8 种专业图表类型：
- 时序图 / 散点图 / 热力图
- 雷达图 / 三维图 / 甘特图
- 极坐标图 / 组合图表

### 3. 结构化报告生成 (Report Generation)

基于 Jinja2 的模板系统：

```markdown
# {{ report.title }}

## 项目概况

项目名称：**{{ metadata.project_name }}**
委托单位：{{ metadata.client }}

## 数据分析

{% for turbine in data.turbines %}
### {{ turbine.name }}
- 机型：{{ turbine.model }}
- 轮毂高度：{{ turbine.hub_height }} m
{% endfor %}

{{ insert_chart('screening_zone_map') }}
```

### 4. 内置质量循环审核 (GPQCP)

**六步审核流程**：
```
接收策划 → 初扫全貌 → 深度审核 → 交叉验证 → 汇总反馈 → 跟进闭环
```

**三级验证体系**：
- L1: 自验证 (Self-Check)
- L2: 同行评审 (Peer Review)
- L3: 独立审核 (Independent Audit)

**四类问题分级**：
- 🔴 致命问题 (Critical) —— 必须整改
- 🟠 严重问题 (Major) —— 强烈建议整改
- 🟡 一般问题 (Minor) —— 建议整改
- 🟢 优化建议 (Suggestion) —— 锦上添花

### 5. 多格式输出 (Multi-Format Export)

```bash
report-master export --format docx    # Microsoft Word
report-master export --format pdf     # PDF文档
report-master export --format md      # Markdown
report-master export --format html    # HTML网页
report-master export --format feishu  # 飞书文档
```

---

## 🏗️ 项目结构

```
report-master/
├── report_master/          # 核心源码
│   ├── __init__.py
│   ├── engine.py          # 报告引擎
│   ├── data_fusion.py     # 数据融合
│   ├── chart_gen.py       # 图表生成
│   ├── quality/           # 质量审核模块
│   │   ├── __init__.py
│   │   ├── gpqcp.py       # GPQCP框架
│   │   ├── checker.py     # 质量检查器
│   │   └── validators.py  # 验证器
│   ├── templates/         # 内置模板
│   │   ├── emc-assessment/
│   │   ├── environmental-eia/
│   │   └── ...
│   └── exporters/         # 输出模块
│       ├── docx_exporter.py
│       ├── pdf_exporter.py
│       └── feishu_exporter.py
├── docs/                   # 文档
│   ├── GPQCP.md           # 质量循环框架
│   └── API.md             # API文档
├── examples/               # 示例
├── tests/                  # 测试
├── README.md              # 本文件
├── LICENSE                # MIT许可证
├── requirements.txt       # 依赖
└── setup.py               # 安装配置
```

---

## 📚 文档

- [GPQCP 质量循环框架](docs/GPQCP.md) —— 通用评估报告质量循环工作程序
- [API 文档](docs/API.md) —— Python API 参考
- [使用示例](examples/) —— 各种场景的使用示例
- [集成指南](docs/INTEGRATION.md) —— 与飞书/Git 等工具集成

---

## 🔧 高级用法

### 飞书集成

```python
from report_master import ReportEngine

engine = ReportEngine("config.yaml")
doc = engine.generate()

# 同步到飞书云文档
doc.sync_to_feishu(folder_token="fld_xxx")

# 创建飞书任务
from report_master.integrations import FeishuTask
task = FeishuTask()
task.create(title="审核第4章", assignee="ou_xxx")
```

### 自定义模板

```bash
# 基于现有模板创建自定义模板
report-master template create \
  --name my-emc-template \
  --based-on emc-assessment

# 编辑 templates/my-emc-template/ 目录下的文件
# 然后使用
report-master init --template my-emc-template
```

### 质量审核 API

```python
from report_master.quality import QualityChecker

checker = QualityChecker(level="strict")
result = checker.check(doc)

if result.passed:
    print(f"✅ 质量等级: {result.grade}")
else:
    for issue in result.critical_issues:
        print(f"🔴 {issue.description}")
```

---

## 🤝 贡献指南

欢迎提交 Issue 和 Pull Request！

1. Fork 本仓库
2. 创建特性分支 (`git checkout -b feature/amazing-feature`)
3. 提交更改 (`git commit -m 'Add amazing feature'`)
4. 推送到分支 (`git push origin feature/amazing-feature`)
5. 创建 Pull Request

---

## 📄 许可证

本项目采用 [MIT 许可证](LICENSE) 开源。

---

## 🙏 致谢

- [doccraft](https://github.com/...) - 文档生成基础
- [docx-generator](https://github.com/...) - Word文档生成
- [data-report-generator](https://github.com/...) - 数据报告生成

---

## 📮 联系我们

- 📧 邮箱: support@greatwall-digital.com
- 💬 飞书群: 长城数字技术支持
- 🐛 Issues: [GitHub Issues](https://github.com/ten2net/report-master/issues)

---

> **让每一份专业评估报告都成为精品！**
> 
> **从数据到交付，Report Master 全程护航。**
