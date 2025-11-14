import PyPDF2
from typing import List


class PDFProcessor:
    """处理 PDF 文件的类"""
    
    def __init__(self, pdf_path: str):
        self.pdf_path = pdf_path
    
    def extract_text(self) -> str:
        """从 PDF 中提取所有文本"""
        text = ""
        try:
            with open(self.pdf_path, 'rb') as file:
                pdf_reader = PyPDF2.PdfReader(file)
                total_pages = len(pdf_reader.pages)
                
                print(f"正在处理 PDF，共 {total_pages} 页...")
                
                for page_num in range(total_pages):
                    page = pdf_reader.pages[page_num]
                    text += page.extract_text()
                    
                print(f"成功提取 {len(text)} 个字符")
                
        except Exception as e:
            print(f"提取 PDF 文本时出错: {str(e)}")
            raise
        
        return text
    
    def chunk_text(self, text: str, chunk_size: int = 500, overlap: int = 50) -> List[str]:
        """将文本分割成小块"""
        chunks = []
        start = 0
        text_length = len(text)
        
        while start < text_length:
            end = start + chunk_size
            chunk = text[start:end]
            
            # 尝试在句号、问号或换行符处分割
            if end < text_length:
                for delimiter in ['\n\n', '\n', '。', '？', '！', '.', '?', '!']:
                    last_delimiter = chunk.rfind(delimiter)
                    if last_delimiter != -1 and last_delimiter > chunk_size * 0.5:
                        chunk = text[start:start + last_delimiter + 1]
                        end = start + last_delimiter + 1
                        break
            
            if chunk.strip():
                chunks.append(chunk.strip())
            
            start = end - overlap
        
        print(f"文本已分割成 {len(chunks)} 个块")
        return chunks
