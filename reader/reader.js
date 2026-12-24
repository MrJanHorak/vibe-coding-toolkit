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
input.addEventListener('keydown', event => {
  if (event.key === 'Escape') {input.value = ''; search();}
  if (event.key === 'Enter') results.firstChild?.focus();
});
const directory = document.querySelector('#directory');
if (directory) {
  for (const [name, filter] of [
    ['The eight chapters', /^guides\/0/], ['Side paths and projects', /^guides\/[^0]/],
    ['Examples', /^examples\//], ['Templates and checklists', /^(templates|checklists)\//],
    ['Resources', /^resources\//]
  ]) {
    const section = document.createElement('details');
    const label = document.createElement('summary');
    label.textContent = name;
    section.open = name === 'The eight chapters';
    section.append(label, ...window.lessons.filter(([path]) => filter.test(path)).map(lessonLink));
    directory.append(section);
  }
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
if (document.querySelector('.mermaid')) {
  import('https://cdn.jsdelivr.net/npm/mermaid@13/dist/mermaid.esm.min.mjs').then(async ({default: mermaid}) => {
    mermaid.initialize({startOnLoad:false,securityLevel:'strict',theme:'neutral'});
    for (const [i, block] of [...document.querySelectorAll('.mermaid')].entries()) {
      const {svg} = await mermaid.render('figure'+i,block.textContent);
      block.innerHTML = svg;
    }
  }).catch(() => {
    for (const el of document.querySelectorAll('.mermaid')) {
      if (el.querySelector('svg')) continue;
      const details=document.createElement('details');
      const label=document.createElement('summary');
      label.textContent='Diagram offline · show text version';
      el.replaceWith(details);
      details.append(label,el);
    }
  });
}