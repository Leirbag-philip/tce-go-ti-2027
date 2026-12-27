# Análise Matemática e Simulação Monte Carlo (V2 — Empírica D04/2022 + Cota PcD)
**Concurso:** TCE-GO (Edital nº 01/2026) — Técnico de Controle Externo – Especialidade: Tecnologia da Informação (Banca FCC)  
**Calibração Empírica Oficial:** Edital nº 09/2023 (Resultado Definitivo TCE-GO 2022 — D04 Analista TI e A01 PcD, Banca FCC)  
**Prova:** 17/01/2027 • **Horizonte:** 22 dias • **Simulação:** Python 3 (`seed=42`, $N_{\text{pop}}=100.000$/regime, $5.000$ coortes, $100.000$ realizações/perfil)

---

## 1. Auditoria Empírica do Edital nº 09/2023 (TCE-GO 2022 — FCC)

A inversão linear exata da fórmula de Nota Padronizada da FCC sobre os **11 candidatos habilitados em D04 (Analista TI — 288 inscritos, taxa de habilitação de 3,82%, ZERO PcD habilitados)** no Anexo II (p. 13) do Edital nº 09/2023 revela os parâmetros reais da banca em TI (erro residual $< 0,02$ em todos os 11 candidatos):

| Bloco (D04 TI — 2022) | Questões (2022) | Inclinação FCC ($\Delta \text{NP}/\Delta A$) | $\sigma_{2022}$ Real | $\mu_{2022}$ Real (% acerto) | Escala 2026 (25G / 45E) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Conhecimentos Específicos I (Peso 2)** | 40 | `3,7882` pts/questão | **`5,28`** | `14,46` (`36,15%`) | **$\sigma_E \approx 5,94 \approx 6,00$** ($\mu_{\text{ref}} = 16,27$) |
| **Conhecimentos Gerais (Peso 1)** | 60 | `1,2772` pts/questão | **`7,83`** | `27,37` (`45,62%`) | **$\sigma_G \approx 3,26$** ($\mu_{\text{ref}} = 11,40$) |
| **Discursiva — Estudo de Caso TI** | 0–100 | Mín. 60,00 (2022) | **`7,41`** (entre hab.) | Média hab.: **`72,58`** (Mediana `75,70`) | **Máx. 2022: `81,00`** • **Estimativa Teto 2026: `82–85`** |

### Por que o teto da Discursiva em 2026 é estimado em ~82–85 (e não 90–100)
1. **Severidade específica da FCC em TI:** No mesmo Edital nº 09/2023, **A01 (Controle Externo)** e **C03 (Engenharia)** tiveram notas **`100,00`** e dezenas de candidatos acima de `90,00`. Já em **D04 (TI)**, a maior nota entre todos os candidatos foi **`81,00`** (Anderson Orui, 2º lugar), com apenas 11 habilitados de 288 inscritos.
2. **Estimativa para 2026 (Teoria de Valores Extremos):** Como o teto *foi* `81,00` em 2022 (com 288 inscritos e ~30–40 discursivas corrigidas) e em 2026 há **5.222 inscritos** (~100–130 discursivas corrigidas entre Ampla, Negros e PcD), o máximo esperado pela cauda superior sobe de **`81,00` para ~`82,0`–`85,0`** (P99,5 populacional simulado: `78,0` no Difícil, `79,9` no Médio e `82,2` no Fácil). Planejar nota `90–95` é irreal; a **meta técnica excelente e realista é `74–78 / 100`**.

---

## 2. Regras Oficiais da Cota PcD (Edital nº 01/2026 — Técnico TI)

- **Inscritos Totais (TI):** `5.222` (`3.655` presentes estimados a 30% de abstenção — definem $\mu$ e $\sigma$ da Nota Padronizada).
- **Inscritos PcD (TI):** **`298` candidatos** (`5,71%` do total; `~209` presentes a 30% de abstenção; `224` a 25%; `194` a 35%).
- **Distribuição das 10 Vagas Imediatas:** `7` Ampla + `2` Negros + **`1` vaga imediata PcD** (+ Cadastro de Reserva).
- **Grande vantagem estrutural PcD:** **TODOS os candidatos PcD habilitados na objetiva ($S_{\text{obj}} \ge 150,00$) têm o Estudo de Caso corrigido** (sem o funil de 48ª posição da Ampla), e o mínimo da discursiva em 2026 é **`50,00 / 100`** (em 2022 era 60,00).
- **Dois cenários de modelagem PcD:**
  - **PcD Paridade (Conservador):** os `208` concorrentes PcD têm distribuição idêntica à Ampla ($\Delta \mu = 0$).
  - **PcD Empírico (Calibrado em A01/D04 2022):** incorpora o deslocamento empírico observado no Edital nº 09/2023 (em D04 houve `0` PcD habilitados; em A01 o 1º PcD ficou em 52º geral com `378,86`, `36,56` pts abaixo do 1º geral, e o 2º PcD ficou `25,70` pts atrás do 1º PcD).

---

## 3. Cortes Projetados — 1º PcD vs. Top 7 Ampla (Abstenção 30%)

| Regime FCC | $\sigma_G$ / $\sigma_E$ | $\Delta S/\Delta A_E$ (Peso 2) | Discursiva P99,5 | **Corte 1º PcD Empírico ($w=1$ / $w=2$)** | **Corte 1º PcD Paridade ($w=1$ / $w=2$)** | **Corte Top 7 Ampla ($w=1$ / $w=2$)** |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Difícil (Espelho D04/22 — 30%)** | `3,37` / **`5,98`** | `+3,35` pts/q | `78,0` | **`277,20`** / `345,79` | **`288,95`** / `360,68` | `293,84` / `365,07` |
| **Médio (Técnico TI — 50%)** | `3,45` / **`5,99`** | `+3,34` pts/q | `79,9` | **`278,77`** / `349,57` | **`291,67`** / `365,92` | `296,12` / `370,83` |
| **Fácil (Teto Compr. — 20%)** | `3,25` / **`5,71`** | `+3,50` pts/q | `82,2` | **`280,27`** / `353,37` | **`290,53`** / `366,91` | `295,17` / `371,32` |

> **Leitura de alavancagem:** Com $\sigma_E \approx 5,98$, cada acerto adicional em Específicas rende **`+3,34` a `+3,50` pontos padronizados** (15% a mais que Gerais), e como você já está perto do teto em Gerais (`22–23/25`), **100% da margem real de ganho objetivo está nas Específicas (de 31,5 para 36–38/45) e no Estudo de Caso (de 60 para 74–78/100)**.

---

## 4. Probabilidades de Aprovação por Perfil (Monte Carlo — 100.000 realizações)

Média bayesiana ponderada pelos priors (`30%` Difícil, `50%` Médio, `20%` Fácil), abstenção de `30%`, peso discursivo $w=1,0$ (e sensibilidade $w=2,0$):

| Perfil (22 dias) | G / E / Disc (Teto $\le 82$) | Corrige Disc. PcD | CR PcD ($D \ge 50$) | **Top 3 PcD (Parid.)** | **1º PcD — Paridade ($w=1$)** | **1º PcD — Empírico ($w=1$)** | Top 7 Ampla ($w=1$) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **A — Baseline Hoje** | `22,5` / `31,5` / `60,0` | `100,0%` | `93,8%` | `44,2%` | **`18,3%`** (`10,2%` se $w=2$) | **`37,7%`** (`26,2%` se $w=2$) | `8,3%` |
| **B — Passivo / Marcar X** | `22,6` / `32,8` / `63,5` | `100,0%` | `98,5%` | `62,4%` | **`30,8%`** (`20,7%` se $w=2$) | **`53,3%`** (`42,2%` se $w=2$) | `18,5%` |
| **C — Anki + Pomodoro 50/10** | `23,0` / `35,2` / `69,5` | `100,0%` | `100,0%` | `89,1%` | **`59,9%`** (`50,9%` se $w=2$) | **`79,2%`** (`73,5%` se $w=2$) | `49,0%` |
| **D — Protocolo Ótimo (Meta)** | **`23,2` / `36,8` / `75,0`** | **`100,0%`** | **`100,0%`** | **`97,9%`** | **`79,6%`** (`77,1%` se $w=2$) | **`91,7%`** (`90,7%` se $w=2$) | **`77,3%`** |
| **E — Execução Máxima** | `23,6` / `38,5` / `78,0` | `100,0%` | `100,0%` | `99,8%` | **`91,2%`** (`90,8%` se $w=2$) | **`97,0%`** (`96,9%` se $w=2$) | `93,9%` |

![Probabilidades Monte Carlo V2 PcD](graficos/monte_carlo_probabilidades.svg)

---

## 5. Metas Exatas Realistas (Dentro do Teto Empírico de TI)

| Bloco | Nível Atual (26/12) | **Meta Realista 1º PcD (Perfil D)** | **Meta Blindada (Perfil E)** | Justificativa Empírica (D04/2022) |
| :--- | :---: | :---: | :---: | :--- |
| **Conhecimentos Gerais (25q)** | `22–23` | **`23 / 25`** (manter!) | `24 / 25` | Já está no topo ($Z_G > +2,4$); não gastar mais que 10% do tempo aqui. |
| **Conhecimentos Específicos (45q, Peso 2)** | `30–33` | **`36–37 / 45`** (`+4 a +5q`) | `38–39 / 45` | Com $\sigma_E \approx 6,0$, `+5` acertos valem **`+16,7` pts padronizados**. |
| **Discursiva — Estudo de Caso (0–100)** | `60,0` | **`74–76 / 100`** (`+14 a +16 pts`) | `78 / 100` | Equivale ao Top 4–6 de D04/2022 — realista e **abaixo do teto de 81–85**. |

![Fronteira Específicas vs Discursiva](graficos/metas_especificas_vs_discursiva.svg)

---

## 6. Retenção de Conhecimento em 22 Dias (Curva de Esquecimento & Métodos)

| Método de Estudo | Retenção em D22 (lote D0) | Retenção Média do Edital em D22 | Fator de Transferência FCC | Índice Efetivo de Prova |
| :--- | :---: | :---: | :---: | :---: |
| **Releitura Passiva** | `0,02%` | `11,4%` | `0,45` | **`5,1%`** |
| **Questões 'Marcar X' Isoladas** | `1,83%` | `24,6%` | `0,72` | **`17,7%`** |
| **Pomodoro 50/10 Isolado** | `4,70%` | `31,2%` | `0,78` | **`24,3%`** |
| **Anki SM-2 / FSRS (D+1,3,7,14,20)** | `97,1%` | `86,5%` | `0,84` | **`72,7%`** |
| **Protocolo Combinado Ótimo (22D)** | **`98,5%`** | **`90,1%`** | **`0,96`** | **`86,5%`** |

![Curva de Retenção dos Métodos](graficos/curva_retencao_metodos.svg)

> **Conclusão operacional:** Na cota PcD, você **já tem 100% de chance de ter sua discursiva corrigida** e **37,7% (empírico) / 18,3% (paridade) de chance de 1º lugar mesmo hoje**. Executando os 22 dias com o **Protocolo Combinado Ótimo** (saindo de 31,5 para **36–37/45** nas Específicas e de 60 para **74–76/100** no Estudo de Caso — totalmente dentro do teto real da FCC em TI), sua probabilidade de **cravar a vaga imediata (1º lugar PcD)** salta para **79,6% (conservador) a 91,7% (empírico)**, com **97,9% a 99,7% de Top 3 PcD**.
