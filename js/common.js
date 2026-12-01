(() => {
  const root = document.documentElement;
  const THEME_KEY = 'akshith_portfolio_theme';

  function applyTheme(theme) {
    const btn = document.getElementById('theme-toggle');
    if (theme === 'dark') {
      root.setAttribute('data-theme', 'dark');
      if (btn) btn.textContent = 'Light';
    } else {
      root.removeAttribute('data-theme');
      if (btn) btn.textContent = 'Dark';
    }
  }

  const savedTheme = localStorage.getItem(THEME_KEY);
  applyTheme(savedTheme === 'dark' ? 'dark' : 'light');

  const themeBtn = document.getElementById('theme-toggle');
  if (themeBtn) {
    themeBtn.addEventListener('click', () => {
      const next = root.getAttribute('data-theme') === 'dark' ? 'light' : 'dark';
      applyTheme(next);
      localStorage.setItem(THEME_KEY, next);
    });
  }

  // Mobile menu toggle
  const navToggle = document.getElementById('nav-toggle');
  const mainNav = document.getElementById('main-nav');
  if (navToggle && mainNav) {
    navToggle.addEventListener('click', () => {
      const open = !mainNav.classList.contains('is-open');
      mainNav.classList.toggle('is-open', open);
      navToggle.setAttribute('aria-expanded', String(open));
    });

    document.addEventListener('keydown', (e) => {
      if (e.key === 'Escape' && mainNav.classList.contains('is-open')) {
        mainNav.classList.remove('is-open');
        navToggle.setAttribute('aria-expanded', 'false');
      }
    });
  }

  // Highlight active navigation link based on body[data-page]
  const currentPage = document.body.dataset.page || 'home';
  document.querySelectorAll('.nav-link').forEach((link) => {
    if (link.dataset.page === currentPage) {
      link.classList.add('active');
      link.setAttribute('aria-current', 'page');
    }
  });

  // Safe DOM helper
  function el(tag, className, text) {
    const node = document.createElement(tag);
    if (className) node.className = className;
    if (text !== undefined && text !== null) node.textContent = String(text);
    return node;
  }

  // Toast notification
  let toastTimer = null;
  function showToast(message) {
    const toast = document.getElementById('toast');
    if (!toast) return;
    toast.textContent = message;
    toast.hidden = false;
    window.clearTimeout(toastTimer);
    toastTimer = window.setTimeout(() => {
      toast.hidden = true;
    }, 3000);
  }

  // Fetch JSON helper
  async function apiFetch(url, options = {}) {
    const headers = Object.assign(
      { 'Content-Type': 'application/json' },
      options.headers || {}
    );
    const resp = await fetch(url, Object.assign({}, options, { headers }));
    const data = await resp.json().catch(() => ({}));
    if (!resp.ok) {
      const detail = data.detail || `Request failed (${resp.status})`;
      throw new Error(typeof detail === 'string' ? detail : JSON.stringify(detail));
    }
    return data;
  }

  // Copy email helper
  async function copyText(value) {
    if (navigator.clipboard && navigator.clipboard.writeText) {
      await navigator.clipboard.writeText(value);
      return;
    }
    const ta = document.createElement('textarea');
    ta.value = value;
    ta.style.position = 'fixed';
    ta.style.left = '-9999px';
    document.body.appendChild(ta);
    ta.select();
    document.execCommand('copy');
    document.body.removeChild(ta);
  }

  // Record page view in SQLite via FastAPI
  async function trackPageView() {
    const counterEl = document.getElementById('footer-view-count');
    try {
      const res = await apiFetch('/api/analytics/view', {
        method: 'POST',
        body: JSON.stringify({ page: currentPage }),
      });
      if (counterEl && typeof res.total_views === 'number') {
        counterEl.textContent = `${res.total_views} total site views`;
      }
    } catch {
      if (counterEl) counterEl.textContent = '';
    }
  }

  const yearEl = document.getElementById('footer-year');
  if (yearEl) {
    yearEl.textContent = String(new Date().getFullYear());
  }

  window.PortfolioApp = {
    el,
    apiFetch,
    showToast,
    copyText,
    currentPage,
  };

  trackPageView();
})();
