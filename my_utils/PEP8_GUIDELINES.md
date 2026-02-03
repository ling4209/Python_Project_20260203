# PEP 8编码规范要点说明

PEP 8是Python官方推荐的代码风格指南，遵循这些规范可以使代码更加清晰、一致和易于维护。以下是在编写`my_utils`库时需要特别注意的PEP 8规范要点：

## 1. 代码布局

### 缩进
- 使用4个空格进行缩进，不要使用制表符
- 续行应该与包裹元素对齐，或者使用4个空格的悬挂缩进

### 行长度
- 每行代码不应超过79个字符
- 文档字符串和注释不应超过72个字符

### 空行
- 顶层函数和类定义之间使用两个空行
- 类内部的方法定义之间使用一个空行
- 函数内部的逻辑段落之间使用一个空行

## 2. 命名规范

### 包和模块名
- 使用小写字母，单词之间用下划线连接
- 例如：`my_utils`、`core.py`

### 类名
- 使用驼峰命名法（CamelCase）
- 例如：`MyClass`、`HttpRequest`

### 函数和变量名
- 使用小写字母，单词之间用下划线连接
- 例如：`calculate_factorial`、`min_length`

### 常量
- 使用全大写字母，单词之间用下划线连接
- 例如：`MAX_VALUE`、`DEFAULT_TIMEOUT`

## 3. 导入语句

- 导入语句应放在文件顶部，在模块注释和文档字符串之后
- 导入应按以下顺序分组：
  1. 标准库导入
  2. 相关第三方库导入
  3. 本地应用/库特定导入
- 每组导入之间用空行分隔
- 使用绝对导入，避免相对导入
- 导入多个模块时，使用多行导入而不是单行导入

**示例：**
```python
# 标准库导入
import os
import sys

# 第三方库导入
import numpy as np
import pandas as pd

# 本地导入
from my_utils.core import calculate_add, calculate_sub
```

## 4. 文档字符串（Docstring）

- 所有公共模块、函数、类和方法都应该有文档字符串
- 文档字符串应该使用三引号包围
- 文档字符串的格式应遵循PEP 257规范
- 函数文档字符串应包括：
  - 函数功能描述
  - 参数说明（Args）
  - 返回值说明（Returns）
  - 异常说明（Raises）
  - 示例（Examples）

**示例：**
```python
def calculator_add(a:int,b:int) -> int:
    """ 加法函数

    Args:
        a(int):第一个加数
        b(int):第二个加数
    
    Return:
        int:两个数的和

    Raises:
        ValueError:输入的参数必须是整数
    
    Example:
        >>> calculator_add(1,2)
        3
        >>> calculator_add(1.5,2)
        ValueError:输入的参数必须是整数
    """
    # 函数实现...
```

## 5. 类型注解

- 使用类型注解提高代码可读性和IDE支持
- 类型注解应遵循PEP 484规范
- 从`typing`模块导入需要的类型

**示例：**
```python
from typing import List, Optional

def calculator_add(a:int,b:int) -> int:
    # 函数实现...

def calculator_sub(a:int,b:int) -> int:
    # 函数实现...
```

## 6. 注释

- 注释应该是完整的句子
- 注释的第一个单词应该大写，除非它是一个以小写字母开头的标识符
- 块注释的每一行都应以`#`开头，并与代码缩进对齐
- 行内注释应该与代码至少隔开两个空格

**示例：**
```python
# 计算阶乘结果
result = 1
for i in range(1, n + 1):
    result *= i  # 累乘计算
```

## 7. 操作符周围的空格

- 赋值操作符（=）、比较操作符（==, !=, <, >, <=, >=）、布尔操作符（and, or, not）周围应该有空格
- 算术操作符（+, -, *, /, //, %, **）周围应该有空格
- 括号内不应有空格
- 逗号、分号和冒号前不应有空格，后应有空格

**示例：**
```python
# 正确
x = 5 + 3
if x > 0 and y < 10:
    print(f"x: {x}, y: {y}")

# 错误
x=5+3
if x>0 and y<10:
    print(f"x:{x},y:{y}")
```

## 8. 其他重要规范

- 避免在行尾使用分号
- 避免使用不必要的括号
- 当表达式需要续行时，应在操作符后换行，而不是在操作符前
- 使用上下文管理器（with语句）处理资源
- 避免使用单字符变量名（除了计数器和临时变量）
- 函数参数应保持在合理数量，避免过多参数

## 9. 工具推荐

使用以下工具可以帮助自动检查和格式化代码，确保符合PEP 8规范：

- **flake8**：检查代码是否符合PEP 8规范
- **black**：自动格式化代码，使其符合PEP 8规范
- **isort**：自动排序导入语句
- **mypy**：静态类型检查

**使用示例：**
```bash
# 安装工具
pip install flake8 black isort mypy

# 检查代码
flake8 my_utils/

# 格式化代码
black my_utils/
isort my_utils/

# 类型检查
mypy my_utils/
```

## 总结

遵循PEP 8编码规范不仅可以使代码更加美观和一致，还可以提高代码的可读性和可维护性。在开发`my_utils`库时，应特别注意上述规范要点，确保代码质量。
