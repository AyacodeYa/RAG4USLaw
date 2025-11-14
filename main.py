"""
宪法问答助手 - 主程序

这个程序实现了一个基于 RAG (检索增强生成) 的宪法问答系统。
使用 Milvus 作为向量数据库，结合大语言模型来回答用户关于宪法的问题。
"""

import sys
from pdf_processor import PDFProcessor
from vector_store import VectorStore
from rag_qa import RAGQA
import config


def initialize_system(pdf_path: str):
    """初始化系统并构建知识库"""
    print("=" * 80)
    print("宪法问答助手 - 初始化")
    print("=" * 80)
    
    # 1. 处理 PDF
    print("\n[1/5] 正在提取 PDF 文本...")
    processor = PDFProcessor(pdf_path)
    text = processor.extract_text()
    
    # 2. 分块文本
    print("\n[2/5] 正在分割文本...")
    chunks = processor.chunk_text(text, config.CHUNK_SIZE, config.CHUNK_OVERLAP)
    
    # 3. 连接 Milvus
    print("\n[3/5] 正在连接 Milvus...")
    vector_store = VectorStore()
    vector_store.connect()
    
    # 4. 创建集合
    print("\n[4/5] 正在创建向量集合...")
    vector_store.create_collection()
    
    # 5. 插入文档
    print("\n[5/5] 正在插入文档到向量数据库...")
    vector_store.insert_documents(chunks)
    
    print("\n✓ 系统初始化完成!")
    return vector_store


def load_system():
    """加载已有的向量数据库"""
    print("=" * 80)
    print("宪法问答助手 - 加载已有知识库")
    print("=" * 80)
    
    vector_store = VectorStore()
    vector_store.connect()
    vector_store.load_collection()
    
    print("\n✓ 系统加载完成!")
    return vector_store


def interactive_qa(qa_system: RAGQA):
    """交互式问答"""
    print("\n" + "=" * 80)
    print("欢迎使用宪法问答助手!")
    print("=" * 80)
    print("输入你的问题，我会基于宪法文档为你解答。")
    print("输入 'quit' 或 'exit' 退出程序")
    print("=" * 80)
    
    while True:
        try:
            question = input("\n请输入你的问题: ").strip()
            
            if not question:
                continue
            
            if question.lower() in ['quit', 'exit', 'q']:
                print("\n感谢使用，再见!")
                break
            
            # 回答问题
            qa_system.answer(question, top_k=config.TOP_K, show_context=False)
            
        except KeyboardInterrupt:
            print("\n\n程序被中断，再见!")
            break
        except Exception as e:
            print(f"\n出错了: {str(e)}")


def main():
    """主函数"""
    # PDF 文件路径
    pdf_path = "CHN-Constitution.pdf"
    vector_store = None
    
    print("\n请选择操作模式:")
    print("1. 首次运行 - 构建知识库 (处理 PDF 并存入向量数据库)")
    print("2. 直接使用 - 使用已有知识库")
    
    choice = input("\n请输入选项 (1 或 2): ").strip()
    
    try:
        if choice == "1":
            # 初始化系统并构建知识库
            vector_store = initialize_system(pdf_path)
        elif choice == "2":
            # 加载已有知识库
            vector_store = load_system()
        else:
            print("无效的选项，请重新运行程序")
            return
        
        # 创建问答系统
        qa_system = RAGQA(vector_store)
        
        # 开始交互式问答
        interactive_qa(qa_system)
        
    except Exception as e:
        print(f"\n程序出错: {str(e)}")
        import traceback
        traceback.print_exc()
    finally:
        # 清理资源
        if vector_store:
            vector_store.cleanup()


if __name__ == "__main__":
    main()
