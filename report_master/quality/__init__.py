"""
GPQCP - 通用评估报告质量循环工作程序

General Purpose Quality Cycle Procedure
"""

from enum import Enum
from dataclasses import dataclass, field
from typing import List, Dict, Optional
from datetime import datetime


class IssueLevel(Enum):
    """问题级别"""
    CRITICAL = "critical"      # 🔴 致命问题
    MAJOR = "major"            # 🟠 严重问题
    MINOR = "minor"            # 🟡 一般问题
    SUGGESTION = "suggestion"  # 🟢 优化建议


class ValidationLevel(Enum):
    """验证级别"""
    SELF = "self"              # L1: 自验证
    PEER = "peer"              # L2: 同行评审
    AUDIT = "audit"            # L3: 独立审核


@dataclass
class QualityIssue:
    """质量问题"""
    id: str
    level: IssueLevel
    description: str
    location: str
    suggestion: str
    reference: str = ""
    status: str = "open"  # open, resolved, verified
    created_at: datetime = field(default_factory=datetime.now)
    resolved_at: Optional[datetime] = None


@dataclass
class QualityResult:
    """质量审核结果"""
    passed: bool
    grade: str  # A, B, C, D
    score: float
    issues: List[QualityIssue] = field(default_factory=list)
    summary: str = ""
    
    @property
    def critical_issues(self) -> List[QualityIssue]:
        """致命问题列表"""
        return [i for i in self.issues if i.level == IssueLevel.CRITICAL]
    
    @property
    def major_issues(self) -> List[QualityIssue]:
        """严重问题列表"""
        return [i for i in self.issues if i.level == IssueLevel.MAJOR]
    
    def generate_report(self) -> str:
        """生成质量审核报告"""
        report = f"""
# 质量审核报告

**审核时间**: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}
**总体评价**: {'通过' if self.passed else '不通过'} ({self.grade}级)
**综合得分**: {self.score:.1f}/100

## 问题统计

| 级别 | 数量 |
|------|------|
| 🔴 致命问题 | {len(self.critical_issues)} |
| 🟠 严重问题 | {len(self.major_issues)} |
| 🟡 一般问题 | {len([i for i in self.issues if i.level == IssueLevel.MINOR])} |
| 🟢 优化建议 | {len([i for i in self.issues if i.level == IssueLevel.SUGGESTION])} |

## 问题详情

"""
        for issue in self.issues:
            emoji = {
                IssueLevel.CRITICAL: "🔴",
                IssueLevel.MAJOR: "🟠",
                IssueLevel.MINOR: "🟡",
                IssueLevel.SUGGESTION: "🟢"
            }.get(issue.level, "⚪")
            
            report += f"""
### {emoji} [{issue.id}] {issue.description}

- **位置**: {issue.location}
- **级别**: {issue.level.value}
- **整改建议**: {issue.suggestion}
- **参考依据**: {issue.reference or '无'}
- **状态**: {issue.status}

"""
        
        return report


class QualityChecker:
    """质量检查器"""
    
    def __init__(self, level: str = "strict"):
        """
        初始化质量检查器
        
        Args:
            level: 审核级别 (strict, normal, basic)
        """
        self.level = level
        self.validators = []
    
    def check(self, document, stage: str = "full") -> QualityResult:
        """
        执行质量检查
        
        Args:
            document: 报告文档对象
            stage: 检查阶段 (self, peer, audit, full)
            
        Returns:
            QualityResult 对象
        """
        issues = []
        
        # 完整性检查
        issues.extend(self._check_completeness(document))
        
        # 数据一致性检查
        issues.extend(self._check_data_consistency(document))
        
        # 标准符合性检查
        issues.extend(self._check_standard_compliance(document))
        
        # 计算准确性检查
        issues.extend(self._check_calculation_accuracy(document))
        
        # 计算得分和等级
        score = self._calculate_score(issues)
        grade = self._calculate_grade(score)
        passed = len([i for i in issues if i.level == IssueLevel.CRITICAL]) == 0
        
        if self.level == "strict":
            passed = passed and len([i for i in issues if i.level == IssueLevel.MAJOR]) <= 2
        
        return QualityResult(
            passed=passed,
            grade=grade,
            score=score,
            issues=issues,
            summary=f"发现 {len(issues)} 个问题"
        )
    
    def _check_completeness(self, document) -> List[QualityIssue]:
        """完整性检查"""
        issues = []
        # 实现具体的完整性检查逻辑
        return issues
    
    def _check_data_consistency(self, document) -> List[QualityIssue]:
        """数据一致性检查"""
        issues = []
        # 实现具体的数据一致性检查逻辑
        return issues
    
    def _check_standard_compliance(self, document) -> List[QualityIssue]:
        """标准符合性检查"""
        issues = []
        # 实现具体的标准符合性检查逻辑
        return issues
    
    def _check_calculation_accuracy(self, document) -> List[QualityIssue]:
        """计算准确性检查"""
        issues = []
        # 实现具体的计算准确性检查逻辑
        return issues
    
    def _calculate_score(self, issues: List[QualityIssue]) -> float:
        """计算质量得分"""
        base_score = 100.0
        deductions = {
            IssueLevel.CRITICAL: 30,
            IssueLevel.MAJOR: 10,
            IssueLevel.MINOR: 3,
            IssueLevel.SUGGESTION: 0
        }
        
        for issue in issues:
            base_score -= deductions.get(issue.level, 0)
        
        return max(0, base_score)
    
    def _calculate_grade(self, score: float) -> str:
        """计算质量等级"""
        if score >= 90:
            return "A"
        elif score >= 80:
            return "B"
        elif score >= 60:
            return "C"
        else:
            return "D"
