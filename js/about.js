(() => {
  const { apiFetch, el } = window.PortfolioApp;

  async function initAbout() {
    const leadEl = document.getElementById('about-lead');
    const storyEl = document.getElementById('about-paragraphs');
    const focusEl = document.getElementById('about-focus-areas');
    const courseworkEl = document.getElementById('about-coursework');

    try {
      const data = await apiFetch('/api/about');
      if (leadEl) leadEl.textContent = data.lead;

      if (storyEl) {
        storyEl.replaceChildren();
        data.paragraphs.forEach((text) => {
          storyEl.appendChild(el('p', '', text));
        });
      }

      if (focusEl) {
        focusEl.replaceChildren();
        data.focus_areas.forEach((area) => {
          const card = el('article', 'focus-item');
          card.appendChild(el('h3', '', area.title));
          card.appendChild(el('p', '', area.summary));
          const link = el('a', 'text-link', `${area.related_label} →`);
          link.href = area.related_page;
          card.appendChild(link);
          focusEl.appendChild(card);
        });
      }

      if (courseworkEl) {
        courseworkEl.replaceChildren();
        data.coursework.forEach((course) => {
          courseworkEl.appendChild(el('span', 'tag', course));
        });
      }
    } catch (err) {
      if (storyEl) storyEl.textContent = `Unable to load about page: ${err.message}`;
    }
  }

  initAbout();
})();
