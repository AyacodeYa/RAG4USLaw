import numpy as np
import pickle
import os
from sentence_transformers import SentenceTransformer
from typing import List, Tuple
import config


class VectorStore:
    """管理本地向量数据库的类（使用 numpy + pickle）"""
    
    def __init__(self):
        self.collection_name = config.COLLECTION_NAME
        self.model = SentenceTransformer(config.EMBEDDING_MODEL)
        self.embeddings = []
        self.documents = []
        self.data_file = f"{self.collection_name}.pkl"
        
    def connect(self):
        """连接到本地存储"""
        try:
            print("使用本地向量存储（numpy + pickle）")
        except Exception as e:
            print(f"初始化失败: {str(e)}")
            raise
    
    def create_collection(self):
        """创建本地集合"""
        # 清空现有数据
        self.embeddings = []
        self.documents = []
        print(f"成功创建本地集合: {self.collection_name}")
    
    def load_collection(self):
        """加载已存在的集合"""
        if os.path.exists(self.data_file):
            with open(self.data_file, 'rb') as f:
                data = pickle.load(f)
                self.embeddings = data['embeddings']
                self.documents = data['documents']
            print(f"成功加载集合: {self.collection_name}，共 {len(self.documents)} 个文档")
        else:
            raise Exception(f"集合文件 {self.data_file} 不存在")
    
    def cleanup(self):
        """清理资源"""
        print("本地向量存储已清理")
    
    def encode_texts(self, texts: List[str]) -> List[List[float]]:
        """将文本转换为向量"""
        print(f"正在编码 {len(texts)} 个文本块...")
        embeddings = self.model.encode(texts, show_progress_bar=True)
        return embeddings.tolist()
    
    def insert_documents(self, texts: List[str]):
        """将文档插入到向量数据库"""
        # 编码文本
        embeddings = self.encode_texts(texts)
        
        # 存储数据
        self.embeddings.extend(embeddings)
        self.documents.extend(texts)
        
        # 保存到文件
        data = {
            'embeddings': self.embeddings,
            'documents': self.documents
        }
        with open(self.data_file, 'wb') as f:
            pickle.dump(data, f)
            
        print(f"成功插入 {len(texts)} 条文档")
    
    def search(self, query: str, top_k: int = 3) -> List[Tuple[str, float]]:
        """搜索相似文档"""
        if not self.embeddings:
            self.load_collection()
        
        # 编码查询
        query_embedding = self.model.encode([query])[0]
        
        # 计算相似度
        similarities = []
        for i, doc_embedding in enumerate(self.embeddings):
            # 计算余弦相似度
            similarity = np.dot(query_embedding, doc_embedding) / (
                np.linalg.norm(query_embedding) * np.linalg.norm(doc_embedding)
            )
            similarities.append((i, similarity))
        
        # 排序并返回top_k
        similarities.sort(key=lambda x: x[1], reverse=True)
        
        documents = []
        for i, similarity in similarities[:top_k]:
            # 转换为距离（1 - 相似度）
            distance = 1.0 - similarity
            documents.append((self.documents[i], distance))
        
        return documents
