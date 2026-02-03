"""文件模块使用示例"""

from my_utils import file
import os

print("====== 文件模块使用示例 ======\n")

# 测试文件路径
test_file = "test_file_example.txt"

# 文件操作
print("1.文件操作:\n")

# 创建测试文件
print(f"   1.0 创建测试文件: {test_file}")
open(test_file, "w").close()

# 写入文件内容
print(f"   1.1 写入文件内容: 这是一个测试文件")
file.write_file(test_file, "这是一个测试文件")

# 读取文件内容
print(f"   1.2 读取文件内容: {file.read_file(test_file)}")

# 删除测试文件
if os.path.exists(test_file):
    os.remove(test_file)
    print(f"   1.3 删除测试文件: {test_file} 删除成功")
else:
    print(f"   1.3 删除测试文件: {test_file} 删除失败,文件不存在")
