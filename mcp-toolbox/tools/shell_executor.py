'''
Author       : tkdwbiao@gmail.com
Date         : 2026-05-14 14:21:07
LastEditors  : tkdwbiao@gmail.com
LastEditTime : 2026-05-14 14:21:20
Description  : 文件描述内容
'''
import subprocess
import platform

def register_shell_tools(mcp):
    """注册 Windows 终端工具"""

    @mcp.tool()
    def execute_command(command: str) -> str:
        """
        在 Windows CMD 中执行命令。
        示例: 'dir', 'ipconfig', 'git status', 'conda info'
        """
        try:
            # Windows 下很多命令输出是 GBK 编码，这里做一个兼容处理
            system_encoding = 'gbk' if platform.system() == "Windows" else 'utf-8'
            
            # 使用 cmd.exe 执行命令
            result = subprocess.run(
                ["cmd", "/c", command],
                capture_output=True,
                text=False, # 先用字节读取，后面手动解码
                timeout=30
            )
            
            # 尝试解码输出
            try:
                stdout = result.stdout.decode(system_encoding)
                stderr = result.stderr.decode(system_encoding)
            except UnicodeDecodeError:
                stdout = result.stdout.decode('utf-8', errors='ignore')
                stderr = result.stderr.decode('utf-8', errors='ignore')

            output = stdout if result.returncode == 0 else stderr
            return f"--- 命令输出 (Code {result.returncode}) ---\n{output}"
            
        except subprocess.TimeoutExpired:
            return "❌ 错误: 命令执行超时"
        except Exception as e:
            return f"❌ 异常: {str(e)}"