(() => {
  'use strict';
  const data = window.IENRL_LECTURE;
  if (!data) return;
  const $ = (selector) => document.querySelector(selector);
  const stage = $('#stage');
  const content = $('#content');
  const diagram = $('#diagram');
  const visuals = $('#visuals');
  const visualA = $('#visual-a');
  const visualB = $('#visual-b');
  const play = $('#play');
  const playLabel = $('#play-label');
  const previous = $('#previous');
  const next = $('#next');
  const seek = $('#seek');
  const elapsedLabel = $('#elapsed');
  const durationLabel = $('#duration');
  const scenePosition = $('#scene-position');
  const sceneName = $('#scene-name');
  const sceneMarker = $('#scene-marker');
  const narrationButton = $('#narration');
  const captionsButton = $('#captions');
  const caption = $('#caption');
  const drawer = $('#drawer');
  const drawerBody = $('#drawer-body');
  const drawerTitle = $('#drawer-title');
  const drawerTabs = $('#drawer-tabs');
  const backdrop = $('#drawer-backdrop');
  const status = $('#status');

  let index = 0;
  let playing = false;
  let elapsed = 0;
  let lastTick = performance.now();
  let activeVisual = visualA;
  let visualToken = 0;
  let narrationEnabled = true;
  let captionsEnabled = false;
  let drawerMode = null;
  let notesTab = 'transcript';
  let speechToken = 0;
  let speechParagraph = 0;
  let speechDone = false;
  let lastBeat = -1;
  let statusTimer;
  let restoreFocus = null;
  let voices = [];
  const speechAvailable = 'speechSynthesis' in window && 'SpeechSynthesisUtterance' in window;

  const escape = (value = '') => String(value).replace(/[&<>"']/g, (char) => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[char]));
  const pad = (number) => String(number).padStart(2, '0');
  const format = (seconds) => `${Math.floor(seconds / 60)}:${pad(Math.floor(seconds % 60))}`;
  const current = () => data.scenes[index];

  function toast(message) {
    status.textContent = message;
    status.classList.add('is-visible');
    clearTimeout(statusTimer);
    statusTimer = setTimeout(() => status.classList.remove('is-visible'), 3200);
  }

  function updateVoices() {
    if (!speechAvailable) return;
    voices = window.speechSynthesis.getVoices().filter((voice) => /^en(?:-|$)/i.test(voice.lang));
  }
  if (speechAvailable) {
    updateVoices();
    window.speechSynthesis.addEventListener?.('voiceschanged', updateVoices);
  }

  function chooseVoice() {
    if (!voices.length) updateVoices();
    return voices.find((voice) => /en-GB/i.test(voice.lang) && /Google|Microsoft|Daniel|Sonia|Natural/i.test(voice.name))
      || voices.find((voice) => /en-GB/i.test(voice.lang))
      || voices.find((voice) => /en-US/i.test(voice.lang) && /Google|Microsoft|Aria|Jenny|Natural/i.test(voice.name))
      || voices.find((voice) => /en-US/i.test(voice.lang))
      || voices[0] || null;
  }

  function cancelSpeech() {
    speechToken += 1;
    if (speechAvailable) window.speechSynthesis.cancel();
  }

  function captionText(paragraph, position = 0) {
    if (!captionsEnabled) return;
    const clean = paragraph.replace(/\s+/g, ' ').trim();
    const start = Math.max(0, clean.lastIndexOf(' ', Math.max(0, position - 35)));
    const end = Math.min(clean.length, start + 190);
    caption.textContent = clean.slice(start, end) + (end < clean.length ? '…' : '');
  }

  function speakScene(start = 0) {
    cancelSpeech();
    speechDone = false;
    speechParagraph = start;
    if (!speechAvailable || !narrationEnabled || !playing) return;
    const token = speechToken;
    const scene = current();
    const paragraphs = scene.paragraphs;
    const speak = (paragraphIndex) => {
      if (token !== speechToken || !playing || !narrationEnabled || paragraphIndex >= paragraphs.length) return;
      speechParagraph = paragraphIndex;
      const utterance = new SpeechSynthesisUtterance(paragraphs[paragraphIndex]);
      const voice = chooseVoice();
      if (voice) utterance.voice = voice;
      utterance.lang = voice?.lang || 'en-GB';
      utterance.rate = 0.93;
      utterance.pitch = 1;
      utterance.volume = 1;
      utterance.onstart = () => { if (token === speechToken) captionText(paragraphs[paragraphIndex]); };
      utterance.onboundary = (event) => { if (token === speechToken && event.name === 'word') captionText(paragraphs[paragraphIndex], event.charIndex); };
      utterance.onend = () => {
        if (token !== speechToken || !playing || !narrationEnabled) return;
        if (paragraphIndex + 1 < paragraphs.length) speak(paragraphIndex + 1);
        else speechDone = true;
      };
      utterance.onerror = (event) => {
        if (token !== speechToken) return;
        if (event.error === 'canceled' || event.error === 'interrupted') return;
        speechDone = true;
        if (event.error !== 'not-allowed') toast('A browser voice is unavailable. The transcript and timed playback remain available.');
      };
      window.speechSynthesis.speak(utterance);
    };
    if (!voices.length && window.speechSynthesis.getVoices().length === 0) {
      setTimeout(() => { if (token === speechToken && playing) speak(start); }, 120);
    } else speak(start);
  }

  function renderDiagram(scene) {
    if (!scene.diagram) { diagram.hidden = true; diagram.innerHTML = ''; return; }
    diagram.hidden = false;
    const d = scene.diagram;
    const header = d.type === 'table' ? `<div class="table-head"><span>${escape(d.columns?.[0] || 'Jurisdiction')}</span><span>${escape(d.columns?.[1] || 'Question')}</span></div>` : '';
    diagram.className = `diagram diagram-${d.type}`;
    diagram.innerHTML = `<div class="diagram-label">${escape(d.label)}</div><div class="diagram-panel">${header}<div class="diagram-items">${d.items.map((item, i) => `<div class="diagram-item${i === 0 ? ' is-current' : ''}" data-beat="${i}"><span class="number">${pad(i + 1)}</span><div><strong>${escape(item.title)}</strong><small>${escape(item.text)}</small></div></div>`).join('')}</div></div>`;
  }

  function setVisual(scene) {
    const token = ++visualToken;
    const initial = !activeVisual.getAttribute('src');
    const target = initial ? activeVisual : (activeVisual === visualA ? visualB : visualA);
    const show = () => {
      if (token !== visualToken) return;
      visualA.classList.toggle('is-active', target === visualA);
      visualB.classList.toggle('is-active', target === visualB);
      activeVisual = target;
      visuals.dataset.ready = String(scene.id);
    };
    target.onload = null;
    target.onerror = () => { if (token === visualToken) toast('A scene image could not be loaded.'); };
    target.src = scene.image;
    if (initial) visualA.classList.add('is-active');
    if (typeof target.decode === 'function') target.decode().then(show).catch(() => { if (target.complete && target.naturalWidth) show(); });
    else target.onload = show;
  }

  function updateURL() {
    try { const url = new URL(window.location.href); url.searchParams.set('scene', String(index + 1)); window.history.replaceState({}, '', url); } catch (_) { /* file:// can restrict history */ }
  }

  function renderScene({updateHistory = true, restartSpeech = true} = {}) {
    const scene = current();
    stage.setAttribute('aria-label', `Scene ${scene.id}: ${scene.title}`);
    stage.className = `stage layout-${scene.layout}${scene.layout === 'cover' ? ' cover' : ''}${playing ? ' is-playing' : ' is-paused'}`;
    stage.style.setProperty('--accent', scene.theme === 'gold' ? 'var(--gold)' : scene.theme === 'copper' ? 'var(--copper)' : 'var(--teal)');
    content.innerHTML = `<div class="eyebrow">${escape(scene.kicker)}</div><h1 class="headline">${scene.headline.map((line) => `<span>${escape(line)}</span>`).join('')}</h1><p class="dek">${escape(scene.dek)}</p><div class="takeaways">${scene.onScreen.map((line) => `<div class="takeaway">${escape(line)}</div>`).join('')}</div>`;
    renderDiagram(scene);
    setVisual(scene);
    scenePosition.textContent = `${pad(index + 1)} / ${pad(data.scenes.length)}`;
    sceneMarker.textContent = pad(index + 1);
    sceneName.textContent = scene.chapter || scene.title;
    durationLabel.textContent = format(scene.duration_seconds);
    elapsed = 0;
    lastBeat = -1;
    updateProgress();
    caption.hidden = !captionsEnabled;
    if (captionsEnabled) captionText(scene.paragraphs[0]);
    if (updateHistory) updateURL();
    if (drawerMode === 'scenes') renderSceneList();
    if (drawerMode === 'notes') renderNotes();
    if (restartSpeech) speakScene();
    const nextScene = data.scenes[index + 1];
    if (nextScene) { const preload = new Image(); preload.src = nextScene.image; }
  }

  function updateProgress() {
    const scene = current();
    const ratio = Math.min(1, elapsed / scene.duration_seconds);
    seek.value = String(Math.round(ratio * 1000));
    seek.style.setProperty('--progress', `${ratio * 100}%`);
    elapsedLabel.textContent = format(elapsed);
    const beat = Math.floor(elapsed / 25) % Math.max(1, scene.diagram?.items.length || 1);
    if (beat !== lastBeat) {
      lastBeat = beat;
      visuals.dataset.beat = String(beat % 3);
      diagram.querySelectorAll('.diagram-item').forEach((item, i) => item.classList.toggle('is-current', i === beat));
    }
    if (captionsEnabled && !speechAvailable) {
      const paragraph = Math.min(scene.paragraphs.length - 1, Math.floor(ratio * scene.paragraphs.length));
      captionText(scene.paragraphs[paragraph]);
    }
  }

  function setPlaying(value) {
    playing = value;
    play.classList.toggle('is-playing', playing);
    playLabel.textContent = playing ? 'Pause' : (index === data.scenes.length - 1 && elapsed >= current().duration_seconds - 1 ? 'Replay' : 'Play lecture');
    play.setAttribute('aria-label', playing ? 'Pause lecture' : 'Play lecture');
    stage.classList.toggle('is-playing', playing);
    stage.classList.toggle('is-paused', !playing);
    lastTick = performance.now();
    if (playing) {
      if (index === data.scenes.length - 1 && elapsed >= current().duration_seconds - 1) { index = 0; renderScene(); }
      if (speechAvailable && narrationEnabled) {
        if (window.speechSynthesis.paused) window.speechSynthesis.resume();
        else if (speechDone || !window.speechSynthesis.speaking) speakScene(Math.min(current().paragraphs.length - 1, Math.floor((elapsed / current().duration_seconds) * current().paragraphs.length)));
      } else if (narrationEnabled && !speechAvailable) toast('Spoken narration is not supported in this browser; the transcript is available in Notes.');
    } else if (speechAvailable) window.speechSynthesis.pause();
  }

  function goTo(newIndex, {autoplay = playing} = {}) {
    index = Math.max(0, Math.min(data.scenes.length - 1, newIndex));
    elapsed = 0;
    speechDone = false;
    cancelSpeech();
    playing = autoplay;
    renderScene({restartSpeech: false});
    setPlaying(playing);
  }

  function toggleNarration() {
    narrationEnabled = !narrationEnabled;
    narrationButton.setAttribute('aria-pressed', String(narrationEnabled));
    if (!narrationEnabled) cancelSpeech();
    else if (playing) speakScene(Math.min(current().paragraphs.length - 1, Math.floor((elapsed / current().duration_seconds) * current().paragraphs.length)));
    toast(narrationEnabled ? 'Spoken narration enabled' : 'Spoken narration muted');
  }

  function toggleCaptions() {
    captionsEnabled = !captionsEnabled;
    captionsButton.setAttribute('aria-pressed', String(captionsEnabled));
    caption.hidden = !captionsEnabled;
    if (captionsEnabled) captionText(current().paragraphs[Math.min(current().paragraphs.length - 1, Math.floor((elapsed / current().duration_seconds) * current().paragraphs.length))]);
  }

  function renderSceneList() {
    drawerTitle.textContent = 'Scenes';
    drawerTabs.hidden = true;
    drawerBody.innerHTML = `<div class="panel-text"><p>${data.scenes.length} scenes • ${data.instructional_words.toLocaleString()} instructional words • approximately ${Math.round(data.total_seconds / 60)} minutes.</p></div>` + data.scenes.map((scene, i) => `<button class="scene-card${i === index ? ' active' : ''}" data-scene="${i}"><img src="${escape(scene.image)}" alt="" loading="lazy"><span><strong>${escape(scene.title)}</strong><small>${escape(scene.chapter)} • ${scene.duration}</small></span><span class="card-number">${pad(i + 1)}</span></button>`).join('');
    drawerBody.querySelectorAll('[data-scene]').forEach((button) => button.addEventListener('click', () => { goTo(Number(button.dataset.scene)); closeDrawer(); }));
  }

  function renderNotes() {
    const scene = current();
    drawerTitle.textContent = `Scene ${pad(index + 1)} — ${scene.title}`;
    drawerTabs.hidden = false;
    drawerTabs.querySelectorAll('button').forEach((button) => button.classList.toggle('active', button.dataset.tab === notesTab));
    if (notesTab === 'transcript') {
      drawerBody.innerHTML = `<div class="panel-text"><p><strong>${scene.word_count.toLocaleString()} words</strong> • ${scene.duration} estimated • ${index === 0 ? 'cover narration' : 'instructional narration'}</p><a class="panel-link" href="markdown-files/IENRL.901-Advanced-International-Energy-and-Natural-Resources-Law-Lecture.md" download>Download full script</a>${data.video ? `<a class="panel-link" href="video.html">Watch narrated video (4K)</a><a class="panel-link" href="${escape(data.video)}" download>Download video (4K MP4)</a>` : ''}${data.captions ? `<a class="panel-link" href="${escape(data.captions)}" download>Download captions (VTT)</a>` : ''}${data.chapters ? `<a class="panel-link" href="${escape(data.chapters)}" download>Download chapter markers</a>` : ''}<a class="panel-link" href="assets/ienrl-901/stills/scene-${pad(index + 1)}.jpg" download>Download scene still (4K)</a><a class="panel-link" href="${escape(scene.image)}" download>Photographic background (4K)</a></div><div class="panel-heading">Spoken narration</div><div class="panel-text">${scene.paragraphs.map((paragraph) => `<p>${escape(paragraph)}</p>`).join('')}</div>`;
    } else if (notesTab === 'production') {
      drawerBody.innerHTML = `<div class="panel-heading">Standalone visual prompt</div><div class="panel-text"><p>${escape(scene.visual_prompt)}</p></div><div class="panel-heading">On-screen text</div><ul class="panel-list">${scene.onScreen.map((line) => `<li>${escape(line)}</li>`).join('')}</ul>${scene.diagram ? `<div class="panel-heading">Diagram / illustration</div><div class="panel-text"><p>${escape(scene.diagram.label)}</p></div><ul class="panel-list">${scene.diagram.items.map((item) => `<li><strong>${escape(item.title)}</strong> — ${escape(item.text)}</li>`).join('')}</ul>` : ''}<div class="panel-heading">Animation choreography</div><div class="panel-text"><p>${escape(scene.animation)}</p></div><div class="panel-heading">Transition</div><div class="panel-text"><p>${escape(scene.transition)}</p></div><div class="panel-heading">Image credit</div><div class="panel-text"><p>${escape(scene.image_source.credit)}${scene.image_source.url ? ` — <a href="${escape(scene.image_source.url)}" target="_blank" rel="noreferrer">source</a> • <a href="${escape(scene.image_source.license_url)}" target="_blank" rel="noreferrer">${escape(scene.image_source.license)}</a>` : ''}</p>${scene.image_source.changes ? `<p>${escape(scene.image_source.changes)}</p>` : ''}</div>`;
    } else {
      drawerBody.innerHTML = `<div class="panel-heading">Scene sources</div>${scene.sources.length ? `<ul class="panel-list">${scene.sources.map((source) => `<li>${escape(source)}</li>`).join('')}</ul>` : '<div class="panel-text"><p>No legal authority is asserted in this scene.</p></div>'}<div class="panel-heading">Reference library</div>${data.references.map((ref) => `<div class="source-item"><a href="${escape(ref.url)}" target="_blank" rel="noreferrer">${escape(ref.title)}</a></div>`).join('')}<div class="panel-heading">Image attribution</div><div class="panel-text"><p>${escape(scene.image_source.credit)}${scene.image_source.url ? ` — <a href="${escape(scene.image_source.url)}" target="_blank" rel="noreferrer">source</a> • <a href="${escape(scene.image_source.license_url)}" target="_blank" rel="noreferrer">${escape(scene.image_source.license)}</a>` : ''}</p>${scene.image_source.changes ? `<p>${escape(scene.image_source.changes)}</p>` : ''}</div>`;
    }
  }

  function openDrawer(mode) {
    restoreFocus = document.activeElement;
    drawerMode = mode;
    drawer.hidden = false;
    backdrop.hidden = false;
    if (mode === 'scenes') renderSceneList(); else renderNotes();
    $('#close-drawer').focus();
  }

  function closeDrawer() {
    drawer.hidden = true;
    backdrop.hidden = true;
    drawerMode = null;
    restoreFocus?.focus?.();
  }

  async function fullscreen() {
    try {
      if (!document.fullscreenElement) await document.documentElement.requestFullscreen();
      else await document.exitFullscreen();
    } catch (_) { toast('Fullscreen is unavailable in this browser.'); }
  }

  play.addEventListener('click', () => setPlaying(!playing));
  previous.addEventListener('click', () => goTo(index - 1));
  next.addEventListener('click', () => goTo(index + 1));
  narrationButton.addEventListener('click', toggleNarration);
  captionsButton.addEventListener('click', toggleCaptions);
  $('#scenes').addEventListener('click', () => openDrawer('scenes'));
  $('#notes').addEventListener('click', () => openDrawer('notes'));
  $('#fullscreen').addEventListener('click', fullscreen);
  $('#close-drawer').addEventListener('click', closeDrawer);
  backdrop.addEventListener('click', closeDrawer);
  drawerTabs.querySelectorAll('button').forEach((button) => button.addEventListener('click', () => { notesTab = button.dataset.tab; renderNotes(); }));
  seek.addEventListener('input', () => {
    elapsed = (Number(seek.value) / 1000) * current().duration_seconds;
    updateProgress();
    if (playing && narrationEnabled) speakScene(Math.min(current().paragraphs.length - 1, Math.floor((elapsed / current().duration_seconds) * current().paragraphs.length)));
  });

  document.addEventListener('keydown', (event) => {
    if (event.target instanceof HTMLInputElement || event.target instanceof HTMLTextAreaElement) return;
    if (event.key === 'Escape') { if (drawerMode) closeDrawer(); return; }
    if (drawerMode) return;
    if (event.key === 'ArrowRight') { event.preventDefault(); goTo(index + 1); }
    if (event.key === 'ArrowLeft') { event.preventDefault(); goTo(index - 1); }
    if (event.key === 'Home') { event.preventDefault(); goTo(0); }
    if (event.key === 'End') { event.preventDefault(); goTo(data.scenes.length - 1); }
    if (event.code === 'Space') { event.preventDefault(); setPlaying(!playing); }
    if (event.key.toLowerCase() === 'f') fullscreen();
    if (event.key.toLowerCase() === 'n') toggleNarration();
    if (event.key.toLowerCase() === 'c') toggleCaptions();
    if (event.key.toLowerCase() === 's') openDrawer('scenes');
    if (event.key.toLowerCase() === 't') openDrawer('notes');
  });

  window.addEventListener('pagehide', cancelSpeech);
  setInterval(() => {
    if (!playing) { lastTick = performance.now(); return; }
    const now = performance.now();
    elapsed += (now - lastTick) / 1000;
    lastTick = now;
    if (elapsed >= current().duration_seconds) {
      if (index < data.scenes.length - 1) { goTo(index + 1); return; }
      elapsed = current().duration_seconds;
      setPlaying(false);
      cancelSpeech();
      toast('Lecture complete. Open Notes to download the full script.');
    }
    updateProgress();
  }, 250);

  const requested = Number(new URLSearchParams(window.location.search).get('scene'));
  if (Number.isInteger(requested) && requested >= 1 && requested <= data.scenes.length) index = requested - 1;
  renderScene({updateHistory: false, restartSpeech: false});
  window.IENRL_DECK = {goTo, setPlaying, getState: () => ({index, playing, elapsed, narrationEnabled, captionsEnabled}), data};
})();
