# 🎯 Automação de Amostragem para Monitoria de Qualidade (QA)

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=flat-square&logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=flat-square&logo=pandas&logoColor=white)
![Status](https://img.shields.io/badge/Status-Concluído-2EA44F?style=flat-square)

Pipeline automatizado em Python desenvolvido para eliminar a seleção manual de atendimentos na área de Qualidade (QA). O script cruza a base analítica de interações realizadas com a escala ativa de operadores e realiza o sorteio imparcial e estratificado de amostras para auditoria.

---

### 💡 Problema de Negócio & Impacto
Plataformas de atendimento nem sempre possuem módulos nativos de sorteio auditável por operador. Anteriormente, a seleção das interações era feita manualmente em planilhas, gerando:
* **Alto tempo operacional** gasto na preparação diária das filas de monitoria;
* **Risco de viés humano** na escolha dos chamados avaliados;
* **Baixa escalabilidade** conforme o aumento no volume de agentes.

**Resultado:** Redução do tempo de preparação da rotina de monitoria de horas para poucos segundos, garantindo rastreabilidade e distribuição equitativa entre todos os agentes ativos.

---

### ⚙️ Arquitetura & Fluxo do Processo

```text
[Base de Atendimentos (.xlsx/.csv)] ──┐
                                      ├──▶ [Tratamento & Cruzamento (Pandas)] ──▶ [Amostragem Aleatória por Agente] ──▶ [Relatório Final QA (.xlsx)]
[Escala de Agentes Ativos (.xlsx)]  ──┘
