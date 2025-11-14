import requests
import json
from typing import List, Tuple


class RAGQA:
    """基于 RAG 的问答系统（使用 Ollama）"""
    
    def __init__(self, vector_store):
        self.vector_store = vector_store
        self.ollama_url = "http://localhost:11434/api/generate"
        # 固定使用小模型
        self.model_name = "qwen3:1.7b"  # 直接指定使用小模型
        print(f"使用固定模型: {self.model_name}")
        
        # 备用模型列表（如果需要的话）
        self.available_models = [
            "qwen3:1.7b",       # 最轻量，1.7B参数（优先使用）
            "qwen2.5:7b",       # 中等智能，7B参数  
            "llama3.1:8b",      # Meta开源模型
            # "qwen2.5:14b",    # 最智能，14B参数（已注释）
        ]
        
    def select_best_model(self):
        """自动选择最好的可用模型"""
        try:
            # 获取本地已安装的模型
            response = requests.get("http://localhost:11434/api/tags", timeout=5)
            if response.status_code == 200:
                installed_models = [model['name'] for model in response.json().get('models', [])]
                print(f"检测到已安装模型: {installed_models}")
                
                # 按优先级选择最好的模型
                for model in self.available_models:
                    if model in installed_models:
                        print(f"选择模型: {model}")
                        return model
                
                # 如果都没有，返回第一个安装的模型
                if installed_models:
                    print(f"使用默认模型: {installed_models[0]}")
                    return installed_models[0]
                    
            return "qwen3:1.7b"  # 默认回退
        except:
            return "qwen3:1.7b"  # 默认回退
    
    def retrieve_context(self, question: str, top_k: int = 3) -> List[Tuple[str, float]]:
        """检索相关文档"""
        return self.vector_store.search(question, top_k=top_k)
    
    def generate_answer(self, question: str, context_docs: List[Tuple[str, float]]) -> str:
        """基于检索到的文档生成答案（使用 Ollama）"""
        # 构建上下文
        context = "\n\n".join([doc[0] for doc in context_docs])
        
        # 构建提示词
        prompt = f"""你是一个专业的宪法问答助手。请基于以下参考文档回答用户的问题。

参考文档：
{context}

用户问题：{question}

请提供准确、详细的答案。如果参考文档中没有足够的信息来回答问题，请明确说明。"""

        try:
            # 先检查 Ollama 服务是否运行
            try:
                health_response = requests.get("http://localhost:11434/api/tags", timeout=5)
                if health_response.status_code != 200:
                    return "Ollama 服务未正常运行。请运行: ollama serve"
            except:
                return "无法连接到 Ollama 服务。请确保 Ollama 正在运行 (ollama serve)"
            
            # 调用 Ollama API
            payload = {
                "model": self.model_name,
                "prompt": prompt,
                "stream": False
            }
            
            response = requests.post(
                self.ollama_url,
                json=payload,
                headers={"Content-Type": "application/json"},
                timeout=60
            )
            
            if response.status_code == 200:
                result = response.json()
                return result.get('response', '抱歉，生成答案时出现问题。')
            elif response.status_code == 404:
                # 模型不存在，尝试常见模型
                common_models = ["llama3.2", "qwen2.5", "gemma2", "llama3.1"]
                return f"模型 '{self.model_name}' 不存在。请检查可用模型: ollama list\n或尝试安装常见模型: ollama pull {common_models[0]}"
            else:
                return f"调用 Ollama 失败，状态码: {response.status_code}\n响应: {response.text}"
                
        except requests.exceptions.ConnectionError:
            return "无法连接到 Ollama 服务。请确保 Ollama 正在运行 (ollama serve)"
        except Exception as e:
            return f"生成答案时出错: {str(e)}"
    
    def answer(self, question: str, top_k: int = 3, show_context: bool = False) -> str:
        """回答用户问题"""
        print(f"\n问题: {question}")
        print("=" * 80)
        
        # 检索相关文档
        print("正在检索相关文档...")
        context_docs = self.retrieve_context(question, top_k=top_k)
        
        if show_context:
            print("\n检索到的相关文档:")
            for i, (doc, distance) in enumerate(context_docs, 1):
                print(f"\n文档 {i} (相似度分数: {distance:.4f}):")
                print(doc[:200] + "..." if len(doc) > 200 else doc)
        
        # 生成答案
        print("\n正在生成答案...")
        answer = self.generate_answer(question, context_docs)
        
        print("\n答案:")
        print(answer)
        print("=" * 80)
        
        return answer
