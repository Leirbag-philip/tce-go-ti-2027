# TCE-GO TI 2027 — Ecossistema Completo de Preparação (22 Dias)

**Concurso:** TCE-GO (Edital nº 01/2026, retificado) — Técnico de Controle Externo – Especialidade: Tecnologia da Informação (Banca FCC)  
**Prova:** **17/01/2027** (manhã • 4h30 unificadas: 70 objetivas + 1 Estudo de Caso)  
**Estratégia:** Você já está em **22–23/25** em Conhecimentos Gerais (88–92%). Toda a energia de 22 dias vai para **Conhecimentos Específicos (Peso 2)** — sair de 30–33/45 para **39–41/45** — e **Estudo de Caso Discursivo** — sair de 60/100 para **86–92/100** (método *T-N-A-C / Anti-Marcar-X*).

---

## Como abrir cada ferramenta

| Pasta / Arquivo | O que é | Como usar |
|---|---|---|
| **`site_app/abrir_app.bat`** | **Site + App Instalável (PWA Offline)** com os 6 módulos integrados: Command Center & Calculadora FCC, Lab de Estudo de Caso (editor 30 linhas + Espelho FCC), Simulador de 55 Questões FCC, Flashcards SM-2, Mapas Mentais e Pomodoro 50/10 + Cronograma. | Dê **duplo clique** em `abrir_app.bat` (abre no navegador via servidor local e permite instalar como app no Chrome/Edge). Também funciona abrindo `site_app/index.html` diretamente! |
| **`anki/TCE_GO_TI_2027_Completo.apkg`** | Pacote **Anki** completo com **160 flashcards** (125 de Específicas em 11 sub-baralhos + 35 de Argumentação Discursiva). Também há versões separadas (`_Especificas.apkg`, `_Discursiva_EstudoDeCaso.apkg`) e backup `.tsv`. | No Anki Desktop ou AnkiDroid: **Arquivo → Importar** e selecione `.apkg`. |
| **`analise_matematica/RELATORIO_MATEMATICO_TCE_GO_TI.md`** | Estudo quantitativo completo em Monte Carlo (100.000 simulações) com a fórmula oficial da Nota Padronizada FCC, desvio padrão, retenção por método (Releitura, Questões, Pomodoro 25/5 vs 50/10, Anki SM-2, Protocolo Combinado), metas exatas e probabilidades de **Top 48** e **Top 10**. | Abra em qualquer leitor Markdown ou visualize os 3 gráficos SVG em `analise_matematica/graficos/` (também embutidos no app!). |
| **`discursivas/CADERNO_ESTUDOS_DE_CASO_TCE_GO.md`** | **12 Estudos de Caso Discursivos FCC** completos (enunciado, quesitos somando 100 pts, guia *Anti-Marcar-X*, espelho FCC 60/25/15 e resposta-modelo nota 95–100 de 25–30 linhas). | Leia o Método T-N-A-C na abertura e resolva 1 caso/dia no papel ou no Lab do App. |
| **`mapas_mentais/mapas_mentais.html`** | **8 Mapas Mentais interativos offline** (com busca instantânea e expandir/recolher) + versão Mermaid em `mapas_mentais.md`. | Dê duplo clique em `mapas_mentais.html`. |
| **`agenda/TCE_GO_22_Dias_Google_Agenda.ics`** | Cronograma completo de **27/12/2026 a 17/01/2027** pronto para importar no **Google Agenda** com alarmes de 15 min. | Abra `agenda/importar_google_agenda.html` para importar em 3 cliques ou adicionar eventos-chave individualmente. |
| **`dados/`** | Fonte única de verdade em JSON (`flashcards_tce_go.json`, `questoes_fcc.json`, `estudos_de_caso.json`). | Editável caso queira adicionar novos cards, questões ou casos e rodar `python site_app/build_webapp_data.py`. |

---

## Regra de Ouro dos 22 Dias
- **Blocos 50/10** (não 25/5) para TI profunda e Estudo de Caso — menor custo de troca de contexto.
- **Não abandone o Anki diário** (30–45 min/manhã) — é o que segura retenção acima de 85% até 17/01.
- **Escreva 12 Estudos de Caso completos** no cronômetro (65 min, 25–30 linhas) aplicando **Tese → Norma/Framework → Aplicação TCE-GO → Risco/Controle**.
