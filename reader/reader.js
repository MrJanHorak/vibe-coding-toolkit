const root = document.body.dataset.root;
const input = document.querySelector('#find');
const results = document.querySelector('#results');
const countResults = document.querySelector('#countResults');
function lessonLink([path, title]) {
  const a = document.createElement('a');
  a.href = root + path;
  a.textContent = title;
  return a;
}
function search() {
  const words = input.value.toLowerCase().trim().split(/\s+/).filter(Boolean);
  results.replaceChildren();
  results.hidden = !words.length;
  countResults.textContent = '';
  if (results.hidden) return;
  const matches = window.lessons.filter(([, , text]) =>
    words.every(word => text.toLowerCase().includes(word)));
  const rank = ([, title]) => words.filter(w => title.toLowerCase().includes(w)).length;
  matches.sort((a,b) => rank(b) - rank(a));
  countResults.textContent = matches.length ? matches.length + ' matches' : 'No matches. Try a shorter phrase.';
  results.append(...matches.map(lessonLink));
}
input.addEventListener('input', search);
input.closest('.search').addEventListener('keydown', event => {
  if (event.key === 'Escape') {input.value = ''; search(); input.focus();}
  if (event.target === input && event.key === 'Enter') results.firstChild?.focus();
});
// Ticks are saved by item text, so editing or reordering a list doesn't tick the wrong item.
const boxes = [...document.querySelectorAll('.task input')];
if (boxes.length) {
  const key = 'toolkit-ticks:' + location.pathname;
  const name = box => box.closest('li').textContent.trim();
  const note = document.createElement('p');
  const clear = document.createElement('button');
  const message = document.createElement('span');
  note.className = 'ticks';
  message.setAttribute('role', 'status');
  clear.type = 'button';
  clear.textContent = 'Clear all ticks';
  note.append(message, ' ', clear);
  document.querySelector('article > h2').before(note);
  const report = saved => {
    const done = boxes.filter(box => box.checked).length;
    message.textContent = `${done} of ${boxes.length} ticked. ` + (saved
      ? 'Your ticks stay in this browser.' : 'This browser can\'t save them for next time.');
    clear.hidden = !done;
  };
  const save = () => {
    try {
      localStorage.setItem(key, JSON.stringify(boxes.filter(box => box.checked).map(name)));
      report(true);
    } catch { report(false); }
  };
  try {
    const ticked = new Set(JSON.parse(localStorage.getItem(key)) || []);
    for (const box of boxes) box.checked = ticked.has(name(box));
    report(true);
  } catch { report(false); }
  for (const box of boxes) box.addEventListener('change', save);
  clear.addEventListener('click', () => {
    for (const box of boxes) box.checked = false;
    save();
    boxes[0].focus();
  });
}
const article = document.querySelector('article');
const headings = article?.querySelectorAll(':scope > h2[id]');
if (headings?.length >= 3) {
  const outline = document.createElement('details');
  outline.className = 'outline';
  const summary = document.createElement('summary');
  summary.textContent = 'On this page';
  outline.append(summary);
  for (const heading of headings) {
    const link = document.createElement('a');
    link.href = '#' + heading.id;
    link.textContent = heading.textContent;
    outline.append(link);
  }
  article.querySelector('h1').after(outline);
  const wide = matchMedia('(min-width: 1140px)');
  outline.open = wide.matches;
  wide.addEventListener('change', () => outline.open = wide.matches);
}
function reveal() {
  const target = document.getElementById(decodeURIComponent(location.hash.slice(1)));
  if (!target) return;
  for (let parent = target.parentElement; parent; parent = parent.parentElement) {
    if (parent.tagName === 'DETAILS') parent.open = true;
  }
  target.scrollIntoView();
}
window.addEventListener('hashchange', reveal);
reveal();
if (document.querySelector('.diagram')) {
  import('https://cdn.jsdelivr.net/npm/mermaid@13/dist/mermaid.esm.min.mjs').then(async ({default: mermaid}) => {
    mermaid.initialize({startOnLoad:false,securityLevel:'strict',theme:'neutral'});
    for (const [i, block] of [...document.querySelectorAll('.diagram')].entries()) {
      const {svg} = await mermaid.render('figure'+i,block.textContent);
      block.innerHTML = svg;
      // Keep labels readable on a phone. A wide diagram scrolls inside its own frame.
      const drawing = block.querySelector('svg');
      drawing.style.minWidth = Math.round(drawing.viewBox.baseVal.width * .7) + 'px';
      if (block.scrollWidth > block.clientWidth) {
        block.tabIndex = 0;
        block.setAttribute('role', 'region');
        block.setAttribute('aria-label', 'Diagram, scrolls sideways');
      }
    }
  }).catch(() => {
    for (const el of document.querySelectorAll('.diagram')) {
      if (el.querySelector('svg')) continue;
      const details=document.createElement('details');
      const label=document.createElement('summary');
      label.textContent='Diagram offline · show text version';
      el.replaceWith(details);
      details.append(label,el);
    }
  });
}