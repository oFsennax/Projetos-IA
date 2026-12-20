def verificar_servidor(nome, status):

    print("Servidor:", nome)

    if status == "Online":
        print("Funcionando normalmente!")

    else:
        print("Servidor indisponível!")


verificar_servidor("WEB-01", "Online")
verificar_servidor("WEB-02", "Offline")