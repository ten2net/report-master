"""
Report Master - 专业评估报告生成大师

从数据到交付的全流程报告工程化解决方案
"""

__version__ = "1.0.0"
__author__ = "长城数字 (GreatWall Digital)"
__license__ = "MIT"

from .engine import ReportEngine
from .quality import QualityChecker

__all__ = ["ReportEngine", "QualityChecker", "__version__"]
