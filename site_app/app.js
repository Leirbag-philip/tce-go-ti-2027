(function () {
  'use strict';
  const DATA = window.TCE_GO_DATA;
  if (!DATA) {
    alert('Erro: data/bundle_data.js não carregado.');
    return;
  }

  // ---------- Storage Helpers ----------
  const STORE_KEY = 'tce_go_ti_2027_state_v1';
  const defaultState = {
    casos: {},        // { 'caso-01': { text, checked: [], nota, savedAt } }
    quiz: {},         // { 'q-001': { choice, correct } }
    erros: [],        // ['q-001', ...]
    sm2: {},          // { 'fc-001': { ivl, ease, reps, due } }
    fcToday: { date: '', count: 0 },
    checklist: {},    // { '2026-12-27': true }
    pomoCount: { date: '', count: 0 }
  };

  function loadState() {
    try {
      const raw = localStorage.getItem(STORE_KEY);
      return raw ? Object.assign({}, defaultState, JSON.parse(raw)) : JSON.parse(JSON.stringify(defaultState));
    } catch {
      return JSON.parse(JSON.stringify(defaultState));
    }
  }
  const state = loadState();
  function saveState() {
    try { localStorage.setItem(STORE_KEY, JSON.stringify(state)); } catch {}
    refreshDashboardKPIs();
  }

  function todayStr() {
    const d = new Date();
    return `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, '0')}-${String(d.getDate()).padStart(2, '0')}`;
  }

  function esc(str) {
    return String(str ?? '')
      .replace(/&/g, '&amp;').replace(/</g, '&lt;')
      .replace(/>/g, '&gt;').replace(/"/g, '&quot;');
  }

  // ---------- PWA Registration & Install ----------
  if ('serviceWorker' in navigator && location.protocol.startsWith('http')) {
    navigator.serviceWorker.register('./sw.js').catch(() => {});
  }
  let deferredPrompt = null;
  const installBtn = document.getElementById('install-pwa-btn');
  window.addEventListener('beforeinstallprompt', (e) => {
    e.preventDefault();
    deferredPrompt = e;
    if (installBtn) installBtn.style.display = 'inline-flex';
  });
  if (installBtn) {
    installBtn.addEventListener('click', async () => {
      if (!deferredPrompt) return;
      deferredPrompt.prompt();
      await deferredPrompt.userChoice;
      deferredPrompt = null;
      installBtn.style.display = 'none';
    });
  }

  // ---------- Navigation ----------
  document.querySelectorAll('.nav-btn').forEach((btn) => {
    btn.addEventListener('click', () => {
      document.querySelectorAll('.nav-btn').forEach((b) => b.classList.remove('active'));
      document.querySelectorAll('.tab-panel').forEach((p) => p.classList.remove('active'));
      btn.classList.add('active');
      document.getElementById('tab-' + btn.dataset.tab).classList.add('active');
    });
  });

  // ---------- Countdown to 17/01/2027 08:00 BRT (-03:00) ----------
  const examTarget = new Date('2027-01-17T08:00:00-03:00').getTime();
  function tickCountdown() {
    const diff = Math.max(0, examTarget - Date.now());
    const d = Math.floor(diff / 86400000);
    const h = Math.floor((diff % 86400000) / 3600000);
    const m = Math.floor((diff % 3600000) / 60000);
    const s = Math.floor((diff % 60000) / 1000);
    const el = document.getElementById('countdown');
    if (el) el.textContent = `${d}d ${String(h).padStart(2, '0')}:${String(m).padStart(2, '0')}:${String(s).padStart(2, '0')}`;
  }
  tickCountdown();
  setInterval(tickCountdown, 1000);

  // ---------- TAB 1: DASHBOARD & FCC SIMULATOR ----------
  function normalCdf(z) {
    const sign = z < 0 ? -1 : 1;
    const x = Math.abs(z) / Math.SQRT2;
    const t = 1 / (1 + 0.3275911 * x);
    const a1 = 0.254829592, a2 = -0.284496736, a3 = 1.421413741, a4 = -1.453152027, a5 = 1.061405429;
    const erf = 1 - (((((a5 * t + a4) * t) + a3) * t + a2) * t + a1) * t * Math.exp(-x * x);
    return 0.5 * (1 + sign * erf);
  }

  function updateSimulator() {
    const regKey = document.getElementById('sim-regime').value;
    const r = DATA.regimes[regKey];
    const ag = Number(document.getElementById('sim-ag').value);
    const ae = Number(document.getElementById('sim-ae').value);
    const disc = Number(document.getElementById('sim-d').value);

    document.getElementById('sim-ag-val').textContent = `${ag} / 25`;
    document.getElementById('sim-ae-val').textContent = `${ae} / 45`;
    document.getElementById('sim-d-val').textContent = `${disc} / 100`;

    const npG = ((ag - r.mean_G) / r.sigma_G) * 10 + 50;
    const npE = ((ae - r.mean_E) / r.sigma_E) * 10 + 50;
    const sObj = npG + 2 * npE;
    const nf = sObj + disc;

    const zObj = (sObj - 150) / r.sigma_S_obj;
    const pctTop = Math.max(0.01, (1 - normalCdf(zObj)) * 100);
    const estPos = Math.max(1, Math.round((pctTop / 100) * r.presentes));

    document.getElementById('sim-sobj').textContent = sObj.toFixed(1);
    document.getElementById('sim-pos-obj').textContent = `~${estPos}º / ${r.presentes} (Corte T48: ${r.corte_top48.toFixed(1)})`;
    document.getElementById('sim-nf').textContent = nf.toFixed(1);
    document.getElementById('sim-corte10').textContent = `Corte Top 10: ${r.corte_top10_w1.toFixed(1)}`;

    const stEl = document.getElementById('sim-status');
    const mgEl = document.getElementById('sim-marg');
    if (sObj < 150) {
      stEl.textContent = 'Eliminado Obj.';
      stEl.style.color = 'var(--red)';
      mgEl.textContent = 'S_obj < 150';
    } else if (disc < 50) {
      stEl.textContent = 'Eliminado Disc.';
      stEl.style.color = 'var(--red)';
      mgEl.textContent = 'Discursiva < 50';
    } else if (sObj < r.corte_top48) {
      stEl.textContent = 'Fora do Top 48';
      stEl.style.color = 'var(--amber)';
      mgEl.textContent = `Faltam ${(r.corte_top48 - sObj).toFixed(1)} pts Obj.`;
    } else if (nf >= r.corte_top10_w1) {
      stEl.textContent = 'ZONA TOP 10 ★';
      stEl.style.color = 'var(--green)';
      mgEl.textContent = `+${(nf - r.corte_top10_w1).toFixed(1)} pts acima T10`;
    } else {
      stEl.textContent = 'No Top 48 (CR)';
      stEl.style.color = 'var(--sky)';
      mgEl.textContent = `Faltam ${(r.corte_top10_w1 - nf).toFixed(1)} pts p/ T10`;
    }

    document.getElementById('sim-sensibilidade').innerHTML =
      `Sensibilidade neste regime (<strong>${esc(r.nome)}</strong>): +1 acerto em <strong>Gerais</strong> = +${r.dS_dAG.toFixed(2)} pts padronizados | ` +
      `+1 acerto em <strong>Específicas (Peso 2)</strong> = +${r.dS_dAE.toFixed(2)} pts (<strong>${r.razao_E_G.toFixed(2)}×</strong> mais valioso) | ` +
      `NP_G = ${npG.toFixed(1)} • NP_E = ${npE.toFixed(1)}.`;
  }

  ['sim-regime', 'sim-ag', 'sim-ae', 'sim-d'].forEach((id) => {
    document.getElementById(id).addEventListener('input', updateSimulator);
  });
  updateSimulator();

  // Populate profiles table
  const perfTbody = document.querySelector('#tbl-perfis tbody');
  perfTbody.innerHTML = DATA.perfis.map((p) => `
    <tr>
      <td><strong>${esc(p.nome)}</strong></td>
      <td>${p.mu_G.toFixed(1)} / ${p.mu_E.toFixed(1)} / ${p.mu_Disc.toFixed(1)}</td>
      <td><span class="badge ${p.P_top48 >= 60 ? 'green' : p.P_top48 >= 40 ? 'amber' : 'red'}">${p.P_top48.toFixed(2)}%</span></td>
      <td>${p.P_top10_dado_48.toFixed(2)}%</td>
      <td><strong>${p.P_top10.toFixed(2)}%</strong></td>
    </tr>
  `).join('');

  function refreshDashboardKPIs() {
    const casosDone = Object.values(state.casos).filter((c) => c.nota > 0);
    const quizDone = Object.keys(state.quiz).length;
    const sm2Master = Object.values(state.sm2).filter((s) => s.ivl >= 4).length;
    const totalPct = Math.round(((casosDone.length / DATA.casos.length) + (quizDone / DATA.questoes.length) + (sm2Master / DATA.flashcards.length)) / 3 * 100);
    document.getElementById('kpi-prog').textContent = `${totalPct}%`;
    document.getElementById('kpi-prog-sub').textContent = `${casosDone.length}/${DATA.casos.length} casos • ${quizDone}/${DATA.questoes.length}q • ${sm2Master}/${DATA.flashcards.length} cards`;
    if (casosDone.length > 0) {
      const avg = casosDone.reduce((a, b) => a + b.nota, 0) / casosDone.length;
      document.getElementById('kpi-disc').textContent = `60→${Math.round(avg)}`;
    }
  }

  // ---------- TAB 2: DISCURSIVE LAB ----------
  const casoSel = document.getElementById('caso-select');
  DATA.casos.forEach((c) => {
    const opt = document.createElement('option');
    opt.value = c.id;
    opt.textContent = `Caso ${String(c.numero).padStart(2, '0')} — ${c.titulo.slice(0, 56)}`;
    casoSel.appendChild(opt);
  });

  let casoTimerId = null;
  let casoSecs = 65 * 60;
  function renderCasoTimer() {
    const m = Math.floor(casoSecs / 60);
    const s = casoSecs % 60;
    document.getElementById('caso-timer').textContent = `${String(m).padStart(2, '0')}:${String(s).padStart(2, '0')}`;
  }
  document.getElementById('caso-timer-btn').addEventListener('click', () => {
    const btn = document.getElementById('caso-timer-btn');
    if (casoTimerId) {
      clearInterval(casoTimerId);
      casoTimerId = null;
      btn.textContent = '▶ Retomar';
    } else {
      btn.textContent = '⏸ Pausar';
      casoTimerId = setInterval(() => {
        if (casoSecs > 0) { casoSecs--; renderCasoTimer(); }
        else { clearInterval(casoTimerId); casoTimerId = null; playBeep(); alert('Tempo do Estudo de Caso encerrado (65 min)!'); }
      }, 1000);
    }
  });
  document.getElementById('caso-timer-reset').addEventListener('click', () => {
    clearInterval(casoTimerId); casoTimerId = null;
    casoSecs = 65 * 60; renderCasoTimer();
    document.getElementById('caso-timer-btn').textContent = '▶ Iniciar 65m';
  });

  function getCurrentCaso() {
    return DATA.casos.find((c) => c.id === casoSel.value) || DATA.casos[0];
  }

  function updateLineCounter() {
    const txt = document.getElementById('caso-editor').value;
    const chars = txt.length;
    const words = txt.trim() ? txt.trim().split(/\s+/).length : 0;
    const linesByWrap = txt.length ? txt.split('\n').reduce((acc, p) => acc + Math.max(1, Math.ceil(p.length / 85)), 0) : 0;
    document.getElementById('caso-linhas-info').textContent = `${linesByWrap} / 30 linhas estimadas (~85 caracteres/linha)`;
    document.getElementById('caso-palavras-info').textContent = `${words} palavras • ${chars} caracteres`;
    const bar = document.getElementById('caso-linhas-bar');
    bar.style.width = `${Math.min(100, (linesByWrap / 30) * 100)}%`;
    bar.className = linesByWrap > 30 ? 'over' : (linesByWrap >= 25 ? 'ok' : '');
  }

  function calcEspelhoNota() {
    const c = getCurrentCaso();
    let total = 0;
    document.querySelectorAll('#caso-espelho input[type=checkbox]').forEach((cb) => {
      if (cb.checked) total += Number(cb.dataset.pts);
    });
    document.getElementById('caso-nota-atual').textContent = `${total} / 100`;
    document.getElementById('caso-nota-atual').style.color = total >= 85 ? 'var(--green)' : (total >= 50 ? 'var(--amber)' : 'var(--red)');
    return { total, c };
  }

  function renderDiscHistorico() {
    const el = document.getElementById('disc-historico');
    const items = DATA.casos
      .map((c) => ({ c, saved: state.casos[c.id] }))
      .filter((x) => x.saved && x.saved.nota !== undefined);
    if (!items.length) {
      el.innerHTML = 'Nenhum caso salvo ainda. Resolva o Caso 01 hoje e marque os critérios do Espelho FCC!';
      return;
    }
    el.innerHTML = items.map(({ c, saved }) =>
      `<span class="badge ${saved.nota >= 85 ? 'green' : saved.nota >= 60 ? 'amber' : 'red'}" style="margin:3px;">Caso ${String(c.numero).padStart(2, '0')}: ${saved.nota}/100</span>`
    ).join('');
  }

  function renderCaso() {
    const c = getCurrentCaso();
    document.getElementById('caso-titulo').textContent = `Caso ${String(c.numero).padStart(2, '0')} — ${c.titulo}`;
    document.getElementById('caso-dificuldade').textContent = `${c.dificuldade} • ${c.limite_linhas} linhas`;
    document.getElementById('caso-tags').innerHTML = c.disciplinas_integradas.map((d) => `<span class="badge" style="margin-right:5px;">${esc(d)}</span>`).join('');
    document.getElementById('caso-enunciado').textContent = c.enunciado;
    document.getElementById('caso-quesitos').innerHTML = c.quesitos.map((q) =>
      `<div style="margin-bottom:7px;font-size:13.5px;"><strong style="color:var(--sky);">${esc(q.letra)})</strong> ${esc(q.texto)} <span class="badge green">${q.pontos} pts</span></div>`
    ).join('');

    document.getElementById('caso-anti-box').innerHTML =
      `<div class="trap-box"><strong>Dica de Ouro FCC:</strong> ${esc(c.dica_ouro_fcc)}</div>` +
      c.anti_marcar_x.map((a) => `
        <div class="kpi" style="margin-bottom:8px;">
          <div class="label" style="color:var(--amber);">Palavra-chave: ${esc(a.palavra_chave)}</div>
          <div style="font-size:12.5px;color:var(--red);margin:4px 0;">✗ Erro "Marcar X": ${esc(a.erro_comum)}</div>
          <div style="font-size:13px;color:#dcfce7;">✓ Como dissertar (T-N-A-C): ${esc(a.como_dissertar)}</div>
        </div>
      `).join('');
    document.getElementById('caso-anti-box').style.display = 'none';

    document.getElementById('caso-modelo-box').innerHTML = `<div class="model-box">${esc(c.resposta_modelo)}</div>`;
    document.getElementById('caso-modelo-box').style.display = 'none';

    const saved = state.casos[c.id] || { text: '', checked: [] };
    document.getElementById('caso-editor').value = saved.text || '';
    updateLineCounter();

    const espEl = document.getElementById('caso-espelho');
    espEl.innerHTML = c.espelho_fcc.map((item) => `
      <label class="espelho-item">
        <input type="checkbox" data-id="${esc(item.id)}" data-pts="${item.pontos}" ${(saved.checked || []).includes(item.id) ? 'checked' : ''}>
        <div>
          <span class="badge" style="margin-right:6px;">${esc(item.categoria)} • ${item.pontos} pts</span>
          <span>${esc(item.criterio)}</span>
        </div>
      </label>
    `).join('');
    espEl.querySelectorAll('input[type=checkbox]').forEach((cb) => cb.addEventListener('change', calcEspelhoNota));
    calcEspelhoNota();
    renderDiscHistorico();
  }

  casoSel.addEventListener('change', renderCaso);
  document.getElementById('caso-editor').addEventListener('input', updateLineCounter);
  document.getElementById('btn-toggle-anti').addEventListener('click', () => {
    const b = document.getElementById('caso-anti-box');
    b.style.display = b.style.display === 'none' ? 'block' : 'none';
  });
  document.getElementById('btn-toggle-modelo').addEventListener('click', () => {
    const b = document.getElementById('caso-modelo-box');
    b.style.display = b.style.display === 'none' ? 'block' : 'none';
  });
  document.getElementById('btn-salvar-caso').addEventListener('click', () => {
    const { total, c } = calcEspelhoNota();
    const checked = Array.from(document.querySelectorAll('#caso-espelho input[type=checkbox]:checked')).map((cb) => cb.dataset.id);
    state.casos[c.id] = {
      text: document.getElementById('caso-editor').value,
      checked,
      nota: total,
      savedAt: new Date().toISOString()
    };
    saveState();
    renderDiscHistorico();
    const btn = document.getElementById('btn-salvar-caso');
    const orig = btn.textContent;
    btn.textContent = '✓ Salvo!';
    setTimeout(() => { btn.textContent = orig; }, 1400);
  });
  renderCaso();

  // ---------- TAB 3: QUIZ FCC ----------
  const discList = ['Todas as Disciplinas', ...Array.from(new Set(DATA.questoes.map((q) => q.disciplina)))];
  const quizDiscSel = document.getElementById('quiz-disciplina');
  discList.forEach((d) => {
    const opt = document.createElement('option');
    opt.value = d;
    opt.textContent = d;
    quizDiscSel.appendChild(opt);
  });

  let quizPool = DATA.questoes.slice();
  let quizIdx = 0;
  let quizTimerId = null;
  let quizSecs = 0;

  function renderQuizStats() {
    const answered = Object.values(state.quiz);
    const correct = answered.filter((x) => x.correct).length;
    const pct = answered.length ? Math.round((correct / answered.length) * 100) : 0;
    document.getElementById('q-kpi-resp').textContent = answered.length;
    document.getElementById('q-kpi-pct').textContent = `${pct}%`;
    document.getElementById('q-kpi-ac').textContent = `${correct} acertos`;
    document.getElementById('q-kpi-err').textContent = state.erros.length;
    document.getElementById('erros-count').textContent = state.erros.length;

    const byDisc = {};
    DATA.questoes.forEach((q) => {
      if (!byDisc[q.disciplina]) byDisc[q.disciplina] = { resp: 0, ac: 0, total: 0 };
      byDisc[q.disciplina].total++;
      const r = state.quiz[q.id];
      if (r) {
        byDisc[q.disciplina].resp++;
        if (r.correct) byDisc[q.disciplina].ac++;
      }
    });
    document.querySelector('#quiz-stats-tbl tbody').innerHTML = Object.entries(byDisc).map(([d, v]) => {
      const p = v.resp ? Math.round((v.ac / v.resp) * 100) : 0;
      return `<tr><td>${esc(d)}</td><td>${v.resp} / ${v.total}</td><td>${v.ac}</td><td><span class="badge ${p >= 80 ? 'green' : p >= 60 ? 'amber' : 'red'}">${p}%</span></td></tr>`;
    }).join('');
  }

  function renderQuestion() {
    renderQuizStats();
    if (!quizPool.length) {
      document.getElementById('quiz-enunciado').textContent = 'Nenhuma questão neste filtro (parabéns se o Caderno de Erros estiver vazio!).';
      document.getElementById('quiz-alts').innerHTML = '';
      document.getElementById('quiz-feedback').style.display = 'none';
      document.getElementById('quiz-pos').textContent = '0 / 0';
      return;
    }
    quizIdx = Math.max(0, Math.min(quizIdx, quizPool.length - 1));
    const q = quizPool[quizIdx];
    const prevAns = state.quiz[q.id];

    document.getElementById('quiz-meta').innerHTML =
      `<span class="badge">${esc(q.disciplina)}</span><span class="badge amber">${esc(q.topico)}</span><span class="badge green">${esc(q.dificuldade)}</span>`;
    document.getElementById('quiz-pos').textContent = `Questão ${quizIdx + 1} de ${quizPool.length} (${q.id})`;
    document.getElementById('quiz-enunciado').textContent = q.enunciado;

    const altsEl = document.getElementById('quiz-alts');
    altsEl.innerHTML = Object.entries(q.alternativas).map(([letter, txt]) => {
      let cls = 'alt-btn';
      if (prevAns) {
        if (letter === q.gabarito) cls += ' correct';
        else if (letter === prevAns.choice && !prevAns.correct) cls += ' wrong';
      }
      return `<button class="${cls}" data-letter="${letter}"><span class="alt-letter">${letter})</span><span>${esc(txt)}</span></button>`;
    }).join('');

    altsEl.querySelectorAll('.alt-btn').forEach((btn) => {
      btn.addEventListener('click', () => {
        const choice = btn.dataset.letter;
        const isCorrect = choice === q.gabarito;
        state.quiz[q.id] = { choice, correct: isCorrect };
        if (!isCorrect && !state.erros.includes(q.id)) state.erros.push(q.id);
        if (isCorrect) state.erros = state.erros.filter((id) => id !== q.id);
        saveState();
        renderQuestion();
      });
    });

    const fb = document.getElementById('quiz-feedback');
    if (prevAns) {
      fb.style.display = 'block';
      fb.innerHTML = `<div class="${prevAns.correct ? 'model-box' : 'trap-box'}"><strong>${prevAns.correct ? '✓ Acertou!' : '✗ Errou — enviada ao Caderno de Erros.'} Gabarito: ${q.gabarito}</strong><br>${esc(q.comentario)}</div>`;
    } else {
      fb.style.display = 'none';
    }
  }

  quizDiscSel.addEventListener('change', () => {
    const d = quizDiscSel.value;
    quizPool = d === 'Todas as Disciplinas' ? DATA.questoes.slice() : DATA.questoes.filter((q) => q.disciplina === d);
    quizIdx = 0;
    document.getElementById('q-mode-label').textContent = 'Modo Livre';
    renderQuestion();
  });
  document.getElementById('quiz-prev').addEventListener('click', () => { if (quizIdx > 0) { quizIdx--; renderQuestion(); } });
  document.getElementById('quiz-next').addEventListener('click', () => { if (quizIdx < quizPool.length - 1) { quizIdx++; renderQuestion(); } });
  document.getElementById('quiz-start-45').addEventListener('click', () => {
    quizPool = DATA.questoes.slice().sort(() => Math.random() - 0.5).slice(0, 45);
    quizIdx = 0;
    document.getElementById('q-mode-label').textContent = 'Simulado 45q';
    clearInterval(quizTimerId);
    quizSecs = 120 * 60;
    quizTimerId = setInterval(() => {
      if (quizSecs > 0) {
        quizSecs--;
        const h = Math.floor(quizSecs / 3600);
        const m = Math.floor((quizSecs % 3600) / 60);
        const s = quizSecs % 60;
        document.getElementById('q-kpi-timer').textContent = `${h}:${String(m).padStart(2, '0')}:${String(s).padStart(2, '0')}`;
      } else { clearInterval(quizTimerId); playBeep(); }
    }, 1000);
    renderQuestion();
  });
  document.getElementById('quiz-start-erros').addEventListener('click', () => {
    quizPool = DATA.questoes.filter((q) => state.erros.includes(q.id));
    quizIdx = 0;
    document.getElementById('q-mode-label').textContent = 'Caderno de Erros';
    renderQuestion();
  });
  document.getElementById('quiz-reset').addEventListener('click', () => {
    if (!confirm('Limpar todas as respostas do simulador e caderno de erros?')) return;
    state.quiz = {};
    state.erros = [];
    saveState();
    renderQuestion();
  });
  renderQuestion();

  // ---------- TAB 4: FLASHCARDS SM-2 ----------
  const fcSubdecks = ['Todos os Baralhos (160)', ...Array.from(new Set(DATA.flashcards.map((c) => c.subdeck)))];
  const fcDeckSel = document.getElementById('fc-deck');
  fcSubdecks.forEach((sd) => {
    const opt = document.createElement('option');
    opt.value = sd;
    opt.textContent = sd;
    fcDeckSel.appendChild(opt);
  });

  let fcOnlyDue = false;
  let fcPool = DATA.flashcards.slice();
  let fcIdx = 0;
  let fcFlipped = false;

  function isCardDue(id) {
    const rec = state.sm2[id];
    if (!rec) return true;
    return rec.due <= Date.now();
  }

  function rebuildFcPool() {
    const sel = fcDeckSel.value;
    let list = sel.startsWith('Todos') ? DATA.flashcards.slice() : DATA.flashcards.filter((c) => c.subdeck === sel);
    if (fcOnlyDue) list = list.filter((c) => isCardDue(c.id));
    fcPool = list;
    fcIdx = 0;
    fcFlipped = false;
    renderFlashcard();
  }

  function renderFlashcard() {
    const dueAll = DATA.flashcards.filter((c) => isCardDue(c.id)).length;
    const mastered = Object.values(state.sm2).filter((s) => s.ivl >= 4).length;
    const today = todayStr();
    const todayCnt = state.fcToday.date === today ? state.fcToday.count : 0;

    document.getElementById('fc-kpi-due').textContent = dueAll;
    document.getElementById('fc-due-count').textContent = dueAll;
    document.getElementById('fc-kpi-today').textContent = todayCnt;
    document.getElementById('fc-kpi-master').textContent = mastered;

    if (!fcPool.length) {
      document.getElementById('fc-subdeck').textContent = 'Concluído!';
      document.getElementById('fc-front').textContent = 'Todos os cards pendentes deste filtro foram revisados hoje!';
      document.getElementById('fc-back').style.display = 'none';
      document.getElementById('fc-trap').style.display = 'none';
      document.getElementById('fc-rating-row').style.display = 'none';
      document.getElementById('fc-kpi-pos').textContent = '0/0';
      return;
    }
    fcIdx = fcIdx % fcPool.length;
    const card = fcPool[fcIdx];
    document.getElementById('fc-kpi-pos').textContent = `${fcIdx + 1}/${fcPool.length}`;
    document.getElementById('fc-subdeck').textContent = card.subdeck;
    document.getElementById('fc-front').textContent = card.frente;
    document.getElementById('fc-back').textContent = card.verso;
    document.getElementById('fc-trap').innerHTML = `<strong>Pegadinha / Dica FCC:</strong> ${esc(card.pegadinha_fcc)}`;
    document.getElementById('fc-back').style.display = fcFlipped ? 'block' : 'none';
    document.getElementById('fc-trap').style.display = fcFlipped && card.pegadinha_fcc ? 'block' : 'none';
    document.getElementById('fc-rating-row').style.display = fcFlipped ? 'flex' : 'none';
    document.getElementById('fc-hint').style.display = fcFlipped ? 'none' : 'block';
  }

  function flipCard() {
    if (!fcPool.length) return;
    fcFlipped = !fcFlipped;
    renderFlashcard();
  }

  function rateCard(q) {
    if (!fcPool.length) return;
    const card = fcPool[fcIdx];
    const rec = state.sm2[card.id] || { ivl: 0, ease: 2.5, reps: 0, due: 0 };
    if (q < 3) {
      rec.reps = 0;
      rec.ivl = 0;
      rec.due = Date.now() + 10 * 60 * 1000;
    } else {
      rec.reps += 1;
      if (rec.reps === 1) rec.ivl = q === 5 ? 4 : (q === 4 ? 3 : 1);
      else if (rec.reps === 2) rec.ivl = q === 5 ? 7 : 5;
      else rec.ivl = Math.min(21, Math.round(rec.ivl * rec.ease));
      rec.ease = Math.max(1.3, rec.ease + (0.1 - (5 - q) * (0.08 + (5 - q) * 0.02)));
      rec.due = Date.now() + rec.ivl * 86400000;
    }
    state.sm2[card.id] = rec;
    const today = todayStr();
    state.fcToday = { date: today, count: (state.fcToday.date === today ? state.fcToday.count : 0) + 1 };
    saveState();
    fcFlipped = false;
    if (fcOnlyDue) {
      fcPool.splice(fcIdx, 1);
      if (fcIdx >= fcPool.length) fcIdx = 0;
    } else {
      fcIdx = (fcIdx + 1) % fcPool.length;
    }
    renderFlashcard();
  }

  document.getElementById('fc-stage').addEventListener('click', flipCard);
  fcDeckSel.addEventListener('change', rebuildFcPool);
  document.getElementById('fc-only-due').addEventListener('click', () => {
    fcOnlyDue = !fcOnlyDue;
    document.getElementById('fc-only-due').classList.toggle('primary', fcOnlyDue);
    rebuildFcPool();
  });
  document.getElementById('fc-reset').addEventListener('click', () => {
    if (!confirm('Resetar todo o histórico SM-2 dos flashcards?')) return;
    state.sm2 = {};
    saveState();
    rebuildFcPool();
  });
  document.querySelectorAll('#fc-rating-row button').forEach((b) => {
    b.addEventListener('click', () => rateCard(Number(b.dataset.q)));
  });
  document.addEventListener('keydown', (e) => {
    if (!document.getElementById('tab-flashcards').classList.contains('active')) return;
    if (e.target.tagName === 'INPUT' || e.target.tagName === 'TEXTAREA') return;
    if (e.code === 'Space') { e.preventDefault(); flipCard(); }
    if (fcFlipped && ['1', '2', '3', '4'].includes(e.key)) {
      const map = { '1': 1, '2': 3, '3': 4, '4': 5 };
      rateCard(map[e.key]);
    }
  });
  rebuildFcPool();

  // ---------- TAB 5: MIND MAPS & LEGISLATION ----------
  document.getElementById('leg-grid').innerHTML = DATA.legislacao.map((l) => `
    <div class="kpi">
      <div class="label" style="color:var(--amber);">${esc(l.norma)}</div>
      <div style="font-weight:700;font-size:13.5px;color:#f8fafc;margin:4px 0;">${esc(l.objeto)}</div>
      <div style="font-size:12.5px;color:#cbd5e1;line-height:1.45;">${esc(l.detalhe)}</div>
    </div>
  `).join('');

  function renderMindMaps(filter = '') {
    const f = filter.trim().toLowerCase();
    const grid = document.getElementById('mm-grid');
    grid.innerHTML = '';
    DATA.mind_maps.forEach((m) => {
      let match = !f || m.title.toLowerCase().includes(f);
      const branches = m.nodes.map(([name, items]) => {
        const hit = items.filter((it) => !f || it.toLowerCase().includes(f) || name.toLowerCase().includes(f) || m.title.toLowerCase().includes(f));
        if (hit.length) match = true;
        const list = f ? hit : items;
        if (!list.length) return '';
        return `<details class="mm" open><summary>${esc(name)}</summary><ul>${list.map((it) => `<li>${esc(it)}</li>`).join('')}</ul></details>`;
      }).join('');
      if (!match) return;
      const card = document.createElement('div');
      card.className = 'card';
      card.innerHTML = `<div style="display:flex;justify-content:space-between;align-items:center;gap:8px;margin-bottom:8px;"><h3 style="margin:0;">${esc(m.title)}</h3><span class="badge">${esc(m.badge)}</span></div>${branches}`;
      grid.appendChild(card);
    });
  }
  document.getElementById('mm-search').addEventListener('input', (e) => renderMindMaps(e.target.value));
  document.getElementById('mm-expand').addEventListener('click', () => document.querySelectorAll('details.mm').forEach((d) => { d.open = true; }));
  document.getElementById('mm-collapse').addEventListener('click', () => document.querySelectorAll('details.mm').forEach((d) => { d.open = false; }));
  renderMindMaps();

  // ---------- TAB 6: POMODORO 50/10 & 22-DAY CHECKLIST ----------
  let pomoFocusMin = 50, pomoBreakMin = 10, pomoIsBreak = false, pomoSecs = 50 * 60, pomoId = null;
  function playBeep() {
    try {
      const ctx = new (window.AudioContext || window.webkitAudioContext)();
      const osc = ctx.createOscillator();
      const gain = ctx.createGain();
      osc.connect(gain); gain.connect(ctx.destination);
      osc.type = 'sine'; osc.frequency.value = 880; gain.gain.value = 0.12;
      osc.start(); setTimeout(() => { osc.stop(); ctx.close(); }, 380);
    } catch {}
  }
  function renderPomo() {
    const m = Math.floor(pomoSecs / 60);
    const s = pomoSecs % 60;
    document.getElementById('pomo-display').textContent = `${String(m).padStart(2, '0')}:${String(s).padStart(2, '0')}`;
    document.getElementById('pomo-phase').textContent = pomoIsBreak
      ? `PAUSA RESTAURADORA • ${pomoBreakMin} MIN`
      : `FOCO PROFUNDO • ${pomoFocusMin} MIN`;
    const today = todayStr();
    document.getElementById('pomo-count').textContent = state.pomoCount.date === today ? state.pomoCount.count : 0;
  }
  document.querySelectorAll('[data-pomo]').forEach((btn) => {
    btn.addEventListener('click', () => {
      document.querySelectorAll('[data-pomo]').forEach((b) => b.classList.remove('primary'));
      btn.classList.add('primary');
      const [f, br] = btn.dataset.pomo.split('-').map(Number);
      pomoFocusMin = f; pomoBreakMin = br; pomoIsBreak = false; pomoSecs = f * 60;
      clearInterval(pomoId); pomoId = null;
      renderPomo();
    });
  });
  document.getElementById('pomo-start').addEventListener('click', () => {
    if (pomoId) return;
    pomoId = setInterval(() => {
      if (pomoSecs > 0) { pomoSecs--; renderPomo(); }
      else {
        playBeep();
        if (!pomoIsBreak) {
          const today = todayStr();
          state.pomoCount = { date: today, count: (state.pomoCount.date === today ? state.pomoCount.count : 0) + 1 };
          saveState();
          pomoIsBreak = true; pomoSecs = pomoBreakMin * 60;
        } else {
          pomoIsBreak = false; pomoSecs = pomoFocusMin * 60;
        }
        renderPomo();
      }
    }, 1000);
  });
  document.getElementById('pomo-pause').addEventListener('click', () => { clearInterval(pomoId); pomoId = null; });
  document.getElementById('pomo-reset').addEventListener('click', () => {
    clearInterval(pomoId); pomoId = null; pomoIsBreak = false; pomoSecs = pomoFocusMin * 60; renderPomo();
  });
  renderPomo();

  function renderChecklist() {
    const ritmo = document.getElementById('agenda-ritmo').value;
    const blocosLbl = ritmo === '4h' ? '4 blocos 50/10' : (ritmo === '8h' ? '8 blocos 50/10' : '6 blocos 50/10');
    const el = document.getElementById('checklist-container');
    el.innerHTML = DATA.cronograma.map((d) => {
      const done = Boolean(state.checklist[d.iso]);
      return `
        <div class="day-item ${done ? 'done' : ''}">
          <input type="checkbox" data-iso="${d.iso}" ${done ? 'checked' : ''}>
          <div style="flex:1;">
            <div style="display:flex;justify-content:space-between;gap:8px;flex-wrap:wrap;">
              <strong>Dia ${String(d.dia).padStart(2, '0')} • ${d.data} <span class="badge" style="margin-left:4px;">${esc(d.fase)}</span></strong>
              <a class="btn sm" href="${esc(d.gcal_url)}" target="_blank" rel="noopener">+ Google Agenda</a>
            </div>
            <div style="font-size:12.5px;color:#cbd5e1;margin-top:5px;">
              <div><strong>Manhã:</strong> ${esc(d.manha)}</div>
              <div><strong>Peso 2 (${blocosLbl}):</strong> ${esc(d.esp)}</div>
              <div><strong>Discursiva:</strong> ${esc(d.caso)}</div>
              <div><strong>Noite:</strong> ${esc(d.noite)}</div>
            </div>
          </div>
        </div>
      `;
    }).join('');
    el.querySelectorAll('input[type=checkbox]').forEach((cb) => {
      cb.addEventListener('change', () => {
        state.checklist[cb.dataset.iso] = cb.checked;
        saveState();
        renderChecklist();
      });
    });
  }
  document.getElementById('agenda-ritmo').addEventListener('change', renderChecklist);
  renderChecklist();
  refreshDashboardKPIs();
})();
