# Análise Comparativa de FIIs de Tijolo (Python + Power BI)

Projeto de análise quantitativa e fundamentalista de **Fundos de Investimento Imobiliário (FIIs)** listados na B3, unindo extração manual auditada de relatórios gerenciais oficiais (**Fundos.NET / CVM**), modelagem de score e estresse em **Python** e visualização executiva em **Power BI Desktop**.

## 🎯 Objetivo
Avaliar cinco FIIs relevantes de tijolo sob a ótica de **qualidade operacional, estrutura de capital e preço relativo**, evitando análises simplistas baseadas apenas em *Dividend Yield* nominal ou `P/VP` isolado (*value trap*).

## 📊 Cesta Analisada (Base Out–Nov/2026)
* **Logística:** `BTLG11`, `HGLG11`, `XPLG11`
* **Híbrido (Escritórios + Logística):** `KNRI11`
* **Lajes Corporativas:** `PVBI11`

## 🛠️ Metodologia & Pipeline
1. **Coleta de Dados Primários:** Indicadores operacionais (vacância física e financeira, alavancagem/LTV, número de ativos e % de contratos atípicos) extraídos diretamente dos **Relatórios Gerenciais** oficiais (Nov/2026 para BTLG11, HGLG11, KNRI11 e XPLG11; Out/2026 para PVBI11).
2. **Motor em Python (`pandas` / `numpy` / `openpyxl`):**
   * Cálculo de `P/VP`, `Desconto sobre VP (%)` e `DY Anualizado`.
   * **Score de Qualidade & Preço (0–100):** média ponderada entre *DY Anualizado* (30%), *Vacância Física* (25%), *Alavancagem/PL* (25%) e *Aderência de P/VP* (20%).
   * **Teste de Estresse Ponderado:** choque base de `+6 p.p.` na vacância física atenuado pela proporção de contratos atípicos (`1 - 0,5 * %_Atípicos`) e pressão proporcional à alavancagem.
3. **Dashboard Executivo (Power BI Desktop):** Visualização comparativa de *Score*, *DY Base vs. Estressado*, cartões de média da cesta e tabela consolidada de indicadores.

## 📈 Principais Resultados
| Ticker | Segmento | P/VP | DY Base (a.a.) | Vacância Física | Alavancagem / PL | % Atípicos | DY Estressado | Score |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **BTLG11** | Logística | 0,92 | 10,39% | 1,10% | 1,80% | 32,00% | 9,86% | **91,9** |
| **KNRI11** | Híbrido | 0,94 | 8,92% | 1,73% | 0,00% | 45,76% | 8,50% | **87,8** |
| **XPLG11** | Logística | 0,88 | 11,24% | 2,60% | 14,36% | 37,00% | 10,38% | **85,9** |
| **HGLG11** | Logística | 0,88 | 9,97% | 2,90% | 12,50% | 31,00% | 9,26% | **83,7** |
| **PVBI11** | Lajes Corp. | 0,58 | 7,53% | 19,60% | 0,00% | 0,00% | 6,90% | **60,4** |

## 🧠 Principais Insights
* **Qualidade & Resiliência:** `BTLG11` e `KNRI11` lideram o ranking combinando vacância baixa, estrutura de capital conservadora e forte presença de contratos atípicos/longo prazo.
* **Retorno vs. Alavancagem:** `XPLG11` apresenta o maior *DY Anualizado* base (11,24%), mas exige monitoramento de obrigações/alavancagem (14,36% do PL) e inadimplência.
* **Risco de *Value Trap*:** `PVBI11` negocia com o maior desconto nominal (`P/VP 0,58`), porém enfrenta vacância física elevada (19,60%), vacância financeira com carências (30,8%) e carteira 100% típica — reforçando a importância de avaliar o ativo físico e os gatilhos de ocupação.

## 📁 Estrutura do Repositório
* `entrada_fiis.csv` — Base estruturada com dados reais extraídos dos relatórios.
* `analise_fiis.py` — Script de cálculo de indicadores, score e teste de estresse.
* `Analise_FIIs_5_Fundos_PowerBI.xlsx` — Saída formatada pronta para conexão no Power BI.
* `Analise_FIIs_5_Fundos_PowerBI.pbix` — Dashboard interativo no Power BI Desktop.

---
*Aviso: Este projeto tem finalidade estritamente educacional e de portfólio, não constituindo recomendação de compra ou venda de ativos.*
