# Monitor de Sistema
![CI](https://github.com/eduardomvieira182/monitor-sistema/actions/workflows/ci.yml/badge.svg)

Um programa em Python que mostra o uso de CPU, RAM e disco e avisa quando passam de um limite.

## Como usar?
```
git clone https://github.com/eduardomvieira182/monitor-sistema.git
cd monitor-sistema
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python monitor.py
python monitor.py --cpu 90 --ram 50 --disco 80
python monitor.py --help
```
## Testes

Um dos primeiros testes verifica que não há alertas quando está tudo abaixo do limite. O outro verifica que há alertas quando a CPU passa dos limites
```
python -m pytest -v
```
## Tecnologias 

- Python
- psutil
- argparse
- pytest
- GitHub Actions