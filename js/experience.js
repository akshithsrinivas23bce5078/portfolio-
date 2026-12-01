(() => {
  const { apiFetch, el } = window.PortfolioApp;

  async function initExperience() {
    const container = document.getElementById('experience-list');
    if (!container) return;

    try {
      const data = await apiFetch('/api/experience');
      container.replaceChildren();

      data.items.forEach((exp) => {
        const row = el('article', 'dossier-row');

        const periodCol = el('div', 'dossier-period');
        periodCol.textContent = exp.period;
        row.appendChild(periodCol);

        const mainCol = el('div', 'dossier-main');
        mainCol.appendChild(el('h2', '', exp.role));
        mainCol.appendChild(el('p', 'dossier-org', exp.organization));

        const ul = el('ul', 'clean-bullets');
        exp.bullets.forEach((bullet) => {
          ul.appendChild(el('li', '', bullet));
        });
        mainCol.appendChild(ul);

        const skillsRow = el('div', 'tag-list');
        exp.skills.forEach((skill) => {
          skillsRow.appendChild(el('span', 'tag', skill));
        });
        mainCol.appendChild(skillsRow);

        if (exp.work_samples && exp.work_samples.length) {
          const samplesWrap = el('div', 'sample-links');
          exp.work_samples.forEach((sample) => {
            const link = el('a', 'sample-link', `${sample.label} ↗`);
            link.href = sample.url;
            link.target = '_blank';
            link.rel = 'noopener noreferrer';
            samplesWrap.appendChild(link);
          });
          mainCol.appendChild(samplesWrap);

          const toggleBtn = el('button', 'sample-notes-toggle', 'Read repository notes');
          toggleBtn.type = 'button';
          const notesList = el('ul', 'sample-notes-list');
          notesList.hidden = true;

          exp.work_samples.forEach((sample) => {
            const li = el('li');
            const strong = el('strong', '', `${sample.label}: `);
            li.appendChild(strong);
            li.appendChild(document.createTextNode(sample.note));
            notesList.appendChild(li);
          });

          toggleBtn.addEventListener('click', () => {
            const expanded = notesList.hidden;
            notesList.hidden = !expanded;
            toggleBtn.textContent = expanded ? 'Hide repository notes' : 'Read repository notes';
          });

          mainCol.appendChild(toggleBtn);
          mainCol.appendChild(notesList);
        }

        row.appendChild(mainCol);
        container.appendChild(row);
      });
    } catch (err) {
      container.textContent = `Could not load internships: ${err.message}`;
    }
  }

  initExperience();
})();
