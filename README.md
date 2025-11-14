# 🇺🇸 美国宪法问答助手 (US Constitution QA Assistant)

基于 RAG (检索增强生成) 技术的智能美国宪法问答系统，支持本地部署，使用 Ollama 大语言模型和向量检索技术。

## ✨ 特性

- 📄 **智能PDF解析** - 自动提取和分块处理美国宪法文档
- 🔍 **向量检索** - 基于语义相似度的精准文档检索
- 🤖 **本地AI模型** - 支持 Ollama 多种开源模型，完全本地化部署
- 💬 **交互式问答** - 实时问答界面，支持中英文
- 🔄 **自动模型选择** - 智能检测并选择最佳可用模型
- 💾 **持久化存储** - 向量数据本地存储，支持增量更新

## 🚀 快速开始

### 环境要求

- Python 3.8+
- [Ollama](https://ollama.ai/) (用于本地LLM推理)
- Windows/macOS/Linux

### 安装步骤

1. **克隆项目**
```bash
git clone https://github.com/your-username/Raginlawer.git
cd Raginlawer
```

2. **安装依赖**
```bash
pip install -r requirements.txt
```

3. **安装 Ollama 并下载模型**
```bash
# 安装 Ollama (访问 https://ollama.ai/ 下载)

# 下载推荐模型 (选择其一)
ollama pull qwen2.5:14b    # 最智能 (约9GB)
ollama pull qwen2.5:7b     # 平衡性能 (约4GB)
ollama pull llama3.1:8b    # Meta开源 (约5GB)
```

4. **启动 Ollama 服务**
```bash
ollama serve
```

5. **运行程序**
```bash
python main.py
```

## 📖 使用说明

### 首次运行

选择模式 1 - 构建知识库：
```
请选择操作模式:
1. 首次运行 - 构建知识库 (处理 PDF 并存入向量数据库)
2. 直接使用 - 使用已有知识库

请输入选项 (1 或 2): 1
```

程序会自动：
- 提取 PDF 文档内容
- 分割成语义块
- 生成向量表示
- 存储到本地数据库

### 问答交互

```
请输入你的问题: 美国宪法规定了哪些基本权利？

问题: 美国宪法规定了哪些基本权利？
================================================================================
正在检索相关文档...
正在生成答案...

答案:
根据美国宪法文档，《权利法案》(前十条修正案)保护了言论自由、宗教信仰自由...
```

### 示例问题

- "美国宪法第一修正案保护哪些权利？"
- "国会的权力有哪些限制？" 
- "总统的任期是多长？"
- "宪法修正案的通过程序是什么？"
- "三权分立的原则是如何体现的？"

## 🏗️ 项目结构

```
Raginlawer/
├── main.py                 # 主程序入口
├── config.py              # 配置文件
├── pdf_processor.py       # PDF文档处理
├── vector_store.py        # 向量存储管理
├── rag_qa.py             # RAG问答核心逻辑
├── requirements.txt       # Python依赖
├── .env                  # 环境变量配置
├── .gitignore           # Git忽略文件
├── CHN-Constitution.pdf  # 美国宪法文档
├── constitution_qa.pkl   # 向量数据库文件
└── README.md            # 项目说明
```

## ⚙️ 配置选项

### 模型配置

在 `rag_qa.py` 中可配置可用模型优先级：
```python
self.available_models = [
    "qwen2.5:14b",      # 最智能，14B参数
    "qwen2.5:7b",       # 中等智能，7B参数  
    "llama3.1:8b",      # Meta开源模型
    "qwen3:1.7b"        # 最轻量，1.7B参数
]
```

### 文本分块参数

在 `config.py` 中调整：
```python
CHUNK_SIZE = 500        # 每个文本块字符数
CHUNK_OVERLAP = 50      # 文本块重叠字符数
TOP_K = 3              # 检索文档数量
```

## 🔧 高级功能

### 替换文档

1. 将新的PDF文档放入项目根目录
2. 修改 `main.py` 中的文件路径：
```python
pdf_path = "US-Constitution.pdf"  # 或其他美国法律文档
```
3. 选择模式 1 重新构建知识库

### 多文档支持

可修改代码支持多个PDF文档：
```python
pdf_files = ["doc1.pdf", "doc2.pdf", "doc3.pdf"]
```

### API 接口

可基于现有代码封装为 Web API：
```python
# 使用 FastAPI 或 Flask 封装
from fastapi import FastAPI
app = FastAPI()

@app.post("/ask")
def ask_question(question: str):
    return qa_system.answer(question)
```

## 🤝 贡献指南

1. Fork 项目
2. 创建特性分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 创建 Pull Request

## 📋 待办事项

- [ ] 支持多种文档格式 (Word, TXT, Markdown)
- [ ] Web 界面开发 (Streamlit/Gradio)
- [ ] 多轮对话支持
- [ ] 文档更新增量索引
- [ ] 多语言支持
- [ ] Docker 容器化部署
- [ ] 云端部署指南

## ⚠️ 注意事项

1. **模型大小**: 大模型需要更多内存和计算资源
2. **首次运行**: PDF处理和向量生成需要一些时间
3. **网络连接**: 首次下载模型需要良好的网络环境
4. **存储空间**: 向量数据和模型文件需要足够的磁盘空间

## 🐛 常见问题

### Q: 无法连接到 Ollama 服务
A: 确保 Ollama 正在运行：`ollama serve`

### Q: 模型下载失败
A: 检查网络连接，或尝试更小的模型：`ollama pull qwen2.5:7b`

### Q: 内存不足
A: 使用更小的模型或调整 `CHUNK_SIZE` 参数

### Q: 回答质量不佳
A: 尝试更大的模型或调整 `TOP_K` 检索参数

## 📜 许可证

```
MIT License

Copyright (c) 2025 US Constitution QA Assistant

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

## 🙏 致谢

- [Ollama](https://ollama.ai/) - 本地LLM推理引擎
- [Sentence Transformers](https://www.sbert.net/) - 文本向量化
- [PyPDF2](https://github.com/py-pdf/PyPDF2) - PDF文档处理
- 开源社区的贡献者们

---

## 📞 联系方式

- 项目主页: [GitHub Repository](https://github.com/your-username/Raginlawer)
- 问题反馈: [Issues](https://github.com/your-username/Raginlawer/issues)
- 邮箱: your-email@example.com

---

<p align="center">
  <strong>⭐ 如果这个项目对您有帮助，请给个星标支持！</strong>
</p>
