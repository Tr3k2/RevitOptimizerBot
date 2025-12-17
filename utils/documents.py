import os
import re
from typing import List, Dict, Optional
import docx


class DocumentSearch:
    def __init__(self, knowledge_base_path: str = "knowledge_base"):
        self.knowledge_base_path = knowledge_base_path
        self.documents = self._load_documents()

    def _load_documents(self) -> List[Dict]:
        """Загружает все документы из базы знаний"""
        documents = []

        if not os.path.exists(self.knowledge_base_path):
            return documents

        for filename in os.listdir(self.knowledge_base_path):
            if filename.endswith('.docx'):
                filepath = os.path.join(self.knowledge_base_path, filename)
                try:
                    doc = docx.Document(filepath)
                    content = "\n".join([paragraph.text for paragraph in doc.paragraphs])

                    documents.append({
                        'filename': filename,
                        'title': filename.replace('.docx', ''),
                        'content': content,
                        'filepath': filepath
                    })
                    print(f"✅ Загружен документ: {filename}")
                except Exception as e:
                    print(f"❌ Ошибка загрузки {filename}: {e}")

        return documents

    def search_in_documents(self, query: str) -> List[Dict]:
        """Ищет информацию по запросу во всех документах"""
        results = []
        query_lower = query.lower()

        for doc in self.documents:
            content_lower = doc['content'].lower()

            # Поиск вхождения
            if query_lower in content_lower:
                # Найдем контекст вокруг вхождения
                start_idx = content_lower.find(query_lower)
                context_start = max(0, start_idx - 200)
                context_end = min(len(doc['content']), start_idx + len(query) + 200)

                excerpt = doc['content'][context_start:context_end]

                # Найдем ближайший заголовок
                lines = doc['content'].split('\n')
                title = ""
                for line in lines[:10]:  # Ищем заголовок в первых 10 строках
                    if line.strip() and len(line.strip()) < 100:
                        title = line.strip()
                        break

                results.append({
                    'document': doc['title'],
                    'excerpt': excerpt,
                    'full_match': query_lower in excerpt.lower(),
                    'filename': doc['filename']
                })

        return results

    def get_document_titles(self) -> List[str]:
        """Возвращает список названий документов"""
        return [doc['title'] for doc in self.documents]

    def get_document_content(self, title: str) -> Optional[str]:
        """Возвращает содержимое документа по названию"""
        for doc in self.documents:
            if doc['title'].lower() == title.lower():
                return doc['content']
        return None


# Создаем глобальный экземпляр для использования в боте
document_searcher = DocumentSearch()