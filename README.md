# 🚀 My_Agent_Study: 基于 MCP 协议的 AI Agent 工具箱

本项目是关于 **Model Context Protocol (MCP)** 的深度实践记录，构建了一个具有“手、记忆、眼睛、协作能力”的模块化 AI Agent 工具体系。

## 🌟 项目亮点
- **协议驱动**: 完全遵循 Anthropic 推出的 MCP 标准，实现一次编写，多处接入（Claude Desktop, IDEs等）。
- **模块化架构**: 采用解耦设计，支持工具的高效扩展与独立测试。
- **2026 最新栈**: 使用 `FastMCP` 异步框架，集成最新版 `ddgs` 联网搜索引擎。

## 🛠️ 工具箱功能模块
1. **阶段一：系统交互 (The Hands)** - 文件读写、Windows CMD 命令执行。
2. **阶段二：结构化记忆 (The Memory)** - SQLite 数据库接入，实现 Text-to-SQL 闭环。
3. **阶段三：外部感知 (The Eyes)** - 互联网实时搜索与网页内容清洗提取。
4. **阶段四：开发协作 (The Colleague)** - GitHub Issue 读取与 Pull Request 自动创建。

## ⚙️ 快速开始
1. 克隆仓库: `git clone https://github.com/tkdwbiao/My_Agent_Study.git`
2. 安装依赖: `pip install -r mcp-toolbox/requirements.txt`
3. 配置环境: `set GITHUB_TOKEN=your_token_here`
4. 运行服务: `python mcp-toolbox/main.py`