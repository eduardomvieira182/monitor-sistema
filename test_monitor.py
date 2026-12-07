from monitor import verificar_limite


def test_sem_alertas_quando_tudo_abaixo_do_limite():
    metricas = {"CPU": 10, "RAM": 20, "Disco": 30}
    limites = {"CPU": 80, "RAM": 80, "Disco": 80}
    assert verificar_limite(metricas, limites) == []

def test_cpu_acima_do_limite():
    metricas = {"CPU": 95, "RAM": 20, "Disco": 30}
    limites = {"CPU": 80, "RAM": 80, "Disco": 80}
    assert verificar_limite(metricas, limites) == ["Alerta: CPU acima do limite! (95% > 80%)"]
