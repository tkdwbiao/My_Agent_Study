'''
Author       : tkdwbiao@gmail.com
Date         : 2026-05-14 15:18:23
LastEditors  : tkdwbiao@gmail.com
LastEditTime : 2026-05-14 15:25:26
Description  : 文件描述内容
'''
import sys
import os
import asyncio
from pprint import pprint

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from main import mcp 

async def run_final_test():
    print("🏆 开始阶段四：高级开发辅助测试...\n")

    # 1. 测试 Prompt 模板
    print("[1] 测试 Code Review Prompt 模板...")
    # 获取 Prompt 内容
    prompt_content = await mcp.get_prompt("code_review_template", {"code": "def add(a,b): return a+b"})
    pprint(f"完整的 Prompt 模板内容:\n{prompt_content}\n")

    # 2. 测试 GitHub Issue 读取 (以一个公开仓库为例)
    print("\n[2] 测试读取 GitHub Issue (以 PyGithub 仓库为例)...")
    res_issue = await mcp.call_tool("get_issue_details", {
        "repo_name": "PyGithub/PyGithub",
        "issue_number": 1
    })
    print(res_issue[0][0].text)

if __name__ == "__main__":
    asyncio.run(run_final_test())