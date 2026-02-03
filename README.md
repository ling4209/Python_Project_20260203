# my_utils
一个简单的python工具包，包含一些常用的函数和类。

## 功能特性
- 加法
- 减法
- 文件操作

## 安装
```bash
# 安装 （推荐）（以可编辑模式安装包，这样修改代码后不需要重新安装就能生效。）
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
### 文件操作
```python
from my_utils import file
import os

# 测试文件路径
test_file = "test_file_example.txt"

# 创建测试文件
print(f"   1.0 创建测试文件: {test_file}")
open(test_file,"w").close()

# 写入文件内容
print(f"   1.1 写入文件内容: 这是一个测试文件")
file.write_file(test_file,'这是一个测试文件')

# 读取文件内容
print(f"   1.2 读取文件内容: {file.read_file(test_file)}")

# 删除测试文件
if os.path.exists(test_file):
    os.remove(test_file)
    print(f"   1.3 删除测试文件: {test_file} 删除成功")
else:
    print(f"   1.3 删除测试文件: {test_file} 删除失败,文件不存在")
```



## 开发依赖
```bash
pip install -e ".[dev]"
```
## 许可证
本项目基于MIT许可证开源，您可以在遵守许可证条款的前提下自由使用、修改和分发本项目的代码。
