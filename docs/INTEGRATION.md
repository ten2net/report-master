# 集成指南

## 飞书集成

### 配置

在 `config.yaml` 中添加：

```yaml
feishu:
  enabled: true
  folder_token: "fld_xxx"
```

### 使用

```python
doc.sync_to_feishu()
```

## Git 集成

### 版本管理

```bash
report-master git commit -m "完成第3章"
report-master git tag v0.5
```

## CI/CD 集成

### GitHub Actions

```yaml
name: Generate Report
on: [push]
jobs:
  build:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - name: Generate Report
        run: |
          pip install report-master
          report-master generate
```
