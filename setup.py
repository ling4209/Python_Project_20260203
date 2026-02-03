""" 安装脚本 """
from setuptools import setup, find_packages

# 读取 README.md 文件内容作为 long_description
with open("my_utils/core/README.md","r",encoding="utf-8") as f:
    long_description = f.read()

setup(

    # 包名称，用于pip install命令
    name = "my_utils",

    # 版本号，遵循语义化版本规范
    version = "0.0.1",

    # 作者信息
    author = "mzl",

    # 详细描述，通常从README.md读取
    description = "my_utils 工具库",

    # 详细描述的格式
    long_description = long_description,

    # 详细描述的格式
    long_description_content_type = "text/markdown",

    # 许可证类型
    license = "MIT",
    
    # 包的分类信息
    classifiers = [
        "Development Status :: 3 - Alpha",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.7",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
    ],

    #包的关键字
    keywords = "utils,tools,calculator",

    # 包的依赖关系
    install_requires = [
        "typing",
    ],

    # 自动发现包
    packages = find_packages(),

    # python 版本要求
    python_requires = ">=3.7",

    # 开发依赖
    extras_require = {
        "dev":[
            "pytest>=6.0",
            "black>=21.0",
            "flake8>=3.9",
        ],
    },
)