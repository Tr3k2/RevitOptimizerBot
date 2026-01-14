from aiogram import Router, F
from aiogram.types import Message
from aiogram.filters import CommandStart
from aiogram.fsm.state import State, StatesGroup
from aiogram.fsm.context import FSMContext

from keyboards.main_menu import get_main_keyboard, get_speedup_options, get_knowledge_keyboard, get_ai_keyboard, \
    get_ai_conversation_keyboard
from utils.documents import document_searcher
from utils.ai_helper import ai_helper

router = Router()


# Состояния для поиска и ИИ
class UserState(StatesGroup):
    waiting_for_query = State()
    waiting_for_ai_question = State()
    in_ai_conversation = State()


@router.message(CommandStart())
async def cmd_start(message: Message):
    welcome_text = """
👋 <b>Добро пожаловать в Revit Assistant Bot!</b>

Я помогу вам оптимизировать работу с Revit файлами и ускорить производительность.

🔍 <b>Основные возможности:</b>
• Ускорение работы Revit
• Проверка рабочих наборов
• Оптимизация файлов
• Рекомендации по настройкам

Выберите действие из меню ниже или опишите вашу проблему!
    """

    await message.answer(
        welcome_text,
        reply_markup=get_main_keyboard(),
        parse_mode="HTML"
    )


@router.message(F.text == "🚀 Ускорить работу Revit")
async def speedup_revit(message: Message):
    speedup_text = """
⚡ <b>Ускорение работы Revit</b>

Выберите вариант для оптимизации:

<u>Основные рекомендации:</u>
• <b>Акселератор</b> - ускоряет открытие файлов на 40-60%
• <b>Диск C:</b> - проверьте свободное место (минимум 10-15 ГБ)
• <b>Браузер</b> - закройте лишние вкладки для экономии ОЗУ
• <b>Рабочие наборы</b> - проверьте организацию элементов
• <b>Очистка</b> - удалите неиспользуемые элементы
• <b>Аналитика</b> - настройте фоновые расчеты
    """

    await message.answer(
        speedup_text,
        reply_markup=get_speedup_options(),
        parse_mode="HTML"
    )


@router.message(F.text == "⚡ Включить Акселератор")
async def enable_accelerator(message: Message):
    accelerator_text = """
🚀 <b>Включение Акселератора Revit</b>

<b>Что делает Акселератор:</b>
• Ускоряет открытие файлов из другого офиса на 40-60%
• Оптимизирует работу с сетевыми файлами
• Уменьшает время загрузки связанных файлов

<b>Как включить:</b>
1. Откройте Revit
2. Перейдите в <code>Файл → Параметры</code>
3. Выберите вкладку <code>Производительность</code>
4. Поставьте галочку <code>"Использовать акселератор"</code>
5. Перезапустите Revit

<b>Результат:</b> Значительное ускорение открытия файлов!
    """

    await message.answer(
        accelerator_text,
        parse_mode="HTML"
    )


@router.message(F.text == "💽 Проверить диск C:")
async def check_disk_c(message: Message):
    disk_text = """
💾 <b>Проверка диска C:</b>

<b>Почему это важно:</b>
• Windows использует диск C: для временных файлов
• Нехватка места замедляет ВСЁ
• Revit активно использует системный диск

<b>Что делать:</b>
1. Проверьте свободное место на диске C:
2. Минимум: <b>10-15 ГБ свободно</b>
3. Рекомендуется: <b>20+ ГБ свободно</b>

<b>Как очистить:</b>
• Очистите корзину
• Удалите временные файлы (%temp%)
• Используйте встроенную очистку диска
• Перенесите большие файлы на другие диски
    """

    await message.answer(
        disk_text,
        parse_mode="HTML"
    )


@router.message(F.text == "🌐 Закрыть браузер")
async def close_browser(message: Message):
    browser_text = """
🌐 <b>Закройте браузер и другие приложения</b>

<b>Проблема:</b>
• Каждая вкладка браузера потребляет ОЗУ
• Revit очень требователен к оперативной памяти
• Нехватка ОЗУ = тормоза и вылеты

<b>Рекомендации:</b>
1. Закройте все ненужные вкладки браузера
2. Закройте другие тяжелые приложения
3. Оставьте минимум 4-8 ГБ свободной ОЗУ для Revit
4. Используйте диспетчер задач для контроля памяти

<b>Результат:</b> Более стабильная работа Revit!
    """

    await message.answer(
        browser_text,
        parse_mode="HTML"
    )


@router.message(F.text == "📁 Проверить рабочие наборы")
async def check_worksets(message: Message):
    workset_text = """
📁 <b>Проверка рабочих наборов</b>

<b>Что важно:</b>
• Элементы должны принадлежать своим рабочим наборам
• Особенно критично для арматуры КЖ и связанных файлов
• Минимум - должны быть РН связанных файлов других разделов

<b>Рекомендации по организации:</b>
• Создавайте отдельные РН для связанных файлов
• Группируйте элементы по функциональности
• Используйте понятные имена (как на скриншоте)
• Регулярно проверяйте принадлежность элементов

<b>Пример рациональной структуры:</b>
• АР_Внутренняя отделка
• АР_Металл
• Связь_КЖ
• Связь_ОВ
• Общие уровни и сетки
    """

    await message.answer(
        workset_text,
        parse_mode="HTML"
    )


@router.message(F.text == "🗑️ Удалить неиспользуемые элементы")
async def remove_unused_elements(message: Message):
    remove_text = """
🗑️ <b>Удаление неиспользуемых элементов</b>

<b>Что удалять:</b>
• Неиспользуемые группы
• Чертежи САПР (DWG)
• Неиспользуемые виды
• Неиспользуемые семейства

<b>Почему это важно:</b>
• Эти данные занимают место в файле
• Revit фоном поддерживает их "работоспособность"
• Постоянно обновляет их, тратя ресурсы

<b>Как удалить:</b>
1. Откройте диалог "Управление" в Revit
2. Перейдите на вкладки "Группы", "САПР", "Виды"
3. Удалите неиспользуемые элементы
4. Сохраните файл со сжатием

<b>Результат:</b> Уменьшение размера файла и ускорение работы!
    """

    await message.answer(
        remove_text,
        parse_mode="HTML"
    )


@router.message(F.text == "📊 Аналитические данные")
async def analytical_data(message: Message):
    analytical_text = """
📊 <b>Аналитические данные модели</b>

<b>Что это:</b>
• Соединения труб/воздуховодов
• Расчёты в Типах Систем (скорость/давление)
• Расчёт объема помещений
• Аналитическая модель КЖ

<b>Проблема:</b>
• Данные постоянно обновляются в фоновом режиме
• Занимают вычислительные ресурсы
• Могут замедлять работу

<b>Решение:</b>
• BIM-координатор может помочь отключить ненужные расчеты
• Решение должно быть совместным с проектировщиком
• Отключайте только то, что действительно не нужно

<b>Важно:</b> Не отключайте аналитику без согласования с руководителем группы!
    """

    await message.answer(
        analytical_text,
        parse_mode="HTML"
    )


@router.message(F.text == "❓ Помощь")
async def help_command(message: Message):
    help_text = """
❓ <b>Помощь по использованию бота</b>

🤖 <b>Revit Assistant Bot</b> - ваш помощник в оптимизации работы с Revit файлами.

<b>Основные функции:</b>
• <b>Ускорение работы Revit</b> - рекомендации по повышению производительности
• <b>Проверка рабочих наборов</b> - оптимизация организации элементов
• <b>Оптимизация файлов</b> - уменьшение размера и повышение стабильности
• <b>Настройки системы</b> - проверка ресурсов компьютера

<b>Как использовать:</b>
1. Выберите нужный раздел из главного меню
2. Следуйте рекомендациям для каждого пункта
3. Для сложных вопросов обратитесь к BIM-координатору

<b>Частые проблемы:</b>
• Медленная работа Revit → "Ускорить работу Revit"
• Большой размер файла → "Оптимизация файла"  
• Ошибки при открытии → "Проверить рабочие наборы"
• Нехватка памяти → "Закрыть браузер"

Для связи с BIM-координатором используйте соответствующую кнопку в меню.
    """

    await message.answer(
        help_text,
        parse_mode="HTML"
    )


async def contact_bim_coordinator(message: Message):
    """Функция для контакта с BIM-координатором"""
    contact_text = """
📞 <b>Связь с BIM-координатором</b>

<b>Когда обращаться к BIM-координатору:</b>
• Сложные случаи оптимизации файлов
• Настройка рабочих наборов
• Проблемы со связанными файлами
• Оптимизация семейств
• Отключение аналитических данных
• Сжатие файлов хранилища

<b>BIM-координатор поможет:</b>
• Настроить рабочие наборы оптимальным образом
• Пересохранить файл хранилища со сжатием
• Оптимизировать семейства для уменьшения веса
• Отключить ненужные фоновые расчеты
• Выявить и удалить неиспользуемые элементы

<b>Контактная информация:</b>
Для связи с BIM-координатором обратитесь:
• По внутренней почте
• Через корпоративный мессенджер
• Лично в офисе

<b>Подготовьте перед обращением:</b>
• Описание проблемы
• Имя файла который нужно оптимизировать
• Информацию о возникающих ошибках
    """

    await message.answer(
        contact_text,
        parse_mode="HTML"
    )


@router.message(F.text == "📞 Связаться с BIM-координатором")
async def contact_bim_coordinator_handler(message: Message):
    """Обработчик кнопки связи с BIM-координатором"""
    await contact_bim_coordinator(message)


@router.message(F.text == "📚 База знаний")
async def knowledge_base(message: Message):
    kb_text = """
📚 <b>База знаний по BIM</b>

Здесь собраны основные документы и требования к информационным моделям.

<b>Доступные функции:</b>
• Просмотр списка документов
• Поиск по всем документам
• Быстрый доступ к основным ТЗ
• Инструкция по использованию

Выберите действие:
    """

    await message.answer(
        kb_text,
        reply_markup=get_knowledge_keyboard(),
        parse_mode="HTML"
    )


@router.message(F.text == "📋 Список документов")
async def list_documents(message: Message):
    documents = document_searcher.get_document_titles()

    if not documents:
        await message.answer("📭 База знаний пуста. Добавьте документы в папку knowledge_base/")
        return

    docs_text = "📋 <b>Доступные документы:</b>\n\n"
    for i, doc in enumerate(documents, 1):
        docs_text += f"{i}. {doc}\n"

    docs_text += "\nВыберите документ для быстрого доступа или воспользуйтесь поиском."

    await message.answer(
        docs_text,
        parse_mode="HTML"
    )


@router.message(F.text == "📄 ТЗ стадия Р")
async def tz_stage_r(message: Message):
    # Пробуем разные варианты имен файлов
    possible_names = [
        "Приложение ТЗ на БИМ ст.Р.docx",
        "Требования к ИМ BIM стадия Р.docx",
        "ТЗ стадия Р.docx"
    ]

    content = None

    for filename in possible_names:
        content = document_searcher.get_document_content(filename.replace('.docx', ''))
        if content:
            break

    if not content:
        await message.answer("📭 Документ 'ТЗ стадия Р' не найден в базе знаний.")
        return

    # Отправляем первые 4000 символов (ограничение Telegram)
    preview = content[:4000] + "..." if len(content) > 4000 else content

    await message.answer(
        f"📄 <b>Требования к ИМ BIM - Стадия Р</b>\n\n{preview}",
        parse_mode="HTML"
    )


@router.message(F.text == "📄 ТЗ стадия П")
async def tz_stage_p(message: Message):
    # Пробуем разные варианты имен файлов
    possible_names = [
        "Приложение ТЗ на БИМ ст.П (2).docx",
        "Приложение ТЗ на БИМ ст.П.docx",
        "Требования к ИМ BIM стадия П.docx",
        "ТЗ стадия П.docx"
    ]

    content = None

    for filename in possible_names:
        content = document_searcher.get_document_content(filename.replace('.docx', ''))
        if content:
            break

    if not content:
        await message.answer("📭 Документ 'ТЗ стадия П' не найден в базе знаний.")
        return

    preview = content[:4000] + "..." if len(content) > 4000 else content

    await message.answer(
        f"📄 <b>Требования к ИМ BIM - Стадия П</b>\n\n{preview}",
        parse_mode="HTML"
    )


@router.message(F.text == "📑 Регламент ТЗ")
async def tz_regulation(message: Message):
    content = document_searcher.get_document_content("Регламент ТЗ на БИМ")

    if not content:
        await message.answer("📭 Документ 'Регламент ТЗ' не найден в базе знаний.")
        return

    preview = content[:4000] + "..." if len(content) > 4000 else content

    await message.answer(
        f"📑 <b>Регламент ТЗ на БИМ</b>\n\n{preview}",
        parse_mode="HTML"
    )


@router.message(F.text == "🔍 Поиск в документах")
async def start_search(message: Message, state: FSMContext):
    await message.answer(
        "🔍 <b>Поиск в документах</b>\n\n"
        "Введите ваш запрос для поиска по всем документам.\n"
        "Например: 'LOD', 'коллизии', 'допустимые пересечения'",
        parse_mode="HTML"
    )
    await state.set_state(UserState.waiting_for_query)


@router.message(UserState.waiting_for_query)
async def process_search_query(message: Message, state: FSMContext):
    query = message.text.strip()

    if len(query) < 3:
        await message.answer("❌ Запрос должен содержать минимум 3 символа.")
        return

    await message.answer(f"🔎 Ищу '{query}' в документах...")

    results = document_searcher.search_in_documents(query)

    if not results:
        await message.answer(
            f"❌ По запросу '{query}' ничего не найдено.\n"
            "Попробуйте использовать другие ключевые слова.",
            reply_markup=get_knowledge_keyboard()
        )
        await state.clear()
        return

    response = f"✅ <b>Найдено результатов по запросу '{query}': {len(results)}</b>\n\n"

    for i, result in enumerate(results[:5], 1):  # Ограничиваем 5 результатами
        response += f"📄 <b>{result['document']}</b>\n"
        excerpt = result['excerpt'].replace('\n', ' ')
        if len(excerpt) > 300:
            excerpt = excerpt[:300] + "..."
        response += f"📝 {excerpt}\n\n"

    if len(results) > 5:
        response += f"📌 ... и еще {len(results) - 5} результатов\n\n"

    response += "Для нового поиска нажмите '🔍 Поиск в документах'"

    await message.answer(
        response,
        parse_mode="HTML",
        reply_markup=get_knowledge_keyboard()
    )
    await state.clear()


@router.message(F.text == "❓ Как искать?")
async def how_to_search(message: Message):
    help_text = """
❓ <b>Как пользоваться поиском в документах</b>

<b>Примеры запросов:</b>
• <code>LOD</code> - информация об уровне детализации
• <code>коллизии</code> - требования к проверке на коллизии  
• <code>Navisworks</code> - использование ПО для проверки
• <code>допустимые пересечения</code> - требования к коллизиям
• <code>архитектурные решения</code> - требования к АР
• <code>конструктивные решения</code> - требования к КР

<b>Советы:</b>
• Используйте конкретные термины из ТЗ
• Поиск чувствителен к регистру (лучше писать как в документах)
• Минимальная длина запроса - 3 символа
• Для просмотра полного документа используйте кнопки быстрого доступа
    """

    await message.answer(
        help_text,
        parse_mode="HTML"
    )


@router.message(F.text == "🤖 Задать вопрос ИИ")
async def ask_ai(message: Message, state: FSMContext):
    """Начало диалога с ИИ"""

    # Проверяем доступность нейросети
    if not ai_helper.is_available():
        await message.answer(
            "❌ Нейросеть временно недоступна.\n"
            "Пожалуйста, используйте поиск в документах или обратитесь к BIM-координатору.",
            reply_markup=get_main_keyboard()
        )
        return

    ai_text = """
🤖 <b>Задайте вопрос ИИ-ассистенту</b>

Я отвечу на ваши вопросы, основываясь на базе знаний по BIM и Revit.

<b>Примеры вопросов:</b>
• Какие требования к LOD на стадии Р?
• Как проверяются коллизии в Navisworks?
• Какие дисциплины моделируются в BIM?

<b>Режим диалога:</b>
• Задавайте вопросы по очереди
• Я буду отвечать на каждый
• Для выхода нажмите "❌ Завершить диалог"

Задайте ваш первый вопрос:
    """

    await message.answer(
        ai_text,
        reply_markup=get_ai_conversation_keyboard(),  # Новая клавиатура
        parse_mode="HTML"
    )
    await state.set_state(UserState.in_ai_conversation)  # ← Новое состояние


@router.message(UserState.in_ai_conversation)
async def process_conversation_question(message: Message, state: FSMContext):
    """Обработка вопросов в режиме диалога"""

    # Обработка команд выхода
    if message.text == "❌ Завершить диалог":
        await message.answer(
            "✅ Диалог завершен. Спасибо за общение!",
            reply_markup=get_main_keyboard()
        )
        await state.clear()
        return

    elif message.text == "🏠 В главное меню":
        await message.answer(
            "🏠 Возвращаемся в главное меню...",
            reply_markup=get_main_keyboard()
        )
        await state.clear()
        return

    elif message.text == "📚 Поиск в документах":
        await message.answer(
            "📚 Переходим к поиску в документах...",
            reply_markup=get_knowledge_keyboard()
        )
        await state.set_state(UserState.waiting_for_query)
        return

    elif message.text == "📞 Связаться с BIM-координатором":
        await contact_bim_coordinator(message)
        # Остаемся в диалоге после показа информации
        await message.answer(
            "🤖 Продолжаем диалог. Задавайте вопросы...",
            reply_markup=get_ai_conversation_keyboard()
        )
        return

    # Если это обычный вопрос
    question = message.text.strip()

    if len(question) < 3:
        await message.answer(
            "❌ Вопрос должен содержать минимум 3 символа.",
            reply_markup=get_ai_conversation_keyboard()
        )
        return

    # Отправляем уведомление о начале обработки
    processing_msg = await message.answer(
        "🤔 <b>Думаю над ответом...</b>",
        parse_mode="HTML"
    )

    try:
        # Получаем ответ от нейросети
        response = ai_helper.ask_question(question)

        if response:
            # Форматируем ответ
            answer_text = f"""
🤖 <b>Вопрос:</b> {question}

<b>Ответ:</b>
{response}

---
<i>Задайте следующий вопрос или завершите диалог.</i>
            """

            # Отправляем ответ (разбиваем если слишком длинный)
            if len(answer_text) > 4000:
                # Разбиваем на части
                parts = [answer_text[i:i + 4000] for i in range(0, len(answer_text), 4000)]
                for i, part in enumerate(parts):
                    await message.answer(
                        part,
                        parse_mode="HTML",
                        reply_markup=get_ai_conversation_keyboard() if i == len(parts) - 1 else None
                    )
            else:
                await message.answer(
                    answer_text,
                    parse_mode="HTML",
                    reply_markup=get_ai_conversation_keyboard()
                )
        else:
            await message.answer(
                "❌ Не удалось получить ответ от нейросети.\n"
                "Попробуйте сформулировать вопрос иначе.",
                reply_markup=get_ai_conversation_keyboard()
            )

    except Exception as e:
        print(f"❌ Ошибка при обработке вопроса ИИ: {e}")
        await message.answer(
            "❌ Произошла ошибка при обработке вашего вопроса.\n"
            "Пожалуйста, попробуйте позже.",
            reply_markup=get_ai_conversation_keyboard()
        )

    # Удаляем сообщение о обработке
    try:
        await processing_msg.delete()
    except:
        pass

    # ОСТАЕМСЯ в состоянии диалога!
    # Не вызываем await state.clear() - это ключевое изменение


@router.message(UserState.waiting_for_ai_question)
async def process_ai_question(message: Message, state: FSMContext):
    """Обработка вопроса для ИИ (старый обработчик - оставлен для совместимости)"""

    if message.text == "❌ Отмена":
        await message.answer(
            "❌ Вопрос отменен.",
            reply_markup=get_main_keyboard()
        )
        await state.clear()
        return

    question = message.text.strip()

    if len(question) < 5:
        await message.answer(
            "❌ Вопрос должен содержать минимум 5 символов.",
            reply_markup=get_ai_keyboard()
        )
        return

    # Отправляем уведомление о начале обработки
    processing_msg = await message.answer(
        "🤔 <b>Ищу ответ...</b>\n\n"
        "Анализирую базу знаний и формирую ответ...",
        parse_mode="HTML"
    )

    try:
        # Получаем ответ от нейросети
        response = ai_helper.ask_question(question)

        if response:
            # Форматируем ответ
            answer_text = f"""
🤖 <b>Вопрос:</b> {question}

<b>Ответ:</b>
{response}

---
<i>Ответ сгенерирован на основе анализа базы знаний по BIM.</i>
            """

            # Отправляем ответ (разбиваем если слишком длинный)
            if len(answer_text) > 4000:
                # Разбиваем на части
                parts = [answer_text[i:i + 4000] for i in range(0, len(answer_text), 4000)]
                for i, part in enumerate(parts):
                    await message.answer(
                        part,
                        parse_mode="HTML",
                        reply_markup=get_main_keyboard() if i == len(parts) - 1 else None
                    )
            else:
                await message.answer(
                    answer_text,
                    parse_mode="HTML",
                    reply_markup=get_main_keyboard()
                )
        else:
            await message.answer(
                "❌ Не удалось получить ответ от нейросети.\n"
                "Попробуйте сформулировать вопрос иначе или воспользуйтесь поиском в документах.",
                reply_markup=get_main_keyboard()
            )

    except Exception as e:
        print(f"❌ Ошибка при обработке вопроса ИИ: {e}")
        await message.answer(
            "❌ Произошла ошибка при обработке вашего вопроса.\n"
            "Пожалуйста, попробуйте позже или воспользуйтесь поиском в документах.",
            reply_markup=get_main_keyboard()
        )

    # Удаляем сообщение о обработке
    try:
        await processing_msg.delete()
    except:
        pass

    await state.clear()


@router.message(F.text == "❌ Отмена")
async def cancel_handler(message: Message, state: FSMContext):
    """Отмена любого действия"""
    current_state = await state.get_state()

    if current_state is None:
        await message.answer(
            "Нечего отменять.",
            reply_markup=get_main_keyboard()
        )
        return

    # Если мы в диалоге, предлагаем специальную клавиатуру
    if current_state == UserState.in_ai_conversation.state:
        await message.answer(
            "❌ Завершить диалог? Используйте кнопку '❌ Завершить диалог'",
            reply_markup=get_ai_conversation_keyboard()
        )
    else:
        await state.clear()
        await message.answer(
            "❌ Действие отменено.",
            reply_markup=get_main_keyboard()
        )


@router.message(F.text == "🏠 Главное меню")
async def go_to_main_menu(message: Message):
    await cmd_start(message)