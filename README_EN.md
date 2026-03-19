# Report Master

企业级专业评估报告生成框架

---

## 快速开始

```bash
pip install report-master
```

```python
from report_master import ReportEngine

engine = ReportEngine("config.yaml")
doc = engine.generate()
doc.export("report.docx")
```

---

## 文档

- [完整文档](docs/)
- [API参考](docs/API.md)
- [使用示例](examples/)

---

## 许可证

MIT License
