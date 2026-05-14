'''
Author       : tkdwbiao@gmail.com
Date         : 2026-05-14 12:28:30
LastEditors  : tkdwbiao@gmail.com
LastEditTime : 2026-05-14 14:26:22
Description  : 文件描述内容
'''
import os

def register_file_tools(mcp):
    @mcp.tool()
    def list_directory(path: str) -> str:
        """列出目录内容。支持 Windows 路径如 C:\\Users"""
        try:
            norm_path = os.path.normpath(os.path.expanduser(path))
            items = os.listdir(norm_path)
            return "\n".join(items) if items else "目录为空"
        except Exception as e:
            return f"Error: {str(e)}"

    @mcp.tool()
    def read_file(path: str) -> str:
        """读取文件，增加 utf-8 兼容性"""
        try:
            norm_path = os.path.normpath(os.path.expanduser(path))
            with open(norm_path, 'r', encoding='utf-8', errors='ignore') as f:
                return f.read()
        except Exception as e:
            return f"Error: {str(e)}"

    @mcp.tool()
    def write_file(path: str, content: str) -> str:
        """写入文件内容。"""
        try:
            full_path = os.path.normpath(os.path.expanduser(path))
            target_dir = os.path.dirname(full_path)
            if target_dir:
                os.makedirs(target_dir, exist_ok=True)
            with open(full_path, 'w', encoding='utf-8') as f:
                f.write(content)
            return f"✅ 成功写入: {full_path}"
        except Exception as e:
            # 这里的报错会返回给大模型
            return f"Error: {str(e)}"