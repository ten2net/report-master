"""
报告引擎核心模块
"""

import yaml
import json
from pathlib import Path
from typing import Dict, List, Optional, Any
from jinja2 import Environment, FileSystemLoader, Template


class ReportEngine:
    """报告生成引擎"""
    
    def __init__(self, config_path: Optional[str] = None):
        """
        初始化报告引擎
        
        Args:
            config_path: 配置文件路径
        """
        self.config = {}
        self.data = {}
        self.template_env = None
        
        if config_path:
            self.load_config(config_path)
    
    def load_config(self, path: str) -> "ReportEngine":
        """加载配置文件"""
        config_path = Path(path)
        if not config_path.exists():
            raise FileNotFoundError(f"配置文件不存在: {path}")
        
        with open(config_path, "r", encoding="utf-8") as f:
            self.config = yaml.safe_load(f)
        
        # 初始化模板环境
        template_dir = Path(__file__).parent / "templates"
        self.template_env = Environment(loader=FileSystemLoader(template_dir))
        
        return self
    
    def load_data(self, name: str, path: str, data_type: str = "auto") -> "ReportEngine":
        """
        加载数据源
        
        Args:
            name: 数据源名称
            path: 数据文件路径
            data_type: 数据类型 (csv, json, yaml, auto)
        """
        import pandas as pd
        
        data_path = Path(path)
        if not data_path.exists():
            raise FileNotFoundError(f"数据文件不存在: {path}")
        
        if data_type == "auto":
            data_type = data_path.suffix.lower().strip(".")
        
        if data_type == "csv":
            self.data[name] = pd.read_csv(path)
        elif data_type == "json":
            with open(path, "r", encoding="utf-8") as f:
                self.data[name] = json.load(f)
        elif data_type == "yaml" or data_type == "yml":
            with open(path, "r", encoding="utf-8") as f:
                self.data[name] = yaml.safe_load(f)
        else:
            raise ValueError(f"不支持的数据类型: {data_type}")
        
        return self
    
    def generate(self, template_name: str = "default") -> "ReportDocument":
        """
        生成报告
        
        Args:
            template_name: 模板名称
            
        Returns:
            ReportDocument 对象
        """
        return ReportDocument(self.config, self.data, template_name)
    
    def generate_chapter(self, chapter_id: str) -> "ReportDocument":
        """生成指定章节"""
        return self.generate(f"chapter_{chapter_id}")


class ReportDocument:
    """报告文档对象"""
    
    def __init__(self, config: Dict, data: Dict, template_name: str):
        self.config = config
        self.data = data
        self.template_name = template_name
        self.content = ""
    
    def export(self, path: str, format: str = "auto") -> str:
        """
        导出报告
        
        Args:
            path: 输出路径
            format: 输出格式 (docx, pdf, md, html, auto)
            
        Returns:
            输出文件路径
        """
        if format == "auto":
            format = Path(path).suffix.lower().strip(".")
        
        if format == "md":
            return self._export_markdown(path)
        elif format == "docx":
            return self._export_docx(path)
        elif format == "html":
            return self._export_html(path)
        elif format == "pdf":
            return self._export_pdf(path)
        else:
            raise ValueError(f"不支持的输出格式: {format}")
    
    def _export_markdown(self, path: str) -> str:
        """导出为 Markdown"""
        with open(path, "w", encoding="utf-8") as f:
            f.write(self.content)
        return path
    
    def _export_docx(self, path: str) -> str:
        """导出为 Word 文档"""
        # 这里集成 docx-generator
        try:
            from docx import Document
            doc = Document()
            doc.add_heading(self.config.get("report", {}).get("name", "报告"), 0)
            doc.add_paragraph(self.content)
            doc.save(path)
            return path
        except ImportError:
            raise ImportError("请安装 python-docx: pip install python-docx")
    
    def _export_html(self, path: str) -> str:
        """导出为 HTML"""
        html_content = f"""
        <!DOCTYPE html>
        <html>
        <head>
            <meta charset="utf-8">
            <title>{self.config.get("report", {}).get("name", "报告")}</title>
        </head>
        <body>
            {self.content}
        </body>
        </html>
        """
        with open(path, "w", encoding="utf-8") as f:
            f.write(html_content)
        return path
    
    def _export_pdf(self, path: str) -> str:
        """导出为 PDF"""
        # 这里集成 weasyprint 或其他 PDF 库
        raise NotImplementedError("PDF导出功能待实现")
    
    def sync_to_feishu(self, folder_token: str = None, title: str = None) -> str:
        """
        同步到飞书云文档
        
        Args:
            folder_token: 飞书文件夹 token
            title: 文档标题
            
        Returns:
            飞书文档 URL
        """
        # 这里集成 feishu-doc 技能
        raise NotImplementedError("飞书同步功能需要配置 feishu-doc 集成")
