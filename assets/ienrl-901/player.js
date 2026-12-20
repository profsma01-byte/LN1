(() => {
  'use strict';
  const data = window.IENRL_LECTURE;
  if (!data) return;
  const video = document.querySelector('#lecture-video');
  const chapters = document.querySelector('#chapters');
  const current = document.querySelector('#current-chapter');
  const status = document.querySelector('#player-status');
  let active = -1;
  let cursor = 0;
  const pad = (value) => String(value).padStart(2, '0');
  const time = (value) => `${Math.floor(value / 3600)}:${pad(Math.floor(value / 60) % 60)}:${pad(Math.floor(value % 60))}`;
  const list = data.scenes.map((scene) => {
    const start = cursor;
    cursor += scene.duration_seconds;
    return {scene, start};
  });
  list.forEach(({scene, start}, index) => {
    const li = document.createElement('li');
    const button = document.createElement('button');
    button.type = 'button';
    button.innerHTML = `<span class="chapter-number">${pad(scene.id)}</span><span></span><span class="chapter-time">${time(start)}</span>`;
    button.children[1].textContent = scene.title;
    button.setAttribute('aria-label', `Scene ${scene.id}: ${scene.title}, ${time(start)}`);
    button.addEventListener('click', () => {
      if (video.readyState === 0) video.load();
      video.currentTime = start;
      update(start);
      video.play().catch(() => { /* The native controls remain available if playback is blocked. */ });
    });
    li.append(button);
    chapters.append(li);
  });
  function update(seconds = video.currentTime) {
    let next = 0;
    for (let index = 0; index < list.length; index += 1) if (seconds >= list[index].start) next = index;
    if (next === active) return;
    active = next;
    [...chapters.querySelectorAll('button')].forEach((button, index) => button.setAttribute('aria-current', String(index === active)));
    current.textContent = `${pad(active + 1)} / 16 — ${list[active].scene.title}`;
  }
  video.addEventListener('timeupdate', () => update());
  video.addEventListener('loadedmetadata', () => update());
  video.addEventListener('error', () => {
    status.hidden = false;
    status.textContent = 'The video could not load in this browser. Download the MP4 to play it locally.';
  });
  update(0);
})();
