"""文件操作模块"""

def read_file(file_path: str, encoding: str = "utf-8") -> str:
    """读取文件内容

    Args:
        file_path(str):文件路径
        encoding(str):文件编码,默认为utf-8

    Returns:
        str:文件内容

    Raises:
        FileNotFoundError:文件不存在
        IOError:文件读取失败

    Example:
        >>> read_file("test.txt")
        "这是一个测试文件"
    """

    with open(file_path, "r", encoding=encoding) as f:
        return f.read()


def write_file(file_path: str, content: str, encoding: str = "utf-8") -> None:
    """写入文件内容

    Args:
        file_path(str):文件路径
        content(str):要写入的内容
        encoding(str):文件编码,默认为utf-8

    Returns:
        None

    Raises:
        IOError:文件写入失败

    Example:
        >>> write_file("test.txt","这是一个测试文件")
        None
    """
    with open(file_path, "w", encoding=encoding) as f:
        f.write(content)
