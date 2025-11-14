"""
简单测试脚本 - 用于验证系统各个模块
"""

def test_pdf_extraction():
    """测试 PDF 提取功能"""
    print("测试 PDF 提取...")
    from pdf_processor import PDFProcessor
    
    processor = PDFProcessor("CHN-Constitution.pdf")
    text = processor.extract_text()
    
    print(f"提取文本长度: {len(text)}")
    print(f"前 200 个字符: {text[:200]}")
    
    chunks = processor.chunk_text(text, chunk_size=500, overlap=50)
    print(f"分割成 {len(chunks)} 个块")
    print(f"第一个块: {chunks[0][:100]}")
    
    return True


def test_vector_store():
    """测试向量存储功能"""
    print("\n测试向量存储...")
    from vector_store import VectorStore
    
    vector_store = VectorStore()
    
    # 测试编码
    test_texts = ["测试文本一", "测试文本二"]
    embeddings = vector_store.encode_texts(test_texts)
    
    print(f"编码维度: {len(embeddings[0])}")
    print("✓ 向量编码正常")
    
    return True


def test_milvus_connection():
    """测试 Milvus 连接"""
    print("\n测试 Milvus 连接...")
    from vector_store import VectorStore
    
    try:
        vector_store = VectorStore()
        vector_store.connect()
        print("✓ Milvus 连接成功")
        return True
    except Exception as e:
        print(f"✗ Milvus 连接失败: {str(e)}")
        return False


def test_openai_api():
    """测试 OpenAI API"""
    print("\n测试 OpenAI API...")
    from openai import OpenAI
    import config
    
    try:
        client = OpenAI(
            api_key=config.OPENAI_API_KEY,
            base_url=config.OPENAI_API_BASE
        )
        
        response = client.chat.completions.create(
            model=config.LLM_MODEL,
            messages=[{"role": "user", "content": "你好"}],
            max_tokens=10
        )
        
        print(f"API 响应: {response.choices[0].message.content}")
        print("✓ OpenAI API 正常")
        return True
    except Exception as e:
        print(f"✗ OpenAI API 失败: {str(e)}")
        return False


if __name__ == "__main__":
    print("=" * 80)
    print("系统测试")
    print("=" * 80)
    
    results = []
    
    # 测试 PDF 提取
    try:
        results.append(("PDF 提取", test_pdf_extraction()))
    except Exception as e:
        print(f"PDF 提取测试失败: {str(e)}")
        results.append(("PDF 提取", False))
    
    # 测试向量编码
    try:
        results.append(("向量编码", test_vector_store()))
    except Exception as e:
        print(f"向量编码测试失败: {str(e)}")
        results.append(("向量编码", False))
    
    # 测试 Milvus
    results.append(("Milvus 连接", test_milvus_connection()))
    
    # 测试 OpenAI
    results.append(("OpenAI API", test_openai_api()))
    
    # 输出结果
    print("\n" + "=" * 80)
    print("测试结果汇总")
    print("=" * 80)
    for name, result in results:
        status = "✓ 通过" if result else "✗ 失败"
        print(f"{name}: {status}")
    
    all_passed = all(r[1] for r in results)
    if all_passed:
        print("\n所有测试通过! 系统可以正常使用。")
    else:
        print("\n部分测试失败，请检查配置和依赖。")
