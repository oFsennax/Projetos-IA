servidores = [
    {"nome": "WEB-01", "status": "Online"},
    {"nome": "MAIL-01", "status": "Offline"},
    {"nome": "DNS-01", "status": "Online"}
]

for servidor in servidores:

    print("Servidor:", servidor["nome"])

    if servidor["status"] == "Online":
        print("Funcionando!")

    else:
        print("Indisponível!")

    print("----------------")