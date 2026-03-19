from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

with open("requirements.txt", "r", encoding="utf-8") as fh:
    requirements = [line.strip() for line in fh if line.strip() and not line.startswith("#")]

setup(
    name="report-master",
    version="1.0.0",
    author="长城数字 (GreatWall Digital)",
    author_email="support@greatwall-digital.com",
    description="专业评估报告生成大师 - 从数据到交付的全流程报告工程化解决方案",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/ten2net/report-master",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "Intended Audience :: Science/Research",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Topic :: Documentation",
        "Topic :: Scientific/Engineering",
        "Topic :: Software Development :: Libraries :: Python Modules",
    ],
    python_requires=">=3.9",
    install_requires=requirements,
    entry_points={
        "console_scripts": [
            "report-master=report_master.cli:main",
        ],
    },
    include_package_data=True,
    package_data={
        "report_master": [
            "templates/**/*",
            "assets/**/*",
            "quality/checklists/**/*",
        ],
    },
    project_urls={
        "Bug Reports": "https://github.com/ten2net/report-master/issues",
        "Source": "https://github.com/ten2net/report-master",
        "Documentation": "https://github.com/ten2net/report-master/tree/main/docs",
    },
)
