# my_utils
一个简单的python工具包，包含一些常用的函数和类。

## 功能特性
- 加法
- 减法

## 安装
```bash
# 安装
pip install -e .

# 或者使用
pip install .
```
# 使用示例

### 加法
```python
from my_utils import add

result = add(1, 2)
print(result)  # 输出: 3
```
### 减法
```python
from my_utils import sub

result = sub(1, 2)
print(result)  # 输出: -1
```

## 开发依赖
```bash
pip install -e “.[dev]"
```
## 许可证
本项目基于MIT许可证开源，您可以在遵守许可证条款的前提下自由使用、修改和分发本项目的代码。
