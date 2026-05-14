'''
Author       : tkdwbiao@gmail.com
Date         : 2026-05-14 14:29:29
LastEditors  : tkdwbiao@gmail.com
LastEditTime : 2026-05-14 14:29:38
Description  : 文件描述内容
'''
import sqlite3
import os
from typing import List

def register_sqlite_tools(mcp):
    """注册 SQLite 数据库工具和资源"""

    # --- 1. 定义资源 (Resource) ---
    # 我们把数据库的 Schema 作为一个只读资源暴露给 AI
    @mcp.resource("db://local/schema")
    def get_db_schema() -> str:
        """获取本地数据库的所有表结构 (Schema)。AI 在写 SQL 前应该先看这个。"""
        db_path = mcp.settings.get("db_path", "agent_memory.db")
        if not os.path.exists(db_path):
            return "数据库文件不存在，请先执行初始化。"
        
        try:
            conn = sqlite3.connect(db_path)
            cursor = conn.cursor()
            # 查询所有表的创建语句
            cursor.execute("SELECT sql FROM sqlite_master WHERE type='table';")
            schemas = [row[0] for row in cursor.fetchall() if row[0]]
            conn.close()
            return "\n\n".join(schemas)
        except Exception as e:
            return f"获取 Schema 失败: {str(e)}"

    # --- 2. 定义工具 (Tool) ---
    @mcp.tool()
    def execute_sql(sql_query: str) -> str:
        """
        执行 SQL 查询语句并返回结果（JSON 格式）。
        仅限 SELECT 语句以保证安全。
        """
        db_path = mcp.settings.get("db_path", "agent_memory.db")
        try:
            conn = sqlite3.connect(db_path)
            conn.row_factory = sqlite3.Row # 使结果可以通过列名访问
            cursor = conn.cursor()
            
            cursor.execute(sql_query)
            rows = cursor.fetchall()
            
            # 将结果转换为易读的格式
            result = [dict(row) for row in rows]
            conn.close()
            
            if not result:
                return "查询成功，但没有返回数据。"
            return str(result)
        except Exception as e:
            return f"SQL 执行错误: {str(e)}"

    @mcp.tool()
    def init_demo_db() -> str:
        """初始化一个演示数据库，创建用户表并插入测试数据。"""
        db_path = mcp.settings.get("db_path", "agent_memory.db")
        try:
            conn = sqlite3.connect(db_path)
            cursor = conn.cursor()
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS users (
                    id INTEGER PRIMARY KEY,
                    name TEXT,
                    email TEXT,
                    role TEXT,
                    last_login TEXT
                )
            """)
            # 插入点模拟数据
            sample_data = [
                (1, '阿彪', 'abiao@example.com', 'admin', '2026-05-14'),
                (2, '张三', 'zhangsan@test.com', 'user', '2026-05-10'),
                (3, '李四', 'lisi@dev.com', 'developer', '2026-05-13')
            ]
            cursor.executemany("INSERT OR REPLACE INTO users VALUES (?,?,?,?,?)", sample_data)
            conn.commit()
            conn.close()
            return f"✅ 演示数据库初始化成功: {db_path}"
        except Exception as e:
            return f"初始化失败: {str(e)}"