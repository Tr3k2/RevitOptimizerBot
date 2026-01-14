import os
from dataclasses import dataclass
from dotenv import load_dotenv

load_dotenv()


@dataclass
class Config:
    # Токен Telegram бота
    BOT_TOKEN: str = os.getenv('BOT_TOKEN')

    # Ключи для GigaChat
    GIGACHAT_CLIENT_ID: str = os.getenv('GIGACHAT_CLIENT_ID', 'cf46d363-6687-4a2f-834f-4c766995aa6d')
    GIGACHAT_CLIENT_SECRET: str = os.getenv('GIGACHAT_CLIENT_SECRET', '')
    GIGACHAT_AUTHORIZATION_KEY: str = os.getenv('GIGACHAT_AUTHORIZATION_KEY', '')
    GIGACHAT_ACCESS_TOKEN: str = os.getenv('GIGACHAT_ACCESS_TOKEN', '')

    # Настройки нейросети
    GIGACHAT_MODEL: str = os.getenv('GIGACHAT_MODEL', 'GigaChat:latest')
    MAX_CONTEXT_LENGTH: int = int(os.getenv('MAX_CONTEXT_LENGTH', '2000'))


config = Config()