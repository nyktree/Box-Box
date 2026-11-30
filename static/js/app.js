document.addEventListener('DOMContentLoaded', () => {
  const button = document.querySelector('.menu-toggle');
  const sidebar = document.querySelector('.sidebar');
  if (button && sidebar) {
    button.addEventListener('click', () => {
      const open = sidebar.classList.toggle('open');
      button.setAttribute('aria-expanded', String(open));
      button.setAttribute('aria-label', open ? 'Fechar menu' : 'Abrir menu');
    });
    document.addEventListener('click', (event) => {
      if (innerWidth <= 820 && sidebar.classList.contains('open') && !sidebar.contains(event.target) && event.target !== button) {
        sidebar.classList.remove('open');
        button.setAttribute('aria-expanded', 'false');
      }
    });
  }

  const digits = (value, limit) => value.replace(/\D/g, '').slice(0, limit);
  const formatCpf = (value) => {
    const number = digits(value, 11);
    return number.replace(/^(\d{3})(\d)/, '$1.$2').replace(/^(\d{3})\.(\d{3})(\d)/, '$1.$2.$3').replace(/(\d{3})(\d{1,2})$/, '$1-$2');
  };
  const formatPhone = (value) => {
    const number = digits(value, 11);
    if (number.length <= 10) return number.replace(/^(\d{2})(\d)/, '($1) $2').replace(/(\d{4})(\d)/, '$1-$2');
    return number.replace(/^(\d{2})(\d)/, '($1) $2').replace(/(\d{5})(\d)/, '$1-$2');
  };
  document.querySelectorAll('[data-mask]').forEach((input) => {
    const applyMask = () => { input.value = input.dataset.mask === 'cpf' ? formatCpf(input.value) : formatPhone(input.value); };
    input.addEventListener('input', applyMask);
    applyMask();
  });

  document.querySelectorAll('form[data-confirm]').forEach((form) => form.addEventListener('submit', (event) => {
    if (!window.confirm(form.dataset.confirm)) event.preventDefault();
  }));
  document.querySelectorAll('.customer-folder[data-dialog]').forEach((folder) => folder.addEventListener('click', () => {
    document.getElementById(folder.dataset.dialog)?.showModal();
  }));
  document.querySelectorAll('.customer-orders-dialog').forEach((dialog) => {
    dialog.querySelector('.dialog-close')?.addEventListener('click', () => dialog.close());
    dialog.addEventListener('click', (event) => { if (event.target === dialog) dialog.close(); });
  });
});
