from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

def get_main_keyboard():
    return ReplyKeyboardMarkup(
        keyboard=[
            [
                KeyboardButton(text="🚀 Ускорить работу Revit"),
                KeyboardButton(text="📚 База знаний")
            ],
            [
                KeyboardButton(text="🤖 Задать вопрос ИИ"),
                KeyboardButton(text="📞 Связаться с BIM-координатором")
            ]
        ],
        resize_keyboard=True,
        one_time_keyboard=False
    )

def get_speedup_options():
    return ReplyKeyboardMarkup(
        keyboard=[
            [
                KeyboardButton(text="⚡ Включить Акселератор"),
                KeyboardButton(text="💽 Проверить диск C:")
            ],
            [
                KeyboardButton(text="🌐 Закрыть браузер"),
                KeyboardButton(text="📁 Проверить рабочие наборы")
            ],
            [
                KeyboardButton(text="🗑️ Удалить неиспользуемые элементы"),
                KeyboardButton(text="📊 Аналитические данные")
            ],
            [
                KeyboardButton(text="❓ Помощь"),
                KeyboardButton(text="🏠 Главное меню")
            ]
        ],
        resize_keyboard=True,
        one_time_keyboard=False
    )

def get_knowledge_keyboard():
    return ReplyKeyboardMarkup(
        keyboard=[
            [
                KeyboardButton(text="📋 Список документов"),
                KeyboardButton(text="🔍 Поиск в документах")
            ],
            [
                KeyboardButton(text="📄 ТЗ стадия Р"),
                KeyboardButton(text="📄 ТЗ стадия П")
            ],
            [
                KeyboardButton(text="📑 Регламент ТЗ"),
                KeyboardButton(text="❓ Как искать?")
            ],
            [
                KeyboardButton(text="🏠 Главное меню")
            ]
        ],
        resize_keyboard=True,
        one_time_keyboard=False
    )

def get_ai_conversation_keyboard():
    return ReplyKeyboardMarkup(
        keyboard=[
            [
                KeyboardButton(text="❌ Завершить диалог"),
                KeyboardButton(text="🏠 В главное меню")
            ],
            [
                KeyboardButton(text="📚 Поиск в документах"),
                KeyboardButton(text="📞 Связаться с BIM-координатором")
            ]
        ],
        resize_keyboard=True,
        one_time_keyboard=False
    )


def get_ai_keyboard():
    return None