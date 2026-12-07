import psutil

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


dados = ler_metricas()
mostrar(dados)