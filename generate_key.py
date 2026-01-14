import base64

client_id = "cf46d363-6687-4a2f-834f-4c766995aa6d"
client_secret = "ВАШ_CLIENT_SECRET_ЗДЕСЬ"  # Полученный из Sber AI Studio

credentials = f"{client_id}:{client_secret}"
authorization_key = base64.b64encode(credentials.encode()).decode()

print("📋 Добавьте в .env файл:")
print(f"GIGACHAT_CLIENT_ID={client_id}")
print(f"GIGACHAT_CLIENT_SECRET={client_secret}")
print(f"GIGACHAT_AUTHORIZATION_KEY={authorization_key}")