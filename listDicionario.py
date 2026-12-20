servidores = [
    {
        "nome": "WEB-01",
        "ip": "192.168.0.10",
        "status": "Online"
    },
    {
        "nome": "MAIL-01",
        "ip": "192.168.0.20",
        "status": "Offline"
    },
    {
        "nome": "DNS-01",
        "ip": "192.168.0.30",
        "status": "Online"
    }   
]

for servidor in servidores:

    print("Servidor:", servidor["nome"])
    print("IP:", servidor["ip"])
    print("Status:", servidor["status"])
    print("-------------------")