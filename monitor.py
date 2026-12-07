import psutil
import argparse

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

def verificar_limite(metricas, limites):
    for nome, valor in metricas.items():
        if valor > limites[nome]:
            print(f"ALERTA: {nome} acima do limite! ({valor}% > {limites[nome]}%)")

parser = argparse.ArgumentParser(description='Monitor de recursos do sistema.')
parser.add_argument('--cpu', type=int, default=80, help='Limite de uso da CPU')
parser.add_argument('--ram', type=int, default=80, help='Limite de uso da RAM')
parser.add_argument('--disco', type=int, default=80, help='Limite de uso do disco')
args = parser.parse_args()

limites = {
    'CPU': args.cpu,
    'RAM': args.ram,
    'Disco': args.disco
}

dados = ler_metricas()
mostrar(dados)
verificar_limite(dados, limites)
