import requests
from bs4 import BeautifulSoup

url = "https://www.escolagames.com.br/planos-de-aula/estoura-balao"

response = requests.get(url)
if response.status_code == 200:
    print("Acesso ao site realizado com sucesso!\n")
    soup = BeautifulSoup(response.text, "html.parser")
    paragrafos = soup.find_all("p")
    print("Conteúdo extraído da página Plano ‘Estoura Balão’:\n")
    for p in paragrafos:
        texto = p.get_text().strip()
        if texto:
            print(texto)
else:
    print("Erro ao acessar o site:", response.status_code)
