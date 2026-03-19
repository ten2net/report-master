# API 文档

## ReportEngine

### 初始化

```python
from report_master import ReportEngine

engine = ReportEngine("config.yaml")
```

### 加载数据

```python
engine.load_data("radar_params", "data/radar.csv")
engine.load_data("simulation", "data/results.json")
```

### 生成报告

```python
doc = engine.generate()
```

## QualityChecker

### 初始化

```python
from report_master.quality import QualityChecker

checker = QualityChecker(level="strict")
```

### 执行检查

```python
result = checker.check(doc)

if result.passed:
    print(f"质量等级: {result.grade}")
else:
    for issue in result.critical_issues:
        print(f"致命问题: {issue.description}")
```

## ReportDocument

### 导出

```python
doc.export("report.docx")
doc.export("report.pdf")
```

### 飞书同步

```python
doc.sync_to_feishu(folder_token="fld_xxx")
```
