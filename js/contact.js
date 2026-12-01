(() => {
  const { apiFetch, el, copyText, showToast } = window.PortfolioApp;

  function renderInbox(messages) {
    const inbox = document.getElementById('contact-inbox');
    if (!inbox) return;
    inbox.replaceChildren();

    if (!messages.length) {
      inbox.appendChild(el('p', 'muted-note', 'No messages stored in the local database yet.'));
      return;
    }

    messages.forEach((msg) => {
      const card = el('article', 'inbox-item');
      card.appendChild(el('div', 'item-meta', `${msg.name} <${msg.email}> · ${msg.created_at}`));
      card.appendChild(el('h4', '', msg.subject));
      card.appendChild(el('p', '', msg.message));
      inbox.appendChild(card);
    });
  }

  async function initContact() {
    const detailsList = document.getElementById('contact-details-list');
    const copyBtn = document.getElementById('contact-copy-email');
    const form = document.getElementById('contact-form');
    const submitBtn = document.getElementById('contact-submit');
    const banner = document.getElementById('contact-confirmation');
    const toggleInboxBtn = document.getElementById('toggle-inbox-btn');
    const inboxEl = document.getElementById('contact-inbox');

    try {
      const profile = await apiFetch('/api/profile');
      if (detailsList) {
        detailsList.replaceChildren();

        const emailLi = el('li');
        emailLi.appendChild(el('span', 'fact-key', 'Email'));
        const emailLink = el('a', 'text-link', profile.email);
        emailLink.href = `mailto:${profile.email}`;
        emailLi.appendChild(emailLink);
        detailsList.appendChild(emailLi);

        const phoneLi = el('li');
        phoneLi.appendChild(el('span', 'fact-key', 'Phone'));
        const phoneLink = el('a', 'text-link', profile.phone);
        phoneLink.href = 'tel:+918925745390';
        phoneLi.appendChild(phoneLink);
        detailsList.appendChild(phoneLi);

        const locLi = el('li');
        locLi.appendChild(el('span', 'fact-key', 'Location'));
        locLi.appendChild(el('span', 'fact-val', profile.location));
        detailsList.appendChild(locLi);

        const linkedin = profile.profiles.find((p) => p.platform === 'LinkedIn');
        if (linkedin) {
          const li = el('li');
          li.appendChild(el('span', 'fact-key', 'LinkedIn'));
          const a = el('a', 'text-link', `${linkedin.handle} ↗`);
          a.href = linkedin.url;
          a.target = '_blank';
          a.rel = 'noopener noreferrer';
          li.appendChild(a);
          detailsList.appendChild(li);
        }
      }

      if (copyBtn) {
        copyBtn.addEventListener('click', async () => {
          await copyText(profile.email);
          showToast(`Copied ${profile.email}`);
        });
      }
    } catch (err) {
      if (detailsList) detailsList.textContent = `Unable to load contact details: ${err.message}`;
    }

    if (form) {
      form.addEventListener('submit', async (event) => {
        event.preventDefault();
        const name = (document.getElementById('contact-name')?.value || '').trim();
        const email = (document.getElementById('contact-email')?.value || '').trim();
        const subject = (document.getElementById('contact-subject')?.value || '').trim();
        const message = (document.getElementById('contact-message')?.value || '').trim();

        if (submitBtn) submitBtn.disabled = true;
        try {
          const saved = await apiFetch('/api/contact', {
            method: 'POST',
            body: JSON.stringify({ name, email, subject, message }),
          });
          form.reset();
          if (banner) {
            banner.textContent = `Message #${saved.id} saved (${saved.created_at}). Thank you, ${saved.name}.`;
            banner.hidden = false;
          }
          showToast('Message saved to SQLite database.');
          if (inboxEl && !inboxEl.hidden) {
            const messages = await fetchInbox();
            renderInbox(messages);
          }
        } catch (err) {
          showToast(err.message);
        } finally {
          if (submitBtn) submitBtn.disabled = false;
        }
      });
    }

    const ADMIN_KEY = 'akshith_admin_token';

    function fetchInbox() {
      let token = sessionStorage.getItem(ADMIN_KEY);
      if (!token) {
        token = window.prompt('Enter the admin token to view stored messages:') || '';
        if (!token) throw new Error('Admin token is required.');
        sessionStorage.setItem(ADMIN_KEY, token);
      }
      return apiFetch('/api/contact/messages', { headers: { 'X-Admin-Token': token } }).catch((err) => {
        sessionStorage.removeItem(ADMIN_KEY);
        throw err;
      });
    }

    if (toggleInboxBtn && inboxEl) {
      toggleInboxBtn.addEventListener('click', async () => {
        const opening = inboxEl.hidden;
        if (opening) {
          try {
            const messages = await fetchInbox();
            renderInbox(messages);
          } catch (err) {
            showToast(err.message);
            return;
          }
        }
        inboxEl.hidden = !opening;
        toggleInboxBtn.textContent = opening ? 'Hide Stored Messages' : 'View Stored Messages (Admin)';
      });
    }
  }

  initContact();
})();
