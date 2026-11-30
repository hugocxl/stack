// Design system runtime: wires .ds-code copy buttons.
document.addEventListener('click', async event => {
  const button = event.target.closest('.ds-code button');
  if (!button) return;
  try {
    await navigator.clipboard.writeText(button.closest('.ds-code').querySelector('pre').textContent);
    button.textContent = 'Copied';
  } catch {
    button.textContent = 'Select to copy';
  }
  setTimeout(() => { button.textContent = 'Copy' }, 1600);
});

// The fixed bar shows its hairline once the page has scrolled under it.
const masthead = document.querySelector('body > .ds-masthead');
if (masthead) {
  const mark = () => masthead.toggleAttribute('data-scrolled', scrollY > 0);
  mark();
  addEventListener('scroll', mark, { passive: true });
}

// Bar menus close on a click outside them and on Escape, which returns focus to their summary.
document.addEventListener('click', event => {
  for (const menu of document.querySelectorAll('.ds-menu[open]')) if (!menu.contains(event.target)) menu.open = false;
});
document.addEventListener('keydown', event => {
  if (event.key !== 'Escape') return;
  for (const menu of document.querySelectorAll('.ds-menu[open]')) { menu.open = false; menu.querySelector('summary').focus(); }
});
