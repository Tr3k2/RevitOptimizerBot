# get_new_token.py
import requests
import uuid

url = "https://ngw.devices.sberbank.ru:9443/api/v2/oauth"
AUTHORIZATION_KEY = "MDE5YmJiNTctNzY3Yy03OTEwLWE2MjUtOGUzM2E4MTA5ZTFhOjIwZmMyMTdkLTFiMGMtNGVmNy04MGNlLTRjZjE5ODY1YjdmOQ=="

payload = {'scope': 'GIGACHAT_API_PERS'}
headers = {
    'Content-Type': 'application/x-www-form-urlencoded',
    'Accept': 'application/json',
    'RqUID': str(uuid.uuid4()),
    'Authorization': f'Basic {AUTHORIZATION_KEY}'
}

response = requests.post(url, headers=headers, data=payload, verify=False)
print(f"Статус: {response.status_code}")
print(f"Новый токен: {response.json().get('access_token')}")