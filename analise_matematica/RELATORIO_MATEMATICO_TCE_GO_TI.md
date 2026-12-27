# Análise Matemática e Simulação Monte Carlo — TCE-GO TI (2026–2027)

**Concurso:** Tribunal de Contas do Estado de Goiás (TCE-GO) — Edital nº 01/2026 (retificado)  
**Cargo:** Técnico de Controle Externo – Especialidade: Tecnologia da Informação (Banca FCC)  
**Data da prova:** 17/01/2027 | **Horizonte:** 22 dias (base: 26/12/2026)  
**Motor computacional:** [modelo_matematico_tce_go.py](file:///C:/Users/harbt/.gemini/antigravity/scratch/TCE_GO/analise_matematica/modelo_matematico_tce_go.py) (`Python 3.15.2` stdlib puro, `seed = 42`)  
**Dados estruturados:** [resultados_simulacao.json](file:///C:/Users/harbt/.gemini/antigravity/scratch/TCE_GO/analise_matematica/resultados_simulacao.json)

---

## 1. Sumário Executivo

- **Escala da concorrência:** **5.222 inscritos** para **10 vagas imediatas** (**522,2 c/v**). Com abstenção FCC típica de **30%**, estimam-se **3.655 presentes** (sensibilidade em **25%: 3.916** e **35%: 3.394**). Apenas a **top 1,31%** da prova objetiva (até a **48ª posição** + empates na Ampla) terá o Estudo de Caso corrigido; as **10 vagas imediatas** equivalem ao **top 0,27%** dos presentes.
- **Alavanca #1 para entrar no Top 48 — Conhecimentos Específicos (Peso 2):** sob padronização FCC, cada acerto extra em Específicas vale **1,19× a 1,29×** um acerto em Gerais (média ponderada: **1,24×**), *não* 2,0× (porque $\sigma_E > \sigma_G$). Contudo, como o candidato já está próximo do teto em Gerais (**22–23/25**, folga de **2,5q**) e tem **13,5q de folga** em Específicas (**30–33/45**), o potencial de ganho bruto em $S_{\text{obj}}$ é **6,4× a 6,9× maior** em Específicas (**+43,3 a +49,0 pts** até o teto vs. **+6,2 a +7,6 pts** em Gerais).
- **Alavanca #1 para converter Top 48 em Top 10 — Estudo de Caso Discursivo (0–100):** dentro do Top 48, o desvio padrão de $S_{\text{obj}}$ colapsa de **25,3–26,8** para apenas **6,85–8,10 pts** (restrição de faixa), enquanto a discursiva permanece ampla ($\sigma_D \approx 10,6\text{–}11,9$). Mesmo com peso **1,0** (`Nota_Final = S_obj + 1,0 × Disc`), a discursiva responde por **68,3% a 70,4%** da soma das variâncias marginais no Top 48 (**82,9%–84,3%** com peso 1,5 e **89,6%–90,5%** com peso 2,0).
- **Salto real de probabilidade em 22 dias (média ponderada 25% Difícil / 50% Média / 25% Fácil):**
  - **Baseline atual** (22,5G / 31,5E / 60,0D): $P(\text{Top 48}) = \mathbf{12{,}35\%}$ | $P(\text{Top 10}) = \mathbf{0{,}02\%}$.
  - **Conservador 4h/dia** (Protocolo Ótimo, 4 estudos de caso): $P(\text{Top 48}) = \mathbf{47{,}66\%}$ | $P(\text{Top 10}) = \mathbf{4{,}93\%}$.
  - **Base recomendado 6h/dia** (Protocolo Ótimo, 8 estudos de caso): $P(\text{Top 48}) = \mathbf{62{,}87\%}$ | $P(\text{Top 10}) = \mathbf{21{,}40\%}$ ($P(10 \mid 48) = \mathbf{34{,}03\%}$).
  - **Intensivo 8h/dia** (Protocolo Ótimo, 12 estudos de caso): $P(\text{Top 48}) = \mathbf{74{,}50\%}$ | $P(\text{Top 10}) = \mathbf{40{,}63\%}$ ($P(10 \mid 48) = \mathbf{54{,}53\%}$).

> [!WARNING]
> **Nota metodológica sobre incerteza:** a FCC somente divulga a média ($\bar{A}$) e o desvio padrão ($\sigma$) reais **após a aplicação da prova**. Os resultados abaixo estimam distribuições plausíveis sob 3 regimes de dificuldade parametrizados e $N_{\text{coortes}} = 5.000$ coortes finitas por regime (total de $300.000$ candidatos simulados na população e $1.200.000$ realizações Monte Carlo para os 4 perfis). Não representam garantia determinística de corte.

---

## 2. Formulação Matemática

### 2.1 Padronização Oficial FCC (Item 9.4)

Para cada bloco $b \in \{G, E\}$ (Gerais: 25 questões, peso 1; Específicas: 45 questões, peso 2), a nota padronizada e a soma objetiva são:

$$NP_b(A_b) = \left(\frac{A_b - \mu_b}{\sigma_b}\right) \cdot 10 + 50, \qquad S_{\text{obj}}(A_G, A_E) = 1 \cdot NP_G + 2 \cdot NP_E$$

A habilitação objetiva exige $S_{\text{obj}} \ge 150$. Como $E[NP_G] = E[NP_E] = 50$, tem-se $E[S_{\text{obj}}] = 150$ e:

$$\operatorname{Var}(S_{\text{obj}}) = \sigma_{NP_G}^2 + 4\sigma_{NP_E}^2 + 4\rho_{NP}\sigma_{NP_G}\sigma_{NP_E} = 500 + 400\rho_{NP}$$

Para $\rho_{NP} \in [0{,}35;\, 0{,}55]$, $\sigma(S_{\text{obj}})$ situa-se entre $\mathbf{25{,}3}$ e $\mathbf{26{,}8}$ pontos, eliminando aproximadamente **50%** dos presentes já no corte mínimo de 150 pontos.

Na classificação final, exige-se $D \ge 50$ (escala 0–100) e adota-se como modelo principal transparente peso unitário para a discursiva, com análise de sensibilidade para $w \in \{1{,}0;\, 1{,}5;\, 2{,}0\}$:

$$\text{Nota\_Final}_w = S_{\text{obj}} + w \cdot D, \qquad w \in \{1{,}0;\, 1{,}5;\, 2{,}0\}$$

### 2.2 Geração Correlacionada via Decomposição de Cholesky 2D

Para cada regime de dificuldade, geram-se $N = 100.000$ candidatos com variáveis normais padrão independentes $\varepsilon_1, \varepsilon_2 \sim \mathcal{N}(0, 1)$:

$$\begin{bmatrix} Z_G \\ Z_E \end{bmatrix} = \begin{bmatrix} 1 & 0 \\ \rho_{GE} & \sqrt{1 - \rho_{GE}^2} \end{bmatrix} \begin{bmatrix} \varepsilon_1 \\ \varepsilon_2 \end{bmatrix}$$

$$A_G = \operatorname{clip}\!\left(\operatorname{round}(\mu_G + \sigma_G Z_G),\, 0,\, 25\right), \qquad A_E = \operatorname{clip}\!\left(\operatorname{round}(\mu_E + \sigma_E Z_E),\, 0,\, 45\right)$$

A nota discursiva populacional correlacionada ao escore objetivo padronizado $Z(S_{\text{obj}})$ é modelada como:

$$D = \operatorname{clip}\!\left(\mu_{D,\text{pop}} + \beta_Z \cdot Z(S_{\text{obj}}) + \eta,\, 0,\, 100\right), \qquad \eta \sim \mathcal{N}\!\left(0,\, \sigma_{D,\text{pop}}^2 - \beta_Z^2\right)$$

Em seguida, padroniza-se $NP_G$ e $NP_E$ usando exatamente a média e o desvio empíricos dos $100.000$ registros truncados (garantindo $\overline{NP} = 50{,}00$ e $s_{NP} = 10{,}00$ exatos). Para modelar a variância finita de uma prova com $N_{\text{pres}} \in \{3.394;\, 3.655;\, 3.916\}$, extraem-se **coortes finitas exatas** ($N_{\text{coortes}} = 5.000$ em 30% de abstenção; $2.000$ em 25% e 35%) via amostragem binomial exata da cauda superior ($p_{\text{tail}} = 0{,}06$).

### 2.3 Sensibilidade Marginal Exata

Derivando $S_{\text{obj}}$ em relação aos acertos brutos $A_G$ e $A_E$:

$$\frac{\partial S_{\text{obj}}}{\partial A_G} = \frac{10}{\sigma_G}, \qquad \frac{\partial S_{\text{obj}}}{\partial A_E} = \frac{20}{\sigma_E}, \qquad \mathcal{R}_{E/G} = \frac{\partial S_{\text{obj}} / \partial A_E}{\partial S_{\text{obj}} / \partial A_G} = 2\,\frac{\sigma_G}{\sigma_E}$$

Esse resultado desfaz um equívoco comum: **Peso 2 não significa 1 questão Específica = 2 questões Gerais**. Como Específicas possui 45 itens contra 25 em Gerais, sua dispersão bruta $\sigma_E$ é maior, atenuando a razão para **1,19–1,29**. Ainda assim, somando o ganho marginal superior com a folga disponível (13,5q vs. 2,5q), Específicas domina totalmente o retorno sobre estudo para a prova objetiva.

### 2.4 Curvas de Retenção (Ebbinghaus, SM-2 e FSRS)

- **Releitura Passiva:** $R(t) = e^{-t / 2{,}5}$ ($S_0 = 2{,}5$ dias).
- **Questões "Marcar X" isoladas (Testing Effect):** $R(t) = e^{-t / 5{,}5}$ ($S_0 = 5{,}5$ dias).
- **Pomodoro 50/10 isolado:** $S_0 = 7{,}2$ dias com uma revisão leve em D10 ($\times 1{,}45$).
- **Anki SM-2 / FSRS (revisões em D+1, D+3, D+7, D+14, D+20):**

$$S_k = S_0 \cdot 2{,}1^k, \qquad R(t) = \exp\!\left(-\frac{t - t_{\text{últ}}}{S_k}\right), \qquad S_0 = 2{,}5\text{ d}$$

  *(Referência comparativa alternativa pela lei de potência do FSRS: $R_{\text{FSRS}}(t, S) = \left(1 + \frac{19}{81}\frac{t}{S}\right)^{-0{,}5}$, que em D22 após $S_5 = 102{,}103\text{ d}$ resulta em $99{,}77\%$).*
- **Protocolo Combinado Ótimo (22D):** Anki SM-2 + Blocos 50/10 + Interleaving Peso 2 + Caderno de Erros + Estudos de Caso, modelado com $S_0 = 3{,}2$ dias, fator $2{,}25$ nas mesmas revisões e **teto realista de $98{,}5\%$** (ruído de prova/questões inéditas).

Além da retenção de um lote aprendido em D0 avaliado em D22 ($R_{D0}(22)$), calcula-se a **retenção média do edital** ($\bar{R}_{\text{edital}}$) considerando tópicos introduzidos uniformemente entre D0 e D21 e o **Índice Efetivo de Prova** ($\bar{R}_{\text{edital}} \cdot \phi_{\text{transf}}$), onde $\phi_{\text{transf}}$ parametriza a transferência para itens inéditos FCC.

### 2.5 Função de Fadiga Cognitiva e Eficiência Pomodoro

Para cada minuto de estudo profundo em TI $\tau$ dentro de um bloco de trabalho $W$ com pausa $B$ e tempo acumulado de trabalho líquido $M$:

$$\eta(\tau, M) = \bigl(1 - f_{\text{ag}}(\tau)\bigr) \cdot \underbrace{\left(1 - e^{-\tau / \tau_r}\right)}_{\text{rampa de flow}} \cdot \underbrace{e^{-\alpha_c M}}_{\text{deriva crônica}}$$

onde a fadiga aguda evolui com taxa $\alpha_f = 0{,}0028/\text{min}$ até o piso $f_{\min} = 0{,}30$ (sobra residual mínima de 30%), com $\tau_r = 4{,}0\text{ min}$, $\alpha_c = 0{,}00055/\text{min}$ e recuperação em pausa $1 - e^{-B / \tau_{\text{rec}}}$ ($\tau_{\text{rec}} = 6{,}5\text{ min}$: pausa de 5 min recupera **53,7%**, pausa de 10 min recupera **78,5%**).

### 2.6 Curvas Assintóticas de Aprendizagem (Objetiva e Discursiva)

Para $k$ Estudos de Caso praticados com correção por rubrica e reescrita:

$$D(k) = D_{\max} - (D_{\max} - 60)\,e^{-\lambda k}, \qquad D_{\max} = 92{,}0,\quad \lambda = 0{,}16$$

Com alocação ótima do tempo líquido efetivo (50/10) em **15% Gerais / 55% Específicas / 30% Discursiva**:

$$\mu_G(H_G) = 24{,}5 - (24{,}5 - 22{,}5)\,e^{-0{,}045 H_G}, \qquad \mu_E(H_E) = 42{,}5 - (42{,}5 - 31{,}5)\,e^{-0{,}011 H_E}$$

### 2.7 Probabilidade Composta Monte Carlo e Regra de Bayes

Em $N_{\text{MC}} = 100.000$ realizações por perfil e regime, sorteia-se o desempenho do candidato $(A_G, A_E, D)$ e pareia-se aleatoriamente a uma das $5.000$ coortes finitas ($C_{48}^{(j)}, C_{10,w}^{(j)}$):

$$P(\text{Top } 10) = P(\text{Top } 48) \cdot P(\text{Top } 10 \mid \text{Top } 48)$$

$$P(\text{Top } 10 \mid \text{Top } 48) = P(D \ge 50 \mid \text{Top } 48) \cdot P(\text{Nota\_Final}_w \ge C_{10,w} \mid \text{Top } 48,\, D \ge 50)$$

A identidade foi validada numericamente em todos os 12 cenários (`perfil × regime`) com erro $< 10^{-4}$.

---

## 3. Resultados da Simulação Populacional FCC ($N = 100.000$ / regime)

### 3.1 Parâmetros Realizados e Sensibilidade Marginal

| Regime (Prior) | $\mu_G \pm \sigma_G$ | $\mu_E \pm \sigma_E$ | $\rho_{GE}$ real | $\overline{NP} \pm s_{NP}$ | $\sigma(S_{\text{obj}})$ | $\partial S/\partial A_G$ | $\partial S/\partial A_E$ | **1q E = ? q G** | Pot. Teto G ($S_{\text{obj}}$) | Pot. Teto E ($S_{\text{obj}}$) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **Difícil (25%)** | 13,505 ± 4,008 | 20,512 ± 6,232 | 0,5506 | 50,00 ± 10,00 | 26,837 | 2,4948 | 3,2093 | **1,2864** | +6,24 | **+43,33** |
| **Média (50%)** | 15,498 ± 3,708 | 24,017 ± 6,009 | 0,4454 | 50,00 ± 10,00 | 26,042 | 2,6967 | 3,3281 | **1,2341** | +6,74 | **+44,93** |
| **Fácil (25%)** | 17,460 ± 3,276 | 27,955 ± 5,509 | 0,3492 | 50,00 ± 10,00 | 25,292 | 3,0526 | 3,6307 | **1,1894** | +7,63 | **+49,01** |
| **Média Pond.** | — | — | — | — | — | **2,7352** | **3,3740** | **1,2360** | — | — |

**Dominância da Discursiva dentro do Top 48 (restrição de faixa):**

| Regime | $\rho(S_{\text{obj}}, D)$ pop. | $\rho(S_{\text{obj}}, D)$ Top 48 | $\sigma(S_{\text{obj}})$ Top 48 | $D$ no Top 48 ($\mu \pm \sigma$) | Elim. $D<50$ | Fração Var. Disc ($w=1{,}0$) | Fração Var. Disc ($w=1{,}5$) | Fração Var. Disc ($w=2{,}0$) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Difícil | 0,4287 | 0,1094 | 8,10 | 75,27 ± 11,90 | 1,75% | **68,34%** | 82,92% | 89,62% |
| Média | 0,4226 | 0,1451 | 7,70 | 76,80 ± 11,57 | 1,52% | **69,28%** | 83,53% | 90,02% |
| Fácil | 0,4156 | 0,1383 | 6,85 | 78,52 ± 10,56 | 0,69% | **70,39%** | 84,25% | 90,48% |

### 3.2 Cortes Projetados — Top 48 e Top 10 (Sensibilidade à Abstenção e Peso da Discursiva)

| Regime | Abstenção (Presentes) | Corte Top 48 $S_{\text{obj}}$ (IP 95% coortes) | Acertos médios no corte 48 (G / E) | Corte Top 10 NF ($w=1{,}0$) | Corte Top 10 NF ($w=1{,}5$) | Corte Top 10 NF ($w=2{,}0$) |
|---|---:|---:|---:|---:|---:|---:|
| **Difícil** | 25% (3.916) | 210,50 [207,71–213,42] | 20,72 / 33,75 | 307,08 | 349,47 | 392,11 |
| **Difícil** | **30% (3.655)** | **209,76 [207,00–212,70]** | **20,64 / 33,59** | **306,34** | **348,69** | **391,23** |
| **Difícil** | 35% (3.394) | 208,90 [206,28–211,99] | 20,58 / 33,36 | 305,49 | 347,87 | 390,33 |
| **Média** | 25% (3.916) | 208,46 [205,98–211,37] | 21,71 / 36,55 | 305,95 | 348,95 | 392,04 |
| **Média** | **30% (3.655)** | **207,73 [204,72–210,11]** | **21,64 / 36,38** | **305,06** | **347,98** | **391,00** |
| **Média** | 35% (3.394) | 206,96 [204,09–209,48] | 21,47 / 36,30 | 304,36 | 347,27 | 390,28 |
| **Fácil** | 25% (3.916) | 206,71 [203,96–209,49] | 22,40 / 39,42 | 304,47 | 348,00 | 391,71 |
| **Fácil** | **30% (3.655)** | **206,04 [203,38–209,33]** | **22,36 / 39,27** | **303,80** | **347,20** | **390,85** |
| **Fácil** | 35% (3.394) | 205,26 [202,64–207,59] | 22,29 / 39,12 | 303,14 | 346,51 | 390,09 |

*Interpretação da abstenção:* oscilar ±5 pontos percentuais na abstenção (25% vs. 35%) desloca o corte do Top 48 em cerca de **±0,8 ponto de $S_{\text{obj}}$** (~0,25 questão Específica) e o Top 10 em **±0,7–0,8 ponto de Nota Final** — um efeito real, mas muito menor que a incerteza sobre o regime de dificuldade da prova. Note também por que o corte Top 10 ($303{,}8\text{–}306{,}3$) parece alto frente ao corte Top 48 ($206{,}0\text{–}209{,}8$): os 48 finalistas formam uma cauda superior truncada cuja média de $S_{\text{obj}}$ está ~9–10 pts acima do 48º colocado.

---

## 4. Modelagem dos 5 Métodos de Estudo e Eficiência Pomodoro

![Curva de retenção de memória por método em 22 dias](graficos/curva_retencao_metodos.svg)

### 4.1 Retenção do Lote D0 e Média do Edital (22 Dias)

| Método | Fórmula / Estabilidade | D1 | D7 | D14 | **D22 (lote D0)** | Média Edital (D0–D21) | Fator Transf. FCC | Índice Efetivo |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| 1. Releitura Passiva | $e^{-t/2{,}5}$ | 67,0% | 6,1% | 0,4% | **0,02%** | 9,2% | 0,45 | 0,0416 |
| 2. Questões "Marcar X" isoladas | $e^{-t/5{,}5}$ | 83,4% | 28,0% | 7,8% | **1,83%** | 22,4% | 0,72 | 0,1611 |
| 3. Pomodoro 50/10 isolado | $S_0=7{,}2$; rev. D10 ($\times 1{,}45$) | 87,0% | 37,8% | 68,2% | **31,68%** | 57,2% | 0,78 | 0,4462 |
| 4. Anki SM-2 / FSRS | $S_k=2{,}5\cdot 2{,}1^k$ ($S_5=102{,}1\text{ d}$) | 67,0%* | 69,6%* | 73,9%* | **98,06%** | 91,7% | 0,84 | 0,7706 |
| 5. **Protocolo Combinado Ótimo** | $S_k=3{,}2\cdot 2{,}25^k$ ($S_5=184{,}5\text{ d}$), teto 98,5% | 73,2%* | 78,1%* | 82,5%* | **98,50%** | **94,1%** | **0,96** | **0,9031** |

*\* Valores pré-revisão imediata nos dias D+1, D+7 e D+14. Nas demais datas intermediárias: em Anki SM-2, D3 pré = 68,3% e D20 pré = 88,4%; no Protocolo Ótimo, D3 pré = 75,8% e D20 pré = 93,0%.*

### 4.2 Fadiga Cognitiva — Contínuo vs. Pomodoro 25/5 vs. Pomodoro 50/10

| Carga Diária | Regime | Min. Líquidos | Ciclos | Min. Efetivos Eq. | Horas Efetivas Eq. | Efic. / Parede | **Efic. / Min. Líquido** |
|---:|---|---:|---:|---:|---:|---:|---:|
| **4h** (240 min) | Contínuo (sem pausa) | 240 | 1 | 178,94 | 2,982 | 74,56% | 74,56% |
| **4h** (240 min) | Pomodoro 25/5 | 200 | 8 | 150,13 | 2,502 | 62,56% | 75,07% |
| **4h** (240 min) | **Pomodoro 50/10** | 200 | 4 | **162,63** | **2,710** | 67,76% | **81,31%** |
| **6h** (360 min) | Contínuo (sem pausa) | 360 | 1 | 240,43 | 4,007 | 66,78% | 66,78% |
| **6h** (360 min) | Pomodoro 25/5 | 300 | 12 | 218,61 | 3,644 | 60,73% | 72,87% |
| **6h** (360 min) | **Pomodoro 50/10** | 300 | 6 | **236,91** | **3,948** | 65,81% | **78,97%** |
| **8h** (480 min) | Contínuo (sem pausa) | 480 | 1 | 289,71 | 4,829 | 60,36% | 60,36% |
| **8h** (480 min) | Pomodoro 25/5 | 400 | 16 | 283,43 | 4,724 | 59,05% | 70,86% |
| **8h** (480 min) | **Pomodoro 50/10** | 400 | 8 | **307,21** | **5,120** | **64,00%** | **76,80%** |

O **50/10 supera estritamente o 25/5 em +8,3% a +8,4% de foco efetivo por minuto líquido** em todas as cargas diárias (em 6h/dia, equivale a **+18,3 min eq./dia = +6,7 horas eq. em 22 dias**). Contra o estudo contínuo sem pausas, a eficiência por minuto líquido é **+18,3% superior em 6h/dia** e **+27,2% superior em 8h/dia** — inclusive gerando **mais volume efetivo absoluto** em 8h/dia (**307,2 vs. 289,7 min eq.**), além de ser fisiologicamente sustentável por 22 dias seguidos. (O 25/5 permanece útil apenas para revisões mecânicas de *flashcards* Anki.)

### 4.3 Evolução Discursiva — $D(k) = 92 - 32\,e^{-0{,}16 k}$

| Estudos de Caso ($k$) | 0 (Baseline) | 2 | 4 (4h/dia) | 6 | 8 (6h/dia) | 10 | 12 (8h/dia) | 16 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **Nota esperada $D(k)$** | **60,00** | 68,76 | **75,13** | 79,75 | **83,10** | 85,54 | **87,31** | 89,53 |

---

## 5. Probabilidades Monte Carlo dos 4 Perfis ($N = 100.000$ / perfil × regime)

![Probabilidades Monte Carlo por perfil](graficos/monte_carlo_probabilidades.svg)

### 5.1 Resultados Ponderados (25% Difícil / 50% Média / 25% Fácil, Abstenção 30%, $w = 1{,}0$)

| Perfil | $H_{\text{eff}}$ (22D) | $\mu_G / \mu_E / \mu_{\text{Disc}}$ | $S_{\text{obj}}$ médio | NF ($w=1$) média | $P(\ge 150)$ | **$P(\text{Top 48})$** | **$P(\text{Top 10} \mid \text{Top 48})$** | **$P(\text{Top 10})$** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **Baseline Atual** | 0,0 h | 22,50 / 31,50 / 60,0 | 193,37 | 253,36 | 99,98% | **12,35%** | **0,17%** | **0,02%** |
| **Conservador 4h/dia** | 59,6 h | 23,16 / 34,83 / 75,1 | 206,44 | 281,57 | 100,00% | **47,66%** | **10,35%** | **4,93%** |
| **Base Rec. 6h/dia ★** | 86,9 h | 23,39 / 36,00 / 83,1 | 210,94 | 294,05 | 100,00% | **62,87%** | **34,03%** | **21,40%** |
| **Intensivo 8h/dia** | 112,6 h | 23,57 / 36,94 / 87,3 | 214,61 | 301,88 | 100,00% | **74,50%** | **54,53%** | **40,63%** |

### 5.2 Abertura por Regime e Sensibilidade ao Peso da Discursiva

| Perfil | Difícil: $P(48)$ / $P(10)$ | Média: $P(48)$ / $P(10)$ | Fácil: $P(48)$ / $P(10)$ | Pond. $P(10)$ ($w=1{,}0$) | Pond. $P(10)$ ($w=1{,}5$) | Pond. $P(10)$ ($w=2{,}0$) |
|---|---:|---:|---:|---:|---:|---:|
| Baseline Atual | 40,56% / 0,08% | 4,39% / 0,00% | 0,07% / 0,00% | 0,02% | 0,02% | 0,02% |
| Conservador 4h/dia | 91,89% / 15,73% | 46,38% / 1,96% | 6,01% / 0,09% | 4,93% | 4,35% | 4,11% |
| **Base Rec. 6h/dia ★** | **98,01% / 54,49%** | **69,13% / 14,85%** | **15,21% / 1,39%** | **21,40%** | **21,61%** | **21,58%** |
| Intensivo 8h/dia | 99,59% / 81,94% | 84,96% / 37,33% | 28,49% / 5,91% | 40,63% | 42,50% | 43,29% |

*Observação sutil e importante:* no perfil **Intensivo 8h/dia** ($\mu_{\text{Disc}} = 87{,}3$), aumentar o peso da discursiva de 1,0 para 2,0 **eleva** $P(\text{Top 10})$ de **40,63%** para **43,29%**. Já no perfil **Conservador 4h/dia** ($\mu_{\text{Disc}} = 75{,}1$, abaixo da média do Top 10), aumentar o peso **reduz** a chance de 4,93% para 4,11%.

---

## 6. Metas Exatas de Acertos (50%, 75% e 90%)

![Mapa de calor Específicas vs Discursiva para Top 10](graficos/metas_especificas_vs_discursiva.svg)

### 6.1 Metas para **Top 48** (Correção da Discursiva — Média Ponderada 25/50/25)

| Gerais ($A_G$) | Meta **50%** $P(\text{Top 48})$ | Meta **75%** $P(\text{Top 48})$ | Meta **90%** $P(\text{Top 48})$ |
|---:|---|---|---|
| **22 / 25** | 36/45 (50,5%) | 38/45 (75,0%) | 40/45 (97,9%) |
| **23 / 25** | **36/45 (73,8%)** | **37/45 (75,0%)** | **39/45 (96,0%)** |
| **24 / 25** | 35/45 (71,6%) | 36/45 (75,0%) | 38/45 (92,7%) |

*Por regime com $A_G = 23$:* **Difícil** exige **32E** (50%) / **33E** (75% e 90%); **Média** exige **36E** (97,6%); **Fácil** exige **39E** (84,0%) / **40E** (100,0%).

### 6.2 Discursiva Mínima para **Top 10** (Média Ponderada, $w = 1{,}0$)

| Específicas ($A_E / 45$) | $A_G = 23$: 50% / 75% / 90% | $A_G = 24$: 50% / 75% / 90% |
|---:|---|---|
| **35** | — / — / — | 96 / — / — |
| **36** | 95 / — / — | 93 / — / — |
| **37** | 92 / — / — | 89 / 100 / — |
| **38** | **89 / 98 / —** | 86 / 93 / 100 |
| **39** | **85 / 93 / 99** | **83 / 90 / 95** |
| **40** | **82 / 89 / 95** | **79 / 86 / 92** |
| **41** | 79 / 86 / 91 | 76 / 83 / 88 |
| **42** | 75 / 82 / 87 | 73 / 79 / 84 |

*Tríplices de menor custo ponderado no otimizador (`Gerais = 23`):* **50%:** `(23G, 36E, 95D)` | **75%:** `(23G, 39E, 93D)` | **90%:** `(23G, 40E, 95D)`.

### 6.3 Matriz Exata $P(\text{Top 10})$ Ponderada ($A_G = 23$, $w = 1{,}0$)

| Disc \ $A_E$ | 34 | 35 | 36 | 37 | 38 | 39 | 40 | 41 | 42 | 43 |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **95** | 23,6% | 30,3% | 50,9% | 66,2% | 73,0% | 81,5% | 93,3% | 99,0% | 99,9% | 100,0% |
| **90** | 13,6% | 22,2% | 28,5% | 41,7% | 58,6% | 70,9% | 78,1% | 88,1% | 97,5% | 99,7% |
| **85** | 2,7% | 9,2% | 17,7% | 24,9% | 33,9% | 51,1% | 66,1% | 74,7% | 85,0% | 95,3% |
| **80** | 0,1% | 0,8% | 5,6% | 13,2% | 21,9% | 28,3% | 41,7% | 58,4% | 71,3% | 79,7% |
| **75** | 0,0% | 0,0% | 0,2% | 2,1% | 8,2% | 16,6% | 24,4% | 33,9% | 51,1% | 66,2% |
| **70** | 0,0% | 0,0% | 0,0% | 0,1% | 0,7% | 4,8% | 11,3% | 21,4% | 28,2% | 41,6% |
| **65** | 0,0% | 0,0% | 0,0% | 0,0% | 0,0% | 0,2% | 1,7% | 7,3% | 16,0% | 24,2% |
| **60** | 0,0% | 0,0% | 0,0% | 0,0% | 0,0% | 0,0% | 0,1% | 0,7% | 4,1% | 10,6% |

*(Colunas 30–33 e linha 55 omitidas aqui por serem ≈ 0%, disponíveis integralmente em [resultados_simulacao.json](file:///C:/Users/harbt/.gemini/antigravity/scratch/TCE_GO/analise_matematica/resultados_simulacao.json) e plotadas em [metas_especificas_vs_discursiva.svg](file:///C:/Users/harbt/.gemini/antigravity/scratch/TCE_GO/analise_matematica/graficos/metas_especificas_vs_discursiva.svg).)*

---

## 7. Comparativo Histórico TCE-GO (TI): 2022 vs. 2024 vs. 2026–2027

| Edição | Banca | Cargo | Vagas | Inscritos | c/v | Presentes est. (30% abst.) | Escala / Resultado Verificado |
|---|---|---|---:|---:|---:|---:|---|
| **2022** | FCC | Analista TI | 5 | 288 | 57,60 | ~202 | Mesma fórmula `NP = ((A-X)/σ)*10+50`, corte mín. 150. *(Estimativa teórica ilustrativa Top 5 com $\rho=0{,}45$: ~202,2 — nota oficial não constante da base.)* |
| **2024** | FGV | Analista TI | 4 | 389 | 97,25 | ~272 | Apenas **5 aprovados** no resultado final (**1º: 74,4 pts**; **último listado: 59,6 pts**). Escala FGV não comparável diretamente em pontos brutos à FCC. |
| **2026–2027** | **FCC** | **Técnico TI** | **10** | **5.222** | **522,20** | **~3.655** | **9,07× mais c/v que 2022** e **5,37× que 2024**. Fórmula FCC + Estudo de Caso 0–100 (mín. 50), 48 discursivas Ampla (+12 Negros + PcD). |

---

## 8. Limitações e Incerteza do Modelo

1. **Parâmetros populacionais desconhecidos ex ante:** a média ($\mu_G, \mu_E$), o desvio ($\sigma_G, \sigma_E$), a correlação ($\rho_{GE}$) e o nível discursivo real da elite só serão conhecidos após a prova de 17/01/2027. A média ponderada 25/50/25 atenua, mas não elimina, risco de especificação de regime (especialmente se a prova vier com forte bimodalidade de candidatos muito preparados).
2. **Peso exato da discursiva na soma final:** se a banca adotar normalização ou fator diferente de 1,0, os cortes de Nota Final mudam conforme a tabela de sensibilidade ($w = 1{,}0;\, 1{,}5;\, 2{,}0$).
3. **Curvas de aprendizagem paramétricas:** os parâmetros $\gamma_G, \gamma_E, \lambda, D_{\max}$ e $\phi_{\text{transf}}$ expressam hipóteses realistas de retornos decrescentes; execução real sem correção rigorosa por rubrica ou sem revisões Anki em dia desloca os ganhos para baixo.
4. **Cotas e lista de espera:** a modelagem avalia exclusivamente as **10 vagas imediatas da Ampla Concorrência**. Nomeações adicionais em cadastro de reserva (histórico comum em tribunais de contas dentro do prazo de validade) elevam a probabilidade efetiva de nomeação para candidatos que atinjam o **Top 48**.
5. **Reprodutibilidade:** qualquer pessoa pode auditar integralmente os cálculos executando `python -X utf8 modelo_matematico_tce_go.py` (`seed = 42`, ~14–25 segundos em Python 3 stdlib).
