"""
命令行接口
"""

import argparse
import sys
from pathlib import Path


def main():
    """CLI 入口"""
    parser = argparse.ArgumentParser(
        description="Report Master - 专业评估报告生成大师",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
示例:
    report-master init --name "我的报告" --type emc-assessment
    report-master generate --config config.yaml
    report-master quality-check --level strict
        """
    )
    
    subparsers = parser.add_subparsers(dest="command", help="可用命令")
    
    # init 命令
    init_parser = subparsers.add_parser("init", help="初始化报告项目")
    init_parser.add_argument("--name", required=True, help="项目名称")
    init_parser.add_argument("--type", default="generic", help="报告类型")
    init_parser.add_argument("--output-dir", default=".", help="输出目录")
    
    # generate 命令
    gen_parser = subparsers.add_parser("generate", help="生成报告")
    gen_parser.add_argument("--config", default="config.yaml", help="配置文件")
    gen_parser.add_argument("--output", "-o", help="输出文件")
    gen_parser.add_argument("--quality-check", choices=["none", "basic", "normal", "strict"],
                          default="normal", help="质量检查级别")
    
    # quality-check 命令
    qa_parser = subparsers.add_parser("quality-check", help="执行质量审核")
    qa_parser.add_argument("--config", default="config.yaml", help="配置文件")
    qa_parser.add_argument("--level", choices=["basic", "normal", "strict"],
                         default="strict", help="审核级别")
    qa_parser.add_argument("--output", "-o", help="输出路径")
    
    # export 命令
    export_parser = subparsers.add_parser("export", help="导出报告")
    export_parser.add_argument("--format", required=True, help="输出格式")
    export_parser.add_argument("--input", "-i", help="输入文件")
    export_parser.add_argument("--output", "-o", help="输出路径")
    
    args = parser.parse_args()
    
    if not args.command:
        parser.print_help()
        return
    
    # 命令分发
    if args.command == "init":
        cmd_init(args)
    elif args.command == "generate":
        cmd_generate(args)
    elif args.command == "quality-check":
        cmd_quality_check(args)
    elif args.command == "export":
        cmd_export(args)


def cmd_init(args):
    """初始化项目"""
    import yaml
    
    output_dir = Path(args.output_dir) / args.name.replace(" ", "-").lower()
    output_dir.mkdir(parents=True, exist_ok=True)
    
    # 创建目录结构
    (output_dir / "data" / "raw").mkdir(parents=True, exist_ok=True)
    (output_dir / "templates").mkdir(exist_ok=True)
    (output_dir / "output").mkdir(exist_ok=True)
    (output_dir / "quality").mkdir(exist_ok=True)
    
    # 生成配置文件
    config = {
        "report": {
            "name": args.name,
            "type": args.type,
            "version": "v1.0"
        },
        "metadata": {
            "client": "",
            "project_code": ""
        },
        "quality": {
            "level": "strict",
            "auto_check": True
        }
    }
    
    config_path = output_dir / "config.yaml"
    with open(config_path, "w", encoding="utf-8") as f:
        yaml.dump(config, f, allow_unicode=True, sort_keys=False)
    
    print(f"✅ 项目初始化完成: {output_dir}")
    print(f"   配置文件: {config_path}")


def cmd_generate(args):
    """生成报告"""
    print(f"📄 生成报告...")
    print(f"   配置: {args.config}")
    print(f"   质量检查: {args.quality_check}")
    print("\n⚠️  这是框架版本，请结合 doccraft 等技能使用完整功能")


def cmd_quality_check(args):
    """质量检查"""
    print(f"🔍 执行质量审核...")
    print(f"   级别: {args.level}")


def cmd_export(args):
    """导出报告"""
    print(f"📤 导出报告...")
    print(f"   格式: {args.format}")


if __name__ == "__main__":
    main()
