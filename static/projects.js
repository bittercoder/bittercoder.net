// Open a project tile as a popup. Modified clicks (new tab) still follow the link.
document.querySelectorAll('[data-dialog]').forEach(card => card.addEventListener('click', e => {
  const dialog = document.getElementById(card.dataset.dialog);
  if (!dialog.showModal || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
  e.preventDefault();
  dialog.showModal();
  dialog.scrollTop = 0;
}));
// A click on the backdrop lands on the dialog itself, outside its box.
document.querySelectorAll('dialog').forEach(d => d.addEventListener('click', e => {
  const r = d.getBoundingClientRect();
  if (e.target === d && (e.clientX < r.left || e.clientX > r.right || e.clientY < r.top || e.clientY > r.bottom)) d.close();
}));
