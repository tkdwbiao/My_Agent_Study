import os
from mcp.server.fastmcp import FastMCP
from tools.file_manager import register_file_tools
from tools.shell_executor import register_shell_tools
from memory.sqlite_connector import register_sqlite_tools
from eyes.web_searcher import register_web_tools
from colleague.github_assistant import register_github_tools

# 实例化
mcp = FastMCP("阿彪的 2026 终极 Agent 工具箱")

# 设置
mcp.settings = {"db_path": "agent_memory.db"}

# 一键注册所有阶段功能
register_file_tools(mcp)
register_shell_tools(mcp)
register_sqlite_tools(mcp)
register_web_tools(mcp)
register_github_tools(mcp) 

if __name__ == "__main__":
    mcp.run()