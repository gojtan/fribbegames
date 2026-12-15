// Mobile navigation.
const menu = document.querySelector('.menu');

if (menu) {
  menu.addEventListener('click', () => {
    const open = document.querySelector('.navlinks').classList.toggle('open');
    menu.setAttribute('aria-expanded', String(open));
    menu.textContent = open ? 'Close ✕' : 'Menu ☰';
  });
}

// Prepare an email in the visitor's email application.
// The website does not submit or store the message.
const form = document.querySelector('#support-form');

if (form) {
  form.addEventListener('submit', (event) => {
    event.preventDefault();

    const data = new FormData(form);
    const subject = `${data.get('topic')} — ${data.get('game')}`;
    const body = [
      `Game: ${data.get('game')}`,
      `Topic: ${data.get('topic')}`,
      `Device / Android version: ${data.get('device')}`,
      '',
      data.get('message'),
      '',
    ].join('\n');

    window.location.href =
      'mailto:fribbegames@outlook.com?subject=' +
      encodeURIComponent(subject) +
      '&body=' +
      encodeURIComponent(body);

    document.querySelector('#form-status').textContent =
      'Your email app should open with your message. ' +
      'If it does not, email fribbegames@outlook.com directly. ' +
      'Your request is sent only when you press Send in your email app.';
  });
}

// Beta applications use the same email handoff as player support.
const betaForm = document.querySelector('#beta-form');

if (betaForm) {
  betaForm.addEventListener('submit', (event) => {
    event.preventDefault();

    const data = new FormData(betaForm);
    const subject = 'Beta tester application';
    const body = [
      `Name: ${data.get('name') || '(not provided)'}`,
      `Google Play email: ${data.get('email')}`,
      'Testing interest: Upcoming FribbeGames titles',
      `Device / Android version: ${data.get('device')}`,
      '',
      data.get('message') || '',
      '',
    ].join('\n');

    window.location.href =
      'mailto:fribbegames@outlook.com?subject=' +
      encodeURIComponent(subject) +
      '&body=' +
      encodeURIComponent(body);

    document.querySelector('#beta-status').textContent =
      'Your email app should open with your application. Send the email there to apply. ' +
      'If it does not open, email fribbegames@outlook.com with your details. ' +
      'Your application has not been submitted by this website.';
  });
}

// Filter the list by category (games or apps), release status and game type.
const filters = document.querySelector('#game-filters');

if (filters) {
  const games = [...document.querySelectorAll('.game[data-status]')];
  const chips = [...filters.querySelectorAll('.chip')];
  const statusText = document.querySelector('#filter-status');
  const empty = document.querySelector('#games-empty');
  const active = { kind: 'all', status: 'all', type: 'all' };
  const kindOf = (game) => game.dataset.kind || 'game';

  const matches = (game, f) =>
    (f.kind === 'all' || kindOf(game) === f.kind) &&
    (f.status === 'all' || game.dataset.status === f.status) &&
    (f.type === 'all' || game.dataset.type.split(' ').includes(f.type));

  const apply = () => {
    let shown = 0;
    games.forEach((game) => {
      const visible = matches(game, active);
      game.hidden = !visible;
      if (visible) shown += 1;
    });

    chips.forEach((chip) => {
      const kind = chip.dataset.filter;
      const value = chip.dataset.value;
      chip.setAttribute('aria-pressed', String(active[kind] === value));
      const count = games.filter((game) => matches(game, { ...active, [kind]: value })).length;
      chip.dataset.count = count;
      chip.classList.toggle('is-empty', count === 0 && value !== 'all');
    });

    statusText.textContent = `Showing ${shown} of ${games.length}`;
    empty.hidden = shown !== 0;
  };

  chips.forEach((chip) => {
    chip.addEventListener('click', () => {
      active[chip.dataset.filter] = chip.dataset.value;
      apply();
    });
  });

  document.querySelector('#filter-reset').addEventListener('click', () => {
    active.kind = 'all';
    active.status = 'all';
    active.type = 'all';
    apply();
  });

  filters.hidden = false;
  apply();
}

// Keep the hero counts in sync with the list. Game counts leave out apps.
document.querySelectorAll('[data-stat]').forEach((stat) => {
  const count = document.querySelectorAll(`.game[data-status="${stat.dataset.stat}"]:not([data-kind="app"])`).length;
  if (count) stat.textContent = count;
});
document.querySelectorAll('[data-stat-kind]').forEach((stat) => {
  const count = document.querySelectorAll(`.game[data-kind="${stat.dataset.statKind}"]`).length;
  if (count) stat.textContent = count;
});

// Game pages: screenshot arrows and a still trailer for reduced motion.
document.querySelectorAll('.gp-arrow').forEach((arrow) => {
  arrow.addEventListener('click', () => {
    const strip = arrow.closest('.gp-band').querySelector('.gp-shots');
    strip.scrollBy({ left: Number(arrow.dataset.dir) * strip.clientWidth * 0.8, behavior: 'smooth' });
  });
});

if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) {
  document.querySelectorAll('.gp-phone video').forEach((video) => {
    video.removeAttribute('autoplay');
    video.pause();
    video.controls = true;
  });
}
