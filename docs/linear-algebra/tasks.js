'use strict';

for (const sheet of document.querySelectorAll('.task-sheet')) {
  const input = sheet.querySelector('input[type=file]');
  const viewer = sheet.querySelector('iframe');
  const link = sheet.querySelector('[data-open]');
  const status = sheet.querySelector('[data-status]');
  let currentUrl;

  input.addEventListener('change', () => {
    const file = input.files[0];
    if (currentUrl) {
      viewer.removeAttribute('src');
      link.removeAttribute('href');
      URL.revokeObjectURL(currentUrl);
      currentUrl = undefined;
    }
    viewer.hidden = true;
    link.hidden = true;
    status.textContent = '';
    if (!file) return;
    if (!file.name.toLowerCase().endsWith('.pdf')) {
      status.textContent = 'Выберите файл с расширением .pdf.';
      return;
    }
    currentUrl = URL.createObjectURL(new Blob([file], { type: 'application/pdf' }));
    viewer.src = currentUrl;
    link.href = currentUrl;
    link.hidden = false;
    viewer.hidden = false;
    status.textContent = `Открыт файл ${file.name}`;
  });
}
