# Report-Master 与 GPQCP 质量循环整合指南

## 概述

本指南说明如何将 **report-master** 技能与 **GPQCP (通用评估报告质量循环工作程序)** 整合使用，实现从数据到交付的全流程质量管控。

---

## 整合架构

```
┌─────────────────────────────────────────────────────────────────┐
│                     报告生成与质量管控整合架构                   │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│   Report-Master (报告生成引擎)                                   │
│   ┌──────────────────────────────────────────────────────┐     │
│   │  数据融合 → 智能分析 → 章节生成 → 图表渲染 → 文档输出 │     │
│   └────────────────────────┬─────────────────────────────┘     │
│                            │                                    │
│                            ▼                                    │
│   GPQCP (质量循环框架)                                          │
│   ┌──────────────────────────────────────────────────────┐     │
│   │  6步审核流程                                          │     │
│   │  ├─ Step1: 接收与策划                                 │     │
│   │  ├─ Step2: 初扫全貌                                   │     │
│   │  ├─ Step3: 逐章深度审核 ← 自动化检查点                │     │
│   │  ├─ Step4: 交叉验证   ← 专家AI验证                    │     │
│   │  ├─ Step5: 汇总反馈   ← 自动生成意见书                │     │
│   │  └─ Step6: 跟进闭环   ← 问题跟踪系统                  │     │
│   │                                                       │     │
│   │  3级验证体系                                          │     │
│   │  ├─ L1: 自验证 (Self-Check)                          │     │
│   │  ├─ L2: 同行评审 (Peer Review)                       │     │
│   │  └─ L3: 独立审核 (Independent Audit)                 │     │
│   │                                                       │     │
│   │  4类问题分级                                          │     │
│   │  ├─ 🔴 致命问题 (Critical)                           │     │
│   │  ├─ 🟠 严重问题 (Major)                              │     │
│   │  ├─ 🟡 一般问题 (Minor)                              │     │
│   │  └─ 🟢 优化建议 (Suggestion)                         │     │
│   └──────────────────────────────────────────────────────┘     │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
```

---

## 整合工作流程

### 阶段1: 项目初始化 (GPQCP Step 1)

```bash
# 使用 report-master 初始化项目
report-master init \
  --name "海上风电EMC评估" \
  --type emc-assessment \
  --output-dir ./projects/emc-2024-001

# 生成质量计划
# 自动创建 quality/plan.md
```

**生成的质量计划包括**：
- 质量标准清单 (GJB/GB/IEC标准)
- 审核团队配置
- 检查清单模板
- 时间节点计划

---

### 阶段2: 数据准备与自验证 (GPQCP L1)

```bash
# 导入数据
cd projects/emc-2024-001
report-master data import --source radar_params --file data/radar.csv
report-master data import --source simulation --file data/feko/

# 数据自验证 (L1: Self-Check)
report-master data validate --all
report-master quality-check --stage self --dimension data-consistency
```

**自验证检查项**：
- [ ] 数据完整性（无缺失值）
- [ ] 数据格式正确性
- [ ] 数值范围合理性
- [ ] 单位统一性

---

### 阶段3: 报告生成与初扫 (GPQCP Step 2)

```bash
# 生成报告初稿
report-master generate \
  --config config.yaml \
  --output output/v0.1-draft.docx

# 初扫全貌检查
report-master quality-check --stage initial-scan
```

**初扫检查项**：
- [ ] 章节结构完整性
- [ ] 附件齐全性
- [ ] 数据量级合理性
- [ ] 标准时效性

---

### 阶段4: 深度审核与交叉验证 (GPQCP Step 3-4)

```bash
# 逐章深度审核
report-master quality-check --stage deep-review --chapter 04
report-master quality-check --stage deep-review --chapter 05

# 三专家交叉验证
report-master quality-check --stage cross-validation \
  --expert radar \
  --expert communication \
  --expert simulation
```

**深度审核维度**：
1. **资料完整性** - 附件、数据源、资质证明
2. **技术准确性** - 数据一致性、计算正确性、单位规范
3. **标准符合性** - 标准版本、方法合规、限值正确
4. **逻辑严密性** - 因果链、证据链、结论支撑
5. **表达规范性** - 术语统一、图表规范、语言精炼

**交叉验证矩阵**：

| 验证项 | 雷达专家 | 通信专家 | 仿真专家 |
|--------|----------|----------|----------|
| 雷达遮蔽计算 | ✅ 主审 | 🔍 复核 | 📊 数据 |
| 频谱干扰分析 | 🔍 复核 | ✅ 主审 | 📊 数据 |
| RCS数值验证 | 📊 数据 | 🔍 复核 | ✅ 主审 |
| 计算结果一致性 | 🔍 复核 | 🔍 复核 | 🔍 复核 |

---

### 阶段5: 质量意见书生成 (GPQCP Step 5)

```bash
# 生成质量审核意见书
report-master quality-report \
  --input output/v0.1-draft.docx \
  --output quality/QA-report-v0.1.md \
  --format standard

# 生成问题跟踪表
report-master quality-tracker --export quality/issues-tracker.xlsx
```

**质量意见书内容**：
```
《XXX评估报告质量审核意见书》
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
报告版本: v0.1-draft
审核日期: 2024-03-20

总体评价: 【有条件通过】B级 (87/100)

问题统计:
• 🔴 致命问题: 0
• 🟠 严重问题: 2
• 🟡 一般问题: 5
• 🟢 优化建议: 3

严重问题详情:
1. [QA-001] 第4.2节 RCS数值与第3.1节数据源不一致
   建议: 统一使用FEKO仿真结果，修正为 xx dBm²

2. [QA-002] 缺少GJB 1389A标准引用
   建议: 在第2章增加该标准引用

整改要求:
• 严重问题必须在v0.2版本前完成整改
• 一般问题建议在v0.3版本前完成

审核人: 啄木鸟(质量检察官) + 鹰眼/信使/代码大师
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

---

### 阶段6: 整改闭环 (GPQCP Step 6)

```bash
# 查看问题清单
report-master quality-tracker list --status open

# 标记问题已整改
report-master quality-tracker update QA-001 --status resolved

# 重新审核
report-master quality-check --stage follow-up --issues QA-001,QA-002

# 生成整改验证报告
report-master quality-report --verify --output quality/verification-report.md
```

**整改验证流程**：
1. 编制方根据意见书整改
2. 质量检察官复核整改结果
3. 确认通过后签字放行
4. 生成最终版本

---

## 配置整合示例

### config.yaml (整合配置)

```yaml
# ==================== Report-Master 配置 ====================
report:
  name: "XX海上风电场EMC影响评估报告"
  type: emc-assessment
  version: "v1.0"
  
metadata:
  client: "XX新能源有限公司"
  project_code: "EMC-2024-001"
  organization: "长城数字"
  classification: "内部资料"

# ==================== 数据源配置 ====================
data_sources:
  radar_params:
    type: csv
    path: data/radar_stations.csv
    validation:
      - check: not_null
        columns: [name, frequency, power]
      - check: range
        column: frequency
        min: 0.1
        max: 100
        unit: GHz
        
  simulation_results:
    type: json
    path: data/feko_output.json
    validation:
      - check: schema
        schema: schemas/feko-output.json

# ==================== GPQCP 质量循环配置 ====================
quality:
  # 审核级别
  level: strict
  
  # 六步审核流程配置
  workflow:
    step1_plan: true
    step2_initial_scan: true
    step3_deep_review: true
    step4_cross_validation: true
    step5_feedback: true
    step6_closure: true
  
  # 三级验证体系
  validation_levels:
    l1_self_check:
      enabled: true
      auto_check: true
    l2_peer_review:
      enabled: true
      reviewers: ["技术负责人"]
    l3_independent_audit:
      enabled: true
      auditors: ["质量检察官"]
  
  # 交叉验证配置
  cross_validation:
    enabled: true
    experts:
      - name: "鹰眼"
        domain: radar
        checks: [radar_params, screening_calc, rcs_analysis]
      - name: "信使"
        domain: communication
        checks: [spectrum_analysis, interference_margin]
      - name: "代码大师"
        domain: simulation
        checks: [simulation_model, mesh_strategy, algorithm]
  
  # 问题分级阈值
  thresholds:
    critical: 0      # 致命问题允许数量
    major: 2         # 严重问题允许数量  
    minor: 10        # 一般问题允许数量
    
  # 检查项配置
  checks:
    completeness:
      enabled: true
      weight: 0.2
    data_consistency:
      enabled: true
      weight: 0.25
      auto_check: true
    calculation_accuracy:
      enabled: true
      weight: 0.25
      auto_check: true
    standard_compliance:
      enabled: true
      weight: 0.15
      standards: ["GJB 151B", "GJB 152A", "GJB 1389A", "GB/T 17626"]
    logical_coherence:
      enabled: true
      weight: 0.1
    expression_normative:
      enabled: true
      weight: 0.05

# ==================== 输出配置 ====================
output:
  formats: [docx, pdf, feishu-doc]
  auto_numbering: true
  template: templates/emc-standard
  
# ==================== 飞书集成配置 ====================  
feishu:
  enabled: true
  folder_token: "fld_xxx"
  wiki_space: "xxx"
  notify_on_complete: true
```

---

## 质量检查清单模板

### 通用检查清单 (GPQCP标准)

```yaml
# quality/checklist.yaml
checklist:
  # ========== 完整性检查 ==========
  completeness:
    - id: C-001
      item: "封面信息完整（名称、单位、日期、版本）"
      category: structure
      
    - id: C-002
      item: "目录与正文对应"
      category: structure
      
    - id: C-003
      item: "必备附件齐全"
      category: appendix
      auto_check: true
      
    - id: C-004
      item: "签字盖章页完整"
      category: appendix
  
  # ========== 技术准确性检查 ==========
  accuracy:
    - id: A-001
      item: "核心参数全文一致"
      category: data
      auto_check: true
      cross_ref: true
      
    - id: A-002
      item: "计算公式正确"
      category: calculation
      expert_verify: simulation
      
    - id: A-003
      item: "单位使用规范统一"
      category: unit
      auto_check: true
      
    - id: A-004
      item: "数据量级合理"
      category: data
      expert_verify: all
  
  # ========== 标准符合性检查 ==========
  compliance:
    - id: S-001
      item: "引用标准为现行有效版本"
      category: standard
      auto_check: true
      
    - id: S-002
      item: "评估方法符合标准要求"
      category: method
      expert_verify: all
      
    - id: S-003
      item: "限值/阈值使用正确"
      category: threshold
      expert_verify: all
  
  # ========== 逻辑严密性检查 ==========
  logic:
    - id: L-001
      item: "问题-分析-结论逻辑链完整"
      category: coherence
      
    - id: L-002
      item: "因果关系清晰"
      category: causality
      
    - id: L-003
      item: "数据证据链闭环"
      category: evidence
  
  # ========== 表达规范性检查 ==========
  expression:
    - id: E-001
      item: "专业术语统一"
      category: terminology
      auto_check: true
      
    - id: E-002
      item: "图表格式规范"
      category: figure
      
    - id: E-003
      item: "语言精炼无空话"
      category: language
```

---

## 飞书协作集成

### 自动化工作流

```python
# 完整工作流脚本示例
# scripts/generate-and-qa.py

import report_master
from report_master import ReportEngine, QualityChecker
from report_master.integrations import FeishuNotifier

def full_workflow():
    # 1. 初始化
    engine = ReportEngine("config.yaml")
    
    # 2. 数据加载与L1自验证
    engine.load_data()
    engine.self_check()
    
    # 3. 生成报告
    doc = engine.generate()
    
    # 4. L2同行评审
    peer_review = QualityChecker(level="normal")
    peer_result = peer_review.check(doc, stage="peer")
    
    if not peer_result.passed:
        doc = engine.revise(peer_result.issues)
    
    # 5. L3独立审核（交叉验证）
    audit = QualityChecker(level="strict")
    audit_result = audit.check(doc, stage="audit", cross_validation=True)
    
    # 6. 生成质量意见书
    qa_report = audit_result.generate_report()
    
    # 7. 输出
    if audit_result.grade in ['A', 'B']:
        # 导出多格式
        doc.export("output/final.docx")
        doc.export("output/final.pdf")
        
        # 同步到飞书
        doc.sync_to_feishu()
        
        # 发送通知
        notifier = FeishuNotifier()
        notifier.send(
            to="project-group",
            message=f"报告生成完成，质量等级：{audit_result.grade}"
        )
        
        return True
    else:
        # 需要整改
        qa_report.export("quality/issues.md")
        return False

if __name__ == "__main__":
    success = full_workflow()
    sys.exit(0 if success else 1)
```

---

## 快速命令参考

```bash
# ========== 完整工作流 ==========

# 一键生成并审核
report-master full-pipeline \
  --config config.yaml \
  --quality strict \
  --export docx,pdf,feishu

# ========== 分步执行 ==========

# 1. 初始化
report-master init --name PROJECT --type emc-assessment

# 2. 数据验证
report-master data validate --all

# 3. 生成
report-master generate --output draft.docx

# 4. 质量审核
report-master quality-check --full --export qa-report.md

# 5. 整改后重新生成
report-master generate --revise --output final.docx

# 6. 导出
report-master export --format all

# ========== 质量专项 ==========

# 快速质量检查
report-master qa --quick

# 特定维度检查
report-master qa --dimension data-consistency

# 交叉验证
report-master qa --cross-validation --experts radar,comm,sim

# 生成意见书
report-master qa-report --template standard
```

---

## 总结

**Report-Master + GPQCP 整合价值**：

1. **效率提升** - 自动化生成 + 自动化审核 = 节省70%人工
2. **质量保障** - 六步审核 + 三级验证 = 零致命问题
3. **知识沉淀** - 模板复用 + 问题库 = 持续改进
4. **协作顺畅** - 飞书集成 + 问题追踪 = 透明可控

**核心原则**：
> **"让技术做重复的事，让人做判断的事。"**
> 
> **"质量不是事后检查，而是全程守护。"**
