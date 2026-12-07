import psutil
LIMITE = {'CPU': 80, 'RAM': 80, 'Disco': 80}

def ler_metricas():
  cpu = psutil.cpu_percent(interval=1)
  ram = psutil.virtual_memory().percent
  disc = psutil.disk_usage('/').percent
  return {
    'CPU': cpu,
    'RAM': ram,
    'Disco': disc
  }

def mostrar(metricas):
    for nome, valor in metricas.items():
        print(f"{nome}: {valor}%")

def verificar_limite(metricas):
    for nome, valor in metricas.items():
        if valor > LIMITE[nome]:
            print(f"ALERTA: {nome} acima do limite! ({valor}% > {LIMITE[nome]}%)")

dados = ler_metricas()
mostrar(dados)
verificar_limite(dados)
