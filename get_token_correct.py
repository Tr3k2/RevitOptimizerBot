import requests
import uuid

print("🎯 ПРАВИЛЬНЫЙ запрос Access Token")
print("=" * 60)

url = "https://ngw.devices.sberbank.ru:9443/api/v2/oauth"

# 1. ВАШ Authorization Key (не Base64 от ClientID:Secret!)
# Нужно получить в Sber AI Studio в разделе "Ключи"
AUTHORIZATION_KEY = "MDE5YmJiNTctNzY3Yy03OTEwLWE2MjUtOGUzM2E4MTA5ZTFhOjIwZmMyMTdkLTFiMGMtNGVmNy04MGNlLTRjZjE5ODY1YjdmOQ=="

payload = {
    'scope': 'GIGACHAT_API_PERS'
}

headers = {
    'Content-Type': 'application/x-www-form-urlencoded',
    'Accept': 'application/json',
    'RqUID': str(uuid.uuid4()),  # Генерируем новый UUID
    'Authorization': f'Basic {AUTHORIZATION_KEY}'
}

print(f"🔑 Authorization Key: {AUTHORIZATION_KEY[:30]}...")
print(f"📡 RqUID: {headers['RqUID']}")
print(f"📦 Payload: {payload}")

print("\n🔄 Отправляем запрос...")

try:
    response = requests.post(url, headers=headers, data=payload, verify=False, timeout=10)

    print(f"\n📊 Статус: {response.status_code}")
    print(f"📝 Ответ: {response.text}")

    if response.status_code == 200:
        import json

        data = response.json()
        access_token = data.get('access_token')
        expires_in = data.get('expires_in')

        print("\n" + "=" * 60)
        print("🎉 УСПЕХ! Access Token получен!")
        print("=" * 60)
        print(f"Access Token: {access_token}")
        print(f"Expires in: {expires_in} секунд")

        # Тест полученного токена
        print("\n🔍 Тестируем полученный токен...")
        test_headers = {
            'Accept': 'application/json',
            'Authorization': f'Bearer {access_token}'
        }

        test_response = requests.get(
            "https://gigachat.devices.sberbank.ru/api/v1/models",
            headers=test_headers,
            verify=False,
            timeout=10
        )

        if test_response.status_code == 200:
            models = test_response.json()
            print(f"✅ Модели доступны!")
            for model in models.get('data', []):
                print(f"   • {model['id']}")
        else:
            print(f"❌ Тест моделей: {test_response.status_code}")

    elif response.status_code == 401:
        print("\n❌ Ошибка 401: Неверный Authorization Key")
        print("   Нужно получить ПРАВИЛЬНЫЙ Authorization Key в Sber AI Studio")

except Exception as e:
    print(f"\n💥 Ошибка: {e}")

print("\n" + "=" * 60)
print("📋 Если 401 - ключ неверный")
print("📋 Если 200 - УСПЕХ! Копируем Access Token в .env")
print("=" * 60)