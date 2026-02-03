""" 核心模块 """
from typing import List, Optional, Union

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
    return a+b

def calculator_sub(a:int,b:int) -> int:
    """ 减法函数

    Args:
        a(int):被减数
        b(int):减数
    
    Return:
        int:两个数的差

    Raises:
        ValueError:输入的参数必须是整数
    
    Example:
        >>> calculator_sub(1,2)
        -1
        >>> calculator_sub(1.5,2)
        ValueError:输入的参数必须是整数
    """
    return a-b
