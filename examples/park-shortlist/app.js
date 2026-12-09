// Fictional practice data only. Browser storage is not private or shared between devices.
const storageKey = 'fictional-park-shortlist-v1';
const buttons = [...document.querySelectorAll('[data-park]')];
const status = document.querySelector('#status');
const validIds = new Set(buttons.map((button) => button.dataset.park));
let selected = new Set();

function updateButtons() {
  for (const button of buttons) {
    const active = selected.has(button.dataset.park);
    const name = button.dataset.park === 'maple' ? 'Maple Meadow' : button.dataset.park === 'river' ? 'River Walk' : 'Oak Grove';
    button.setAttribute('aria-pressed', String(active));
    button.textContent = `${active ? 'Remove' : 'Add'} ${name} ${active ? 'from' : 'to'} shortlist`;
  }
}

try {
  const saved = JSON.parse(localStorage.getItem(storageKey) || '[]');
  if (Array.isArray(saved)) selected = new Set(saved.filter((id) => validIds.has(id)));
  else status.textContent = 'Saved choices were not in the expected format; starting with none.';
} catch {
  status.textContent = 'Saved choices could not be read. You can try selecting parks for this visit.';
}
updateButtons();

for (const button of buttons) {
  button.addEventListener('click', () => {
    const id = button.dataset.park;
    selected.has(id) ? selected.delete(id) : selected.add(id);
    updateButtons();
    try {
      localStorage.setItem(storageKey, JSON.stringify([...selected]));
      status.textContent = 'Shortlist updated in this browser.';
    } catch {
      status.textContent = 'Choice updated for this visit, but could not be saved in this browser.';
    }
  });
}
