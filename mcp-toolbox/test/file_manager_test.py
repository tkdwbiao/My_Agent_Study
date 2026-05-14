import sys
from pathlib import Path
import asyncio

# 动态获取项目根目录并加入 sys.path
root_dir = Path(__file__).parent.parent
sys.path.append(str(root_dir))

from main import mcp 

async def run_windows_test():
    print("🖥️  开始 Windows 环境集成测试...\n")

    # 1. 测试文件列出 (Windows 风格路径)
    print("[测试 1] 列出当前目录:")
    res_list = await mcp.call_tool("list_directory", {"path": "."})
    print(res_list[0][0].text)

    # 2. 测试 Windows Shell 命令
    print("\n[测试 2] 执行 Windows 'dir' 命令:")
    # 注意：在 Windows CMD 里是 dir 而不是 ls
    res_shell = await mcp.call_tool("execute_command", {"command": "dir"})
    print(res_shell[0][0].text)

    # 3. 测试写文件
    print("\n[测试 3] 写入测试文件:")
    res_write = await mcp.call_tool("write_file", {"path": "test_win.txt", "content": "Hello Windows!"})
    print(res_write[0][0].text)

if __name__ == "__main__":
    asyncio.run(run_windows_test())