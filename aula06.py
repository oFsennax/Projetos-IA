import json

servidor = {
    "nome": "WEB-01",
    "ip": "192.168.0.10",
    "status": "Online",
    "uso_cpu": 75
}

dados_json = json.dumps(servidor, indent=4)

print(dados_json)