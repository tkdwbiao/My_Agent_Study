import asyncio
from ddgs import DDGS  # ✅ 改为导入最新包 ddgs
from trafilatura import extract, fetch_url

def register_web_tools(mcp):
    """注册互联网搜索与抓取工具"""

    @mcp.tool()
    async def search_web(query: str, max_results: int = 5) -> str:
        """
        使用 DuckDuckGo 搜索互联网最新信息。
        """
        chrome_headers = {
            "User-Agent": ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                        "AppleWebKit/537.36 (KHTML, like Gecko) "
                        "Chrome/101.0.4951.64 Safari/537.36"),
            "Accept-Language": "en-US,en;q=0.9",
            "Referer": "https://duckduckgo.com/"
        }
        proxy = "https://127.0.0.1:1810"
        try:
            with DDGS(timeout=20) as ddgs:
                # 方案 A：不指定 backend，让库自动选择最快的
                results = list(ddgs.text(query, max_results=max_results,region='zh-cn'))
            
            if not results:
                return f"⚠️ 搜索完成，但未找到关于 '{query}' 的结果。建议检查网络连接或更换关键词。"
            
            formatted_results = []
            for i, res in enumerate(results, 1):
                title = res.get('title') or res.get('text') or "无标题"
                link = res.get('href') or res.get('url') or "无链接"
                snippet = res.get('body') or res.get('description') or ""
                
                formatted_results.append(f"{i}. {title}\n   URL: {link}\n   Snippet: {snippet}\n")
            
            return "\n".join(formatted_results)
        except Exception as e:
            return f"❌ 搜索模块发生异常: {str(e)}\n提示：请检查本地是否能正常访问 duckduckgo.com"

    @mcp.tool()
    async def fetch_web_content(url: str) -> str:
        """抓取特定 URL 的网页正文内容。"""
        try:
            downloaded = fetch_url(url)
            if not downloaded:
                return f"错误：无法下载网页，可能遇到反爬或死链 URL ({url})。"
            
            result = extract(downloaded, include_comments=False, include_tables=True)
            
            if not result:
                return "错误：无法从网页中提取有效文本内容。"
            
            return result[:4000] + ("..." if len(result) > 4000 else "")
        except Exception as e:
            return f"抓取网页失败: {str(e)}"