'''
Author       : tkdwbiao@gmail.com
Date         : 2026-05-14 15:16:29
LastEditors  : tkdwbiao@gmail.com
LastEditTime : 2026-05-14 15:16:42
Description  : 文件描述内容
'''
from github import Github
from mcp.server.fastmcp import FastMCP
import os

def register_github_tools(mcp: FastMCP):
    """注册 GitHub 协作工具与 Prompt 模板"""

    # --- 1. 初始化 GitHub 客户端 ---
    # 建议通过环境变量获取 Token，避免安全风险
    GITHUB_TOKEN = os.getenv("GITHUB_TOKEN")
    gh = Github(GITHUB_TOKEN) if GITHUB_TOKEN else None

    # --- 2. 核心工具 ---

    @mcp.tool()
    def get_issue_details(repo_name: str, issue_number: int) -> str:
        """
        获取指定仓库中某个 Issue 的标题和描述。
        repo_name 格式: 'owner/repo'
        """
        if not gh: return "❌ 错误：未配置 GITHUB_TOKEN 环境变量。"
        try:
            repo = gh.get_repo(repo_name)
            issue = repo.get_issue(number=issue_number)
            return f"标题: {issue.title}\n\n描述: {issue.body}"
        except Exception as e:
            return f"❌ 获取 Issue 失败: {str(e)}"

    @mcp.tool()
    def create_pull_request(repo_name: str, title: str, body: str, head: str, base: str = "main") -> str:
        """
        创建一个 Pull Request。
        head: 你的开发分支名
        base: 目标合并分支 (默认 main)
        """
        if not gh: return "❌ 错误：未配置 GITHUB_TOKEN 环境变量。"
        try:
            repo = gh.get_repo(repo_name)
            pr = repo.create_pull(title=title, body=body, head=head, base=base)
            return f"✅ PR 创建成功！链接: {pr.html_url}"
        except Exception as e:
            return f"❌ 创建 PR 失败: {str(e)}"

    # --- 3. 定义 Prompts (提示词模板) ---
    # 这是 MCP 的另一大支柱：预设最佳实践 Prompt
    @mcp.prompt()
    def code_review_template(code: str) -> str:
        """
        创建一个代码审查的专业提示词模板。
        """
        return f"""
        你是一位资深的 Tech Lead。请对以下代码进行深度 Code Review。
        
        请关注以下维度：
        1. 逻辑正确性与边界处理。
        2. 代码性能与内存泄漏风险。
        3. 是否符合 Pythonic 风格。
        
        代码内容如下：
        ---
        {code}
        ---
        请给出具体的修改建议。
        """