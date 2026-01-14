import os
import requests
import base64
import json
from typing import List, Dict, Optional
import time
from config import config


class GigaChatClient:
    def __init__(self, access_token: str = None):
        """
        Упрощенная инициализация клиента GigaChat
        Используем готовый Access Token

        Args:
            access_token: Access Token из .env файла
        """
        # Базовые URL
        self.auth_url = "https://ngw.devices.sberbank.ru:9443/api/v2/oauth"
        self.api_url = "https://gigachat.devices.sberbank.ru/api/v1"

        # Берем токен из config или передаваемого параметра
        self.access_token = access_token or config.GIGACHAT_ACCESS_TOKEN
        self.token_expiry = 0
        self.model = "GigaChat:latest"  # или "GigaChat-Pro" для больших задач

        # Если токен не указан, пытаемся получить его автоматически
        if not self.access_token or self.access_token == 'ваш_access_token_если_уже_получили':
            print("⚠️  Access Token не указан, пытаюсь получить...")
            self.access_token = self._get_access_token_auto()
        else:
            print(f"✅ Использую предоставленный Access Token")

        # Проверяем доступность API
        if self.access_token:
            self._test_connection()

    def _get_access_token_auto(self) -> Optional[str]:
        """Автоматическое получение Access Token из доступных ключей"""
        try:
            # Пробуем разные варианты получения токена
            if config.GIGACHAT_AUTHORIZATION_KEY:
                return self._get_token_with_auth_key(config.GIGACHAT_AUTHORIZATION_KEY)
            elif config.GIGACHAT_CLIENT_ID and config.GIGACHAT_CLIENT_SECRET:
                return self._get_token_with_credentials(config.GIGACHAT_CLIENT_ID, config.GIGACHAT_CLIENT_SECRET)
            elif config.GIGACHAT_CREDENTIALS:
                # Формат: client_id:client_secret
                if ':' in config.GIGACHAT_CREDENTIALS:
                    client_id, client_secret = config.GIGACHAT_CREDENTIALS.split(':', 1)
                    return self._get_token_with_credentials(client_id, client_secret)
            else:
                print("❌ Нет данных для авторизации в GigaChat")
                return None
        except Exception as e:
            print(f"❌ Ошибка автоматического получения токена: {e}")
            return None

    def _get_token_with_auth_key(self, authorization_key: str) -> Optional[str]:
        """Получение токена с Authorization Key"""
        headers = {
            'Content-Type': 'application/x-www-form-urlencoded',
            'Accept': 'application/json',
            'RqUID': str(int(time.time())),
            'Authorization': f'Basic {authorization_key}'
        }

        payload = {'scope': 'GIGACHAT_API_PERS'}

        try:
            response = requests.post(self.auth_url, headers=headers, data=payload, verify=False, timeout=10)

            if response.status_code == 200:
                data = response.json()
                token = data.get('access_token')
                self.token_expiry = time.time() + data.get('expires_in', 1800) - 300
                print(f"✅ Токен получен с Authorization Key")
                return token
            else:
                print(f"❌ Ошибка получения токена: {response.status_code}")
                return None

        except Exception as e:
            print(f"❌ Исключение при получении токена: {e}")
            return None

    def _get_token_with_credentials(self, client_id: str, client_secret: str) -> Optional[str]:
        """Получение токена с Client ID и Client Secret"""
        credentials = f"{client_id}:{client_secret}"
        authorization_key = base64.b64encode(credentials.encode()).decode()
        return self._get_token_with_auth_key(authorization_key)

    def _test_connection(self):
        """Тестирование подключения к API"""
        try:
            headers = {
                'Accept': 'application/json',
                'Authorization': f'Bearer {self.access_token}'
            }

            response = requests.get(
                f"{self.api_url}/models",
                headers=headers,
                verify=False,
                timeout=5
            )

            if response.status_code == 200:
                models = response.json().get('data', [])
                model_names = [model['id'] for model in models[:3]]  # Первые 3 модели
                print(f"✅ GigaChat подключен! Доступные модели: {', '.join(model_names)}...")
                return True
            else:
                print(f"❌ Ошибка подключения к GigaChat: {response.status_code}")
                return False

        except Exception as e:
            print(f"❌ Ошибка тестирования подключения: {e}")
            return False

    def _ensure_valid_token(self):
        """Проверяет валидность токена и обновляет при необходимости"""
        # Если токен просрочен или скоро истечет, обновляем
        #if not self.access_token or time.time() >= self.token_expiry:
        #    print("🔄 Токен истек или скоро истечет, обновляю...")
        #    self.access_token = self._get_access_token_auto()
        if not self.access_token:
            print("❌ Нет Access Token")

    def get_available_models(self) -> List[str]:
        """Получение списка доступных моделей"""
        self._ensure_valid_token()

        headers = {
            'Accept': 'application/json',
            'Authorization': f'Bearer {self.access_token}'
        }

        try:
            response = requests.get(f"{self.api_url}/models", headers=headers, verify=False, timeout=10)

            if response.status_code == 200:
                models = response.json().get('data', [])
                return [model['id'] for model in models]
            else:
                print(f"❌ Ошибка получения моделей: {response.status_code}")
                return []

        except Exception as e:
            print(f"❌ Ошибка получения списка моделей: {e}")
            return []

    def chat_completion(self, messages: List[Dict], model: str = None,
                        temperature: float = 0.7, max_tokens: int = 1000) -> Optional[str]:
        """
        Отправка запроса в нейросеть

        Args:
            messages: Список сообщений в формате [{"role": "user", "content": "текст"}]
            model: Модель для использования (по умолчанию из настроек)
            temperature: Креативность (0.0-1.0)
            max_tokens: Максимальное количество токенов в ответе
        """
        self._ensure_valid_token()

        if not self.access_token:
            print("❌ Нет Access Token для запроса")
            return None

        headers = {
            'Content-Type': 'application/json',
            'Accept': 'application/json',
            'Authorization': f'Bearer {self.access_token}'
        }

        payload = {
            "model": model or self.model,
            "messages": messages,
            "temperature": temperature,
            "max_tokens": max_tokens,
            "stream": False
        }

        try:
            response = requests.post(
                f"{self.api_url}/chat/completions",
                headers=headers,
                json=payload,
                verify=False,
                timeout=30
            )

            if response.status_code == 200:
                result = response.json()
                return result['choices'][0]['message']['content']
            else:
                print(f"❌ Ошибка запроса к GigaChat {response.status_code}: {response.text[:200]}")
                return None

        except requests.exceptions.Timeout:
            print("❌ Таймаут запроса к GigaChat")
            return None
        except Exception as e:
            print(f"❌ Ошибка запроса к GigaChat: {e}")
            return None

    def ask_with_context(self, question: str, context: str,
                         model: str = None) -> Optional[str]:
        """
        Задать вопрос с контекстом из базы знаний
        """
        system_prompt = """
        Ты - эксперт-консультант по BIM (Building Information Modeling) и работе с Autodesk Revit.
        Твоя задача - помогать пользователям с вопросами по информационному моделированию.

        ПРАВИЛА:
        1. На вопросы по BIM/Revit отвечай на основе предоставленного контекста
        2. На общие вопросы (о себе, приветствия) отвечай кратко и вежливо
        3. Если информации в контексте нет - честно говори об этом
        4. Будь полезным и профессиональным
        """

        user_prompt = f"""
        Контекст из технической документации (ТЗ на BIM):

        {context}

        Вопрос пользователя: {question}

        Если вопрос связан с BIM/Revit - ответь на основе контекста.
        Если вопрос общий или приветственный - ответь вежливо и кратко.
        """

        messages = [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt}
        ]

        return self.chat_completion(messages, model=model)

    def simple_chat(self, question: str) -> Optional[str]:
        """Простой чат без контекста (для тестов)"""
        messages = [
            {"role": "user", "content": question}
        ]

        return self.chat_completion(messages)

    def is_available(self) -> bool:
        """Проверяет доступность нейросети"""
        if not self.access_token:
            return False

        try:
            headers = {
                'Accept': 'application/json',
                'Authorization': f'Bearer {self.access_token}'
            }

            response = requests.get(
                f"{self.api_url}/models",
                headers=headers,
                verify=False,
                timeout=5
            )

            return response.status_code == 200

        except:
            return False