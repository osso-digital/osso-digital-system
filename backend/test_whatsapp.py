import requests
import os

TOKEN = "EAARoYvYVFlUBQZCBensv3uZAZAUQNGKZAgwkWegAtJTsndDMWZBDBCgQZCazoYaxnAYEvLHjCsjpFZA4oylqNxhZAEwpBZAX8pJbwZCotCsRhYh7nSBxXNlLoDb5UfJgy85BZAm6CIZCRol6bOfC2tm8ZBAdqMZA3mrPHTpeVtu4ZBCVek0UlpmnimpGx4i9TbTe15khXimtjlZCvVpzQAMUWjxqysO3yEOiLti0rieTZCwzlllxCA6KOZAdC3hBQIlzNNmdh20t29BbFZAZCOdUo62NBfTOJZAsXlcOuZADY4CXZBDggDixQZDZD"
PHONE_ID = "920390544502061"

url = f"https://graph.facebook.com/v18.0/{PHONE_ID}/messages"

payload = {
    "messaging_product": "whatsapp",
    "to": "5511939369778",
    "type": "text",
    "text": {"body": "teste python API"}
}

headers = {
    "Authorization": f"Bearer {TOKEN}",
    "Content-Type": "application/json"
}

r = requests.post(url, json=payload, headers=headers)

print("STATUS:", r.status_code)
print("RESPOSTA:", r.text)