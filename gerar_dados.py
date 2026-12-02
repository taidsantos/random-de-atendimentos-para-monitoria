import random
from datetime import datetime, timedelta
from pathlib import Path
import pandas as pd


def gerar_bases_ficticias(qtd_interacoes: int = 40) -> None:
    """Gera planilhas fictícias de agentes e interações para testes do pipeline."""
    pasta_dados = Path("data")
    pasta_dados.mkdir(parents=True, exist_ok=True)

    # 1. Base de Agentes Ativos 
    agentes = [
        {"Ids": "AG-101", "Nome": "Mariana Costa", "Supervisor": "Carlos Mendes", "Status": "Ativo"},
        {"Ids": "AG-102", "Nome": "Lucas Oliveira", "Supervisor": "Carlos Mendes", "Status": "Ativo"},
        {"Ids": "AG-103", "Nome": "Fernanda Lima", "Supervisor": "Juliana Rocha", "Status": "Ativo"},
        {"Ids": "AG-104", "Nome": "Rafael Souza", "Supervisor": "Juliana Rocha", "Status": "Ativo"},
        {"Ids": "AG-105", "Nome": "Beatriz Alves", "Supervisor": "Carlos Mendes", "Status": "Ativo"},
        {"Ids": "AG-106", "Nome": "Thiago Santos", "Supervisor": "Juliana Rocha", "Status": "Férias"},
    ]
    df_agentes = pd.DataFrame(agentes)

    # 2. Base de Interações Realizadas 
    canais = ["Voz", "Chat", "WhatsApp"]
    finalizacoes = [
        "Resolvido no Primeiro Contato",
        "Transferido N2",
        "Dúvida Esclarecida",
        "Solicitação de Estorno",
        "Atualização Cadastral",
    ]

    interacoes = []
    data_base = datetime(2026, 12, 1, 8, 0)

    for i in range(1, qtd_interacoes + 1):
        # Sorteia entre os 5 primeiros agentes (AG-106 fica sem registros de propósito)
        agente_selecionado = random.choice(agentes[:5])
        horario_chamada = data_base + timedelta(minutes=random.randint(5, 600))

        interacoes.append(
            {
                "Id da conversa": f"CONV-{10000 + i}",
                "AgentId": agente_selecionado["Ids"],
                "data": horario_chamada.strftime("%Y-%m-%d %H:%M:%S"),
                "agente": agente_selecionado["Nome"],
                "supervisor": agente_selecionado["Supervisor"],
                "canal": random.choice(canais),
                "finalização": random.choice(finalizacoes),
                "tma_segundos": random.randint(90, 720),
            }
        )

    df_interacoes = pd.DataFrame(interacoes)

    # Exporta os arquivos Excel
    caminho_agentes = pasta_dados / "agentes.xlsx"
    caminho_interacoes = pasta_dados / "interacoes.xlsx"

    df_agentes.to_excel(caminho_agentes, index=False)
    df_interacoes.to_excel(caminho_interacoes, index=False)

    print(f"Arquivos gerados com sucesso:\n- {caminho_agentes}\n- {caminho_interacoes}")


if __name__ == "__main__":
    gerar_bases_ficticias()
