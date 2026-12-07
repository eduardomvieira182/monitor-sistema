import psutil
import argparse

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
    alertas = []
    for nome, valor in metricas.items():
        if valor > limites[nome]:
            alertas.append(f"Alerta: {nome} acima do limite! ({valor}% > {limites[nome]}%)")
    return alertas

def main():
    parser = argparse.ArgumentParser(description='Monitor de recursos do sistema.')
    parser.add_argument('--cpu', type=int, default=80, help='Limite de uso de CPU em porcentagem (padrão: 80)')
    parser.add_argument('--ram', type=int, default=80, help='Limite de uso de RAM em porcentagem (padrão: 80)')
    parser.add_argument('--disco', type=int, default=80, help='Limite de uso de Disco em porcentagem (padrão: 80)')
    args = parser.parse_args()

    limites = {
        'CPU': args.cpu,
        'RAM': args.ram,
        'Disco': args.disco
    }

    dados = ler_metricas()
    mostrar(dados)
    alertas = verificar_limite(dados, limites)
    for alerta in alertas:
        print(alerta)


if __name__ == "__main__":
    main()  