import os
import requests
from bs4 import BeautifulSoup
import json
import pandas as pd


os.chdir(os.path.dirname(os.path.abspath(__file__)))

print("📌 Diretório atual:", os.getcwd())

url = "https://www.w3schools.com/python/python_intro.asp"


headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
}

print("🔄 Baixando conteúdo da página...")


res = requests.get(url, headers=headers)

if res.status_code != 200:
    print("❌ Erro ao acessar a página:", res.status_code)
    exit()


soup = BeautifulSoup(res.content, "html.parser")


conteudo = {
    "titulo": "",
    "subtitulos": [],
    "paragrafos": [],
    "exemplos_codigo": []
}


titulo = soup.find("h1")
conteudo["titulo"] = titulo.get_text(strip=True) if titulo else "Sem título"

for h2 in soup.find_all("h2"):
    conteudo["subtitulos"].append(h2.get_text(strip=True))


for p in soup.find_all("p"):
    texto = p.get_text(strip=True)
    if texto:
        conteudo["paragrafos"].append(texto)


for bloco in soup.find_all("div", class_="w3-code"):
    conteudo["exemplos_codigo"].append(bloco.get_text("\n", strip=True))


arquivo_json = "conteudo_python_w3.json"
arquivo_csv = "conteudo_python_w3.csv"


with open(arquivo_json, "w", encoding="utf-8") as f:
    json.dump(conteudo, f, ensure_ascii=False, indent=4)


df = pd.DataFrame({"Subtítulos": conteudo["subtitulos"]})
df.to_csv(arquivo_csv, index=False, encoding="utf-8")

print("\n✅ Extração concluída com sucesso!")
print("📄 JSON salvo em:", arquivo_json)
print("📊 CSV salvo em:", arquivo_csv)
print("\n🔍 Resumo:")
print("Título:", conteudo["titulo"])
print("Subtítulos encontrados:", len(conteudo["subtitulos"]))
print("Parágrafos encontrados:", len(conteudo["paragrafos"]))
print("Blocos de código encontrados:", len(conteudo["exemplos_codigo"]))
