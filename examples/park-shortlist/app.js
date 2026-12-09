// Fictional practice data only. Browser storage is not private or shared between devices.
const storageKey = 'fictional-park-shortlist-v1';
const buttons = [...document.querySelectorAll('[data-park]')];
const status = document.querySelector('#status');
const validIds = new Set(buttons.map((button) => button.dataset.park));
let selected = new Set();

// Each button's label says what it will do next ("Add..." or "Remove...").
// Because the label changes, the button doesn't also use aria-pressed;
// a screen reader would otherwise announce both the new label and a pressed state.
function parkName(button) {
  return button.closest('li').querySelector('h2').textContent;
}

function updateButtons() {
  for (const button of buttons) {
    const name = parkName(button);
    button.textContent = selected.has(button.dataset.park)
      ? `Remove ${name} from shortlist`
      : `Add ${name} to shortlist`;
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
    const name = parkName(button);
    const added = !selected.has(id);
    if (added) selected.add(id);
    else selected.delete(id);
    updateButtons();
    try {
      localStorage.setItem(storageKey, JSON.stringify([...selected]));
      status.textContent = `${name} ${added ? 'added to' : 'removed from'} your shortlist in this browser.`;
    } catch {
      status.textContent = `${name} ${added ? 'added to' : 'removed from'} your shortlist for this visit, but it could not be saved in this browser.`;
    }
  });
}
