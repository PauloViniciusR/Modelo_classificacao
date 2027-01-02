import pandas as pd


def organiza_resultados(resultados):
    """Converte os resultados de cross_validate em uma linha por modelo e fold."""
    tabelas = []

    for modelo, metricas in resultados.items():
        tabela = pd.DataFrame(metricas)
        tabela.insert(0, "model", modelo)
        tabela["time_seconds"] = tabela["fit_time"] + tabela["score_time"]
        tabelas.append(tabela)

    return pd.concat(tabelas, ignore_index=True) if tabelas else pd.DataFrame()
