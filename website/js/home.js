const menu = document.querySelector('.menu');
const nav = document.querySelector('#navigation');
const masthead = document.querySelector('.masthead');

function setMenu(open) {
  menu.setAttribute('aria-expanded', String(open));
}

menu.hidden = false;
menu.addEventListener('click', () => setMenu(menu.getAttribute('aria-expanded') !== 'true'));
nav.addEventListener('click', () => setMenu(false));
masthead.addEventListener('keydown', event => {
  if (event.key === 'Escape' && menu.getAttribute('aria-expanded') === 'true') {
    setMenu(false);
    menu.focus();
  }
});
masthead.addEventListener('focusout', event => {
  if (!masthead.contains(event.relatedTarget)) setMenu(false);
});

const controls = document.querySelector('#controls');
const count = document.querySelector('#count');
const limit = document.querySelector('#limit');
const feed = document.querySelector('#feed');
const landscape = feed.querySelector('.land');
const reminder = document.querySelector('#pause');
const closed = document.querySelector('#closed');
const statusText = document.querySelector('#status');
const advance = document.querySelector('#advance');
const jump = document.querySelector('#jump');
const reset = document.querySelector('#reset');

let watched = 0;
let target = Number(controls.querySelector('input:checked').value);

// Keep the primary action focused as it changes from scrolling to leaving the feed.
function render() {
  const paused = watched === target;
  const finished = watched > target;
  feed.hidden = paused || finished;
  reminder.hidden = !paused;
  closed.hidden = !finished;
  jump.setAttribute('aria-disabled', String(watched >= target - 1));

  if (finished) {
    advance.textContent = 'Try again';
    statusText.textContent = 'Feed closed. Back to the sketchbook.';
  } else if (paused) {
    document.querySelector('#pause-count').textContent = target + ' reels today';
    advance.textContent = 'OK, I’ll close this';
    statusText.textContent = 'Limit reached. ' + target + ' reels today. You said you wanted to finish your sketchbook.';
  } else {
    count.textContent = watched;
    limit.textContent = target;
    feed.dataset.scene = watched % 4;
    advance.textContent = 'Next reel';
    statusText.textContent = watched + ' of ' + target + ' videos counted.';
    landscape.classList.remove('enter');
    if (watched) requestAnimationFrame(() => landscape.classList.add('enter'));
  }
}

function restart() {
  watched = 0;
  render();
}

controls.addEventListener('change', event => {
  target = Number(event.target.value);
  restart();
});
advance.addEventListener('click', () => {
  watched = watched > target ? 0 : watched + 1;
  render();
});
jump.addEventListener('click', () => {
  if (watched >= target - 1) return;
  watched = target - 1;
  advance.focus({ preventScroll: true });
  render();
});
reset.addEventListener('click', restart);

render();
controls.hidden = false;
