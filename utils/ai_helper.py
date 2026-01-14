from typing import Optional, List
from .documents import document_searcher
from .gigachat_client import GigaChatClient
from config import config


class AIHelper:
    def __init__(self):
        """Инициализация помощника с нейросетью"""
        print("🤖 Инициализация ИИ-помощника...")

        # Инициализируем клиент GigaChat
        try:
            self.giga_client = GigaChatClient()

            if self.giga_client.is_available():
                print("✅ GigaChat подключен и готов к работе")
            else:
                print("⚠️  GigaChat недоступен, используется режим умного поиска")
                self.giga_client = None

        except Exception as e:
            print(f"❌ Ошибка инициализации GigaChat: {e}")
            self.giga_client = None

    def search_in_knowledge_base(self, query: str, max_results: int = 3) -> str:
        """
        Поиск релевантной информации в базе знаний

        Args:
            query: Поисковый запрос
            max_results: Максимальное количество релевантных фрагментов
        """
        results = document_searcher.search_in_documents(query)

        if not results:
            return "В базе знаний нет информации по данному запросу."

        # Собираем контекст из наиболее релевантных результатов
        context_parts = []
        for result in results[:max_results]:
            # Укорачиваем слишком длинные фрагменты
            excerpt = result['excerpt']
            if len(excerpt) > 500:
                excerpt = excerpt[:500] + "..."

            context_parts.append(f"Документ: {result['document']}\nФрагмент: {excerpt}\n")

        return "\n---\n".join(context_parts)

    def ask_question(self, question: str) -> Optional[str]:
        """
        Задать вопрос нейросети с контекстом из базы знаний

        Args:
            question: Вопрос пользователя
        """
        try:
            # 1. Ищем релевантный контекст в базе знаний
            context = self.search_in_knowledge_base(question)

            # 2. Проверяем доступность GigaChat
            if not self.giga_client or not self.giga_client.is_available():
                return self._fallback_response(question, context)

            # 3. Отправляем запрос в нейросеть
            response = self.giga_client.ask_with_context(
                question=question,
                context=context
            )

            if response:
                return response
            else:
                return self._fallback_response(question, context)

        except Exception as e:
            print(f"❌ Ошибка в AIHelper.ask_question: {e}")
            return f"❌ Произошла ошибка при обработке вашего вопроса. Пожалуйста, попробуйте позже или воспользуйтесь поиском в документах."

    def _fallback_response(self, question: str, context: str) -> str:
        """Резервный ответ если GigaChat недоступен"""
        if "нет информации" in context:
            return f"🔍 По вашему вопросу '{question}' в базе знаний нет информации.\n\n📞 Рекомендую обратиться к BIM-координатору."

        response = f"🔍 На основе вашего вопроса '{question}' найдено в документах:\n\n"
        response += context
        response += "\n\n📚 Для подробной информации используйте поиск в документах или обратитесь к BIM-координатору."

        return response

    def is_available(self) -> bool:
        """Проверяет доступность нейросети"""
        return self.giga_client is not None and self.giga_client.is_available()


# Создаем глобальный экземпляр
ai_helper = AIHelper()