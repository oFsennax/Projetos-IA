def analisar_cpu(servidor, uso_cpu):

    print("Servidor:", servidor)

    if uso_cpu >= 90:
        return "CRÍTICO"

    elif uso_cpu >= 70:
        return "ATENÇÃO"

    else:
        return "NORMAL"


resultado = analisar_cpu("WEB-01", 40)

print("Diagnóstico:", resultado)