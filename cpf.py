import requests

cpf = '28282553875'
url = f'https://api.cpfhub.io/cpf/{cpf}'
headers = {
    'x-api-key': '1c206e8164402eaaf702bf6e8b27b6c59ffc7ddd7ee511bfbcf6ce05ee114cad',
    'Accept': 'application/json'
}

response = requests.get(url, headers=headers)
data = response.json()
print(data)