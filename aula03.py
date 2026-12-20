uso_cpu = 40

if uso_cpu >= 90:
    print("ALERTA: CPU CRÍTICA!")

elif uso_cpu >= 70:
    print("ATENÇÃO: CPU ELEVADA!")

else:
    print("CPU NORMAL!")