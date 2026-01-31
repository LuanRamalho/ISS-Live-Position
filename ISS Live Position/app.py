import requests
import plotly.express as px

# URL da API para obter a posição atual da ISS
url = "http://api.open-notify.org/iss-now.json"
response = requests.get(url)
data = response.json()

# Extração das coordenadas
pos = data["iss_position"]
lat = float(pos["latitude"])
lon = float(pos["longitude"])

# Configuração do gráfico
title = "ISS Live Position"
fig = px.scatter_geo(lat=[lat], lon=[lon], title=title)

# Em vez de mostrar, salvamos como um arquivo HTML
fig.write_html("posicao_iss.html")

print("Arquivo 'posicao_iss.html' gerado com sucesso!")