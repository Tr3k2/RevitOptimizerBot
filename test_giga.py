import requests
import time
import base64

print("🎯 ФИНАЛЬНЫЙ ТЕСТ GigaChat API")
print("=" * 60)

AUTH_URL = "https://ngw.devices.sberbank.ru:9443/api/v2/oauth"
AUTHORIZATION_KEY = "MDE5YmJiNTctNzY3Yy03OTEwLWE2MjUtOGUzM2E4MTA5ZTFhOjIwZmMyMTdkLTFiMGMtNGVmNy04MGNlLTRjZjE5ODY1YjdmOQ=="

# Расшифруем ключ чтобы убедиться
try:
    decoded = base64.b64decode(AUTHORIZATION_KEY).decode('utf-8')
    print(f"🔍 Расшифрованный ключ: {decoded}")
    client_id, client_secret = decoded.split(":")
    print(f"✅ Client ID: {client_id}")
    print(f"✅ Client Secret: {client_secret[:10]}... (первые 10 символов)")
except:
    print("❌ Ошибка расшифровки ключа")

print("\n" + "=" * 60)

# Тест получения токена
headers = {
    'Content-Type': 'application/x-www-form-urlencoded',
    'Accept': 'application/json',
    'RqUID': str(int(time.time())),  # Генерируем уникальный ID
    'Authorization': f'Basic {AUTHORIZATION_KEY}'
}

payload = {'scope': 'GIGACHAT_API_PERS'}

print("🔄 Отправляем запрос на получение Access Token...")

try:
    # Отключаем предупреждения SSL для теста
    import urllib3

    urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

    response = requests.post(AUTH_URL, headers=headers, data=payload, verify=False, timeout=15)

    print(f"📡 Статус: {response.status_code}")

    if response.status_code == 200:
        data = response.json()
        access_token = data.get('access_token')
        expires_in = data.get('expires_in')

        print(f"\n🎉 УСПЕХ! Access Token получен!")
        print(f"✅ Токен (первые 50 символов): {access_token[:50]}...")
        print(f"✅ Действителен: {expires_in} секунд ({expires_in / 3600:.1f} часов)")

        print("\n" + "=" * 60)
        print("📋 Обновите .env файл:")
        print(f"GIGACHAT_ACCESS_TOKEN={access_token}")
        print("=" * 60)

        # Тест использования токена
        print("\n🔍 Тестируем использование токена...")
        headers = {
            'Accept': 'application/json',
            'Authorization': f'Bearer {access_token}'
        }

        test_response = requests.get(
            "https://gigachat.devices.sberbank.ru/api/v1/models",
            headers=headers,
            verify=False,
            timeout=10
        )

        if test_response.status_code == 200:
            models = test_response.json()
            print(f"✅ Модели доступны: {[m['id'] for m in models.get('data', [])]}")
        else:
            print(f"❌ Тест моделей: {test_response.status_code}")

    else:
        print(f"❌ Ошибка: {response.status_code}")
        print(f"📝 Ответ: {response.text}")

except Exception as e:
    print(f"💥 Критическая ошибка: {e}")
    import traceback

    traceback.print_exc()

print("\n" + "=" * 60)
print("🎯 Если получили Access Token - бот заработает!")
print("=" * 60)