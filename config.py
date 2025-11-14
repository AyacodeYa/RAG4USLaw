import os
from dotenv import load_dotenv

# 加载环境变量
load_dotenv()

# OpenAI 配置
OPENAI_API_KEY = os.getenv('OPENAI_API_KEY')
OPENAI_API_BASE = os.getenv('OPENAI_API_BASE', 'https://api.openai.com/v1')

# 模型配置
EMBEDDING_MODEL = os.getenv('EMBEDDING_MODEL', 'sentence-transformers/all-MiniLM-L6-v2')
LLM_MODEL = os.getenv('LLM_MODEL', 'gpt-3.5-turbo')

# Milvus 集合配置
COLLECTION_NAME = 'constitution_qa'
DIMENSION = 384  # all-MiniLM-L6-v2 的向量维度

# 文本分块配置
CHUNK_SIZE = 500
CHUNK_OVERLAP = 50

# RAG 配置
TOP_K = 3  # 检索最相似的文档数量
