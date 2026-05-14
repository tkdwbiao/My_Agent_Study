'''
Author       : tkdwbiao@gmail.com
Date         : 2026-05-14 14:32:05
LastEditors  : tkdwbiao@gmail.com
LastEditTime : 2026-05-14 14:32:11
Description  : 文件描述内容
'''
import sys
import os
import asyncio

# 加入项目根目录
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from main import mcp 

async def run_db_test():
    print("🗄️  开始阶段二：数据库功能测试...\n")

    # 1. 初始化数据库
    print("[1] 初始化演示数据库...")
    res_init = await mcp.call_tool("init_demo_db", {})
    print(res_init[0][0].text)

    # 2. 读取 Schema (测试 Resource)
    print("\n[2] 读取数据库 Schema (Resource):")
    # 注意：读取资源使用的是 read_resource 而不是 call_tool
    res_schema = await mcp.read_resource("db://local/schema")
    print(res_schema)

    # 3. 执行 SQL 查询 (测试 Tool)
    print("\n[3] 执行 SQL 查询 (查询所有管理员):")
    res_query = await mcp.call_tool("execute_sql", {
        "sql_query": "SELECT name, email FROM users WHERE role='admin'"
    })
    print(res_query[0][0].text)

if __name__ == "__main__":
    asyncio.run(run_db_test())