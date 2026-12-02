// Night is the default: <html> carries no data-theme. Paper sets data-theme="light". A choice made
// with a [data-ds-theme] button is kept in localStorage under ds-theme and always wins; the
// system appearance never switches a page to Paper on its own.
function storedTheme() {
  try {
    return localStorage.getItem('ds-theme');
  } catch {
    return null;
  }
}
function applyTheme(theme = storedTheme()) {
  if (theme === 'light') document.documentElement.dataset.theme = 'light';
  else delete document.documentElement.dataset.theme;
}
applyTheme();

document.addEventListener('click', event => {
  if (!event.target.closest('[data-ds-theme]')) return;
  const next = document.documentElement.dataset.theme === 'light' ? 'dark' : 'light';
  try {
    localStorage.setItem('ds-theme', next);
  } catch {
    // Storage can be unavailable; the choice then lasts for this page only.
  }
  applyTheme(next);
});
