# LangChain 数据分析助手

一个基于 LangChain 和 LangGraph 构建的智能数据分析助手，支持天气查询和实时信息搜索功能。项目集成了现代化的 Web UI，提供友好的交互体验。

## ✨ 功能特性

- 🤖 **智能对话**：基于 DeepSeek 模型的智能对话能力
- 🌤️ **天气查询**：支持查询中国城市的天气预报信息（未来4天）
- 🔍 **实时搜索**：使用 Tavily Search 进行实时信息检索
- 💬 **Web UI**：基于 Next.js 的现代化聊天界面
- 🔧 **工具调用**：Agent 可根据用户问题自动选择合适的工具

## 🛠️ 技术栈

### 后端
- **LangChain**：LLM 应用开发框架
- **LangGraph**：构建状态化、多 Actor 应用
- **DeepSeek Chat**：大语言模型
- **Tavily Search**：实时信息搜索工具
- **高德地图 API**：天气数据源

### 前端
- **Next.js 15**：React 框架
- **TypeScript**：类型安全
- **Tailwind CSS**：样式框架
- **Radix UI**：UI 组件库

## 📋 前置要求

- Python 3.8+
- Node.js 18+
- pnpm（推荐）或 npm

## 🚀 快速开始

### 1. 克隆项目

```bash
git clone <your-repo-url>
cd langchain-data-assistant  # 或你的仓库名称
```

### 2. 安装 Python 依赖

```bash
pip install langchain langchain-deepseek langgraph langchain-tavily python-dotenv requests pydantic
```

或者创建 `requirements.txt` 文件：

```txt
langchain
langchain-deepseek
langgraph
langchain-tavily
python-dotenv
requests
pydantic
```

然后安装：

```bash
pip install -r requirements.txt
```

### 3. 安装前端依赖

```bash
cd agent-chat-ui
pnpm install
# 或使用 npm
npm install
```

### 4. 配置环境变量

在项目根目录创建 `.env` 文件，添加以下配置：

```env
# DeepSeek API Key
DEEPSEEK_API_KEY=your_deepseek_api_key_here

# Tavily API Key（可选，如果使用 Tavily Search）
TAVILY_API_KEY=your_tavily_api_key_here
```

**注意**：项目中的天气查询功能使用了高德地图 API，API Key 已内置在代码中。如需使用自己的 API Key，请修改 `agent.py` 文件中的 `get_weather` 函数。

### 5. 启动项目

在项目根目录运行：

```bash
langgraph dev
```

启动后，访问 Agent Chat UI 界面与 Agent 进行交互。

## 📖 使用说明

### 启动服务

```bash
# 在项目根目录执行
langgraph dev
```

服务启动后，你可以：

1. 通过 Web UI 与 Agent 进行对话
2. 询问天气信息，例如："北京今天天气怎么样？"
3. 查询实时信息，例如："最近有什么科技新闻？"
4. 同时询问多个问题，Agent 会智能选择合适的工具

### 示例对话

- **天气查询**："上海未来几天的天气如何？"
- **信息搜索**："最近的人工智能发展动态"
- **组合查询**："北京今天天气怎么样？另外，有什么关于 AI 的新闻？"

## 📁 项目结构

```
LangChain数据分析助手/
├── agent.py              # Agent 主程序，定义工具和图
├── langgraph.json        # LangGraph 配置文件
├── .env                  # 环境变量配置（需自行创建）
├── README.md            # 项目说明文档
└── agent-chat-ui/       # 前端 UI 应用
    ├── src/
    │   ├── app/         # Next.js 应用页面
    │   ├── components/  # React 组件
    │   ├── hooks/       # React Hooks
    │   └── lib/         # 工具函数
    ├── package.json     # 前端依赖配置
    └── ...
```

## 🔧 配置说明

### LangGraph 配置

`langgraph.json` 文件配置了图的位置和环境变量：

```json
{
  "dependencies": ["./"],
  "graphs": {
    "data_agent": "./agent.py:agent"
  },
  "env": ".env"
}
```

### Agent 配置

在 `agent.py` 中可以：

- 修改模型：更改 `ChatDeepSeek` 的模型参数
- 添加工具：在 `tools` 列表中添加新工具
- 自定义提示词：修改 `prompt` 变量

## ⚠️ 注意事项

1. **API Key 安全**：请妥善保管你的 API Key，不要将包含真实 API Key 的 `.env` 文件提交到 Git 仓库
2. **天气 API**：当前使用的高德地图 API Key 为示例，建议替换为自己的 API Key
3. **依赖版本**：建议使用 Python 3.8+ 和 Node.js 18+ 以确保兼容性
4. **网络要求**：需要能够访问 DeepSeek API 和 Tavily API（如果使用）

## 🤝 贡献

欢迎提交 Issue 和 Pull Request！

## 📄 许可证

本项目采用 MIT 许可证。

## 🙏 致谢

- [LangChain](https://www.langchain.com/)
- [LangGraph](https://langchain-ai.github.io/langgraph/)
- [DeepSeek](https://www.deepseek.com/)
- [Agent Chat UI](https://github.com/langchain-ai/agent-chat-ui)

---

如有问题或建议，欢迎提交 Issue！

