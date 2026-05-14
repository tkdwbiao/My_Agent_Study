'''
Author       : tkdwbiao@gmail.com
Date         : 2026-05-14 14:37:18
LastEditors  : tkdwbiao@gmail.com
LastEditTime : 2026-05-14 14:53:11
Description  : 文件描述内容
'''
import sys
import os
import asyncio

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from main import mcp 

async def run_web_test():
    print("🌐 开始阶段三：联网能力测试...\n")

    # 1. 测试搜索
    print("[1] 正在搜索：'DeepSeek 最新进展'...")
    res_search = await mcp.call_tool("search_web", {"query": "DeepSeek 最新进展"})
    print(res_search[0][0].text)

    # 2. 测试抓取 (假设抓取搜索结果中的第一个链接)
    print("\n[2] 正在抓取：Baidu 官网首页...")
    res_fetch = await mcp.call_tool("fetch_web_content", {"url": "https://www.baidu.com/"})
    print(f"抓取内容前 200 字:\n{res_fetch[0][0].text[:200]}...")

if __name__ == "__main__":
    asyncio.run(run_web_test())