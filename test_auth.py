# test_auth.py
import requests
import time

print("🔐 Тестируем получение Access Token с правильным scope")

AUTH_URL = "https://ngw.devices.sberbank.ru:9443/api/v2/oauth"
AUTHORIZATION_KEY = "Y2Y0NmQzNjMtNjY4Ny00YTJmLTgzNGYtNGM3NjY5OTVhYTZkOtCS0JDQqF9DTElFTlRfU0VDUkVUX9CX0JTQldCh0Kw="

headers = {
    'Content-Type': 'application/x-www-form-urlencoded',
    'Accept': 'application/json',
    'RqUID': str(int(time.time())),
    'Authorization': f'Basic {AUTHORIZATION_KEY}'
}

# Тест 1: С правильным scope
print("\n1️⃣ Тест с scope='GIGACHAT_API_PERS'")
payload = {'scope': 'GIGACHAT_API_PERS'}

try:
    response = requests.post(AUTH_URL, headers=headers, data=payload, verify=False, timeout=10)
    print(f"   Статус: {response.status_code}")
    print(f"   Ответ: {response.text}")

    if response.status_code == 200:
        data = response.json()
        print(f"\n   ✅ УСПЕХ! Access Token получен")
        print(f"   Токен: {data.get('access_token')[:50]}...")
        print(f"   Действителен: {data.get('expires_in')} секунд")
    else:
        print(f"\n   ❌ Ошибка {response.status_code}")

except Exception as e:
    print(f"   💥 Ошибка: {e}")

# Тест 2: Без scope (для сравнения)
print("\n\n2️⃣ Тест без scope (ожидаем ошибку)")
payload = {}

try:
    response = requests.post(AUTH_URL, headers=headers, data=payload, verify=False, timeout=10)
    print(f"   Статус: {response.status_code}")
    print(f"   Ответ: {response.text}")

except Exception as e:
    print(f"   💥 Ошибка: {e}")