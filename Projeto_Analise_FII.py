import numpy as np
import pandas as pd

# ==============================================================================
# 1. BASE DE EXEMPLO DE FIIs (SUBSTITUA OU COMPLEMENTE COM SEUS DADOS REAIS)
# ==============================================================================
dados_fiis = [
    {
        "Ticker": "FII_LOG_A",
        "Segmento": "Logistica",
        "Preco_Cota": 98.50,
        "VP_Cota": 106.00,
        "Dividendo_Mensal_Atual": 0.82,
        "Vacancia_Fisica": 0.035,
        "Alavancagem_PL": 0.08,
        "Num_Ativos": 14,
        "Contratos_Atipicos_Pct": 0.65,
    },
    {
        "Ticker": "FII_LOG_B",
        "Segmento": "Logistica",
        "Preco_Cota": 84.00,
        "VP_Cota": 102.50,
        "Dividendo_Mensal_Atual": 0.78,
        "Vacancia_Fisica": 0.095,
        "Alavancagem_PL": 0.16,
        "Num_Ativos": 9,
        "Contratos_Atipicos_Pct": 0.35,
    },
    {
        "Ticker": "FII_URB_C",
        "Segmento": "Renda_Urbana",
        "Preco_Cota": 92.00,
        "VP_Cota": 96.00,
        "Dividendo_Mensal_Atual": 0.80,
        "Vacancia_Fisica": 0.015,
        "Alavancagem_PL": 0.05,
        "Num_Ativos": 28,
        "Contratos_Atipicos_Pct": 0.80,
    },
    {
        "Ticker": "FII_LAJ_D",
        "Segmento": "Lajes_Corp",
        "Preco_Cota": 71.00,
        "VP_Cota": 105.00,
        "Dividendo_Mensal_Atual": 0.56,
        "Vacancia_Fisica": 0.180,
        "Alavancagem_PL": 0.12,
        "Num_Ativos": 5,
        "Contratos_Atipicos_Pct": 0.20,
    },
]

df = pd.DataFrame(dados_fiis)

# ==============================================================================
# 2. INDICADORES FUNDAMENTAIS E DE AVALIACAO RELATIVA
# ==============================================================================
df["P_VP"] = df["Preco_Cota"] / df["VP_Cota"]
df["Desconto_VP_Pct"] = (1 - df["P_VP"]) * 100
df["DY_Anualizado_Pct"] = (((1 + df["Dividendo_Mensal_Atual"] / df["Preco_Cota"]) ** 12) - 1) * 100

# Score simples normalizado (0 a 100): premia DY, desconto moderado, baixa vacancia e baixa alavancagem
# Penaliza vacancia muito alta e alavancagem elevada para evitar armadilha de valor
score_bruto = (
    0.30 * (df["DY_Anualizado_Pct"] / df["DY_Anualizado_Pct"].max())
    + 0.25 * (1 - df["Vacancia_Fisica"].clip(0, 0.30) / 0.30)
    + 0.25 * (1 - df["Alavancagem_PL"].clip(0, 0.35) / 0.35)
    + 0.20 * (1 - (df["P_VP"] - 0.85).abs().clip(0, 0.40) / 0.40)
)
df["Score_Qualidade_Preco"] = (score_bruto * 100).round(1)

# ==============================================================================
# 3. ANALISE DE SENSIBILIDADE: CHOQUE DE VACANCIA (+5 p.p.) NO DIVIDENDO
# ==============================================================================
# Aproximacao simples: queda proporcional na renda quando vacancia sobe 5 pontos percentuais
choque_vacancia = 0.05
vacancia_estressada = (df["Vacancia_Fisica"] + choque_vacancia).clip(upper=0.95)
fator_retencao = (1 - vacancia_estressada) / (1 - df["Vacancia_Fisica"]).clip(lower=0.05)

df["Dividendo_Estressado_R$"] = (df["Dividendo_Mensal_Atual"] * fator_retencao).round(2)
df["DY_Estressado_Pct"] = (
    (((1 + df["Dividendo_Estressado_R$"] / df["Preco_Cota"]) ** 12) - 1) * 100
).round(2)

print("=== RANKING E METRICAS DE FIIs ===")
cols_exibir = [
    "Ticker", "Segmento", "P_VP", "DY_Anualizado_Pct",
    "Vacancia_Fisica", "Alavancagem_PL", "DY_Estressado_Pct", "Score_Qualidade_Preco"
]
print(df[cols_exibir].sort_values("Score_Qualidade_Preco", ascending=False).to_string(index=False))

# Exporta para Excel / Power BI
df.to_excel("Analise_FIIs_Output.xlsx", index=False)
print("\nArquivo 'Analise_FIIs_Output.xlsx' gerado com sucesso!")