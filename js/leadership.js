(() => {
  const { apiFetch, el, showToast } = window.PortfolioApp;

  function renderGuestbook(notes) {
    const list = document.getElementById('guestbook-list');
    if (!list) return;
    list.replaceChildren();

    if (!notes.length) {
      list.appendChild(el('p', 'muted-note', 'No notes yet. Leave the first visitor note below.'));
      return;
    }

    notes.forEach((item) => {
      const card = el('article', 'guestbook-item');

      const head = el('div', 'guestbook-head');
      const who = el('div');
      who.appendChild(el('span', 'guestbook-author', item.author));
      who.appendChild(el('span', 'guestbook-role', ` · ${item.role_or_org}`));

      head.appendChild(who);
      head.appendChild(el('span', 'guestbook-date', item.created_at));
      card.appendChild(head);

      card.appendChild(el('p', '', item.note));
      list.appendChild(card);
    });
  }

  async function initLeadership() {
    const leadershipEl = document.getElementById('leadership-list');
    const codingEl = document.getElementById('coding-profiles-list');
    const form = document.getElementById('guestbook-form');
    const submitBtn = document.getElementById('guestbook-submit');

    try {
      const [leadData, notes] = await Promise.all([
        apiFetch('/api/leadership'),
        apiFetch('/api/guestbook'),
      ]);

      if (leadershipEl) {
        leadershipEl.replaceChildren();
        leadData.leadership.forEach((item) => {
          const row = el('article', 'compact-item');
          row.appendChild(el('div', 'item-meta', item.period));
          row.appendChild(el('h3', '', item.role));
          row.appendChild(el('p', '', item.highlights));
          leadershipEl.appendChild(row);
        });
      }

      if (codingEl) {
        codingEl.replaceChildren();
        leadData.coding_profiles.forEach((prof) => {
          const li = el('li');
          const key = el('span', 'fact-key', prof.platform);
          const a = el('a', 'text-link', `${prof.handle} ↗`);
          a.href = prof.url;
          a.target = '_blank';
          a.rel = 'noopener noreferrer';
          li.appendChild(key);
          li.appendChild(a);
          codingEl.appendChild(li);
        });
      }

      renderGuestbook(notes);
    } catch (err) {
      if (leadershipEl) leadershipEl.textContent = `Could not load leadership data: ${err.message}`;
    }

    if (form) {
      form.addEventListener('submit', async (event) => {
        event.preventDefault();
        const author = (document.getElementById('gb-author')?.value || '').trim();
        const role = (document.getElementById('gb-role')?.value || '').trim();
        const note = (document.getElementById('gb-note')?.value || '').trim();

        if (submitBtn) submitBtn.disabled = true;
        try {
          await apiFetch('/api/guestbook', {
            method: 'POST',
            body: JSON.stringify({
              author,
              role_or_org: role || 'Visitor',
              note,
            }),
          });
          form.reset();
          const updated = await apiFetch('/api/guestbook');
          renderGuestbook(updated);
          showToast('Visitor note saved to SQLite.');
        } catch (err) {
          showToast(err.message);
        } finally {
          if (submitBtn) submitBtn.disabled = false;
        }
      });
    }
  }

  initLeadership();
})();
