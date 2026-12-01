(() => {
  const { apiFetch, el, copyText, showToast } = window.PortfolioApp;

  async function initHome() {
    const heroHeadline = document.getElementById('hero-headline');
    const heroSummary = document.getElementById('hero-summary');
    const heroLinks = document.getElementById('hero-profile-links');
    const copyEmailBtn = document.getElementById('home-copy-email');
    const expPreview = document.getElementById('home-experience-preview');
    const projPreview = document.getElementById('home-projects-preview');
    const statsList = document.getElementById('home-live-stats');

    try {
      const [profile, expData, projData] = await Promise.all([
        apiFetch('/api/profile'),
        apiFetch('/api/experience'),
        apiFetch('/api/projects'),
      ]);

      if (heroHeadline) heroHeadline.textContent = profile.headline;
      if (heroSummary) heroSummary.textContent = profile.summary;

      if (copyEmailBtn) {
        copyEmailBtn.addEventListener('click', async () => {
          await copyText(profile.email);
          showToast(`Copied ${profile.email}`);
        });
      }

      if (heroLinks) {
        heroLinks.replaceChildren();
        profile.profiles.forEach((item) => {
          const link = el('a', '', item.platform);
          link.href = item.url;
          link.target = '_blank';
          link.rel = 'noopener noreferrer';
          heroLinks.appendChild(link);
        });
      }

      if (expPreview) {
        expPreview.replaceChildren();
        expData.items.forEach((exp) => {
          const item = el('article', 'compact-item');
          item.appendChild(el('div', 'item-meta', `${exp.organization} · ${exp.period}`));
          item.appendChild(el('h3', '', exp.role));
          item.appendChild(el('p', '', exp.bullets[0]));
          expPreview.appendChild(item);
        });
      }

      if (projPreview) {
        projPreview.replaceChildren();
        projData.items.slice(0, 3).forEach((proj) => {
          const item = el('article', 'compact-item');
          item.appendChild(el('div', 'item-meta', proj.status));
          item.appendChild(el('h3', '', proj.title));
          item.appendChild(el('p', '', proj.summary));
          projPreview.appendChild(item);
        });
      }

      if (statsList && profile.stats) {
        statsList.replaceChildren();
        const rows = [
          ['Degree', 'B.Tech CSE, VIT Chennai (2027)'],
          ['CGPA', '8.08 / 10'],
          ['Location', profile.location],
          ['Site Views (SQLite)', String(profile.stats.total_page_views)],
          ['Resume Downloads', String(profile.stats.resume_downloads)],
          ['Project Appreciations', String(profile.stats.total_project_likes)],
        ];
        rows.forEach(([k, v]) => {
          const li = el('li');
          li.appendChild(el('span', 'fact-key', k));
          li.appendChild(el('span', 'fact-val', v));
          statsList.appendChild(li);
        });
      }
    } catch (err) {
      if (expPreview) expPreview.textContent = `Could not load portfolio data: ${err.message}`;
    }
  }

  initHome();
})();
