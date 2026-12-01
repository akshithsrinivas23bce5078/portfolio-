(() => {
  const { apiFetch, el } = window.PortfolioApp;

  let selectedSkill = null;

  function renderEvidencePanel(skillItem) {
    const panel = document.getElementById('skill-evidence-body');
    const titleEl = document.getElementById('skill-evidence-title');
    if (!panel || !titleEl) return;

    titleEl.textContent = skillItem.name;
    panel.replaceChildren();

    const { internships, projects, coursework } = skillItem.evidence;
    const total = internships.length + projects.length + coursework.length;

    if (total === 0) {
      panel.appendChild(
        el(
          'p',
          'muted-note',
          'Listed on Akshith’s technical skills inventory; click another skill such as Python, FastAPI, OCR, or XGBoost to view matching projects and internships.'
        )
      );
      return;
    }

    function addEvidenceGroup(heading, rows) {
      if (!rows.length) return;
      const section = el('div', 'evidence-section');
      section.appendChild(el('h4', '', heading));
      const ul = el('ul', 'evidence-links');
      rows.forEach((row) => {
        const li = el('li');
        const a = el('a', '', row.title);
        a.href = row.href;
        li.appendChild(a);
        if (row.period || row.status) {
          li.appendChild(el('span', 'muted-note', ` (${row.period || row.status})`));
        }
        ul.appendChild(li);
      });
      section.appendChild(ul);
      panel.appendChild(section);
    }

    addEvidenceGroup('Internships', internships);
    addEvidenceGroup('Projects', projects);
    addEvidenceGroup('Coursework', coursework);
  }

  async function loadSkills(query = '') {
    const container = document.getElementById('skills-groups');
    if (!container) return;

    try {
      const params = query.trim() ? `?q=${encodeURIComponent(query.trim())}` : '';
      const data = await apiFetch(`/api/skills${params}`);
      container.replaceChildren();

      const nonEmptyGroups = data.groups.filter((g) => g.items && g.items.length > 0);
      if (!nonEmptyGroups.length) {
        container.appendChild(el('p', 'muted-note', 'No skills matched your search.'));
        return;
      }

      let firstSkillItem = null;

      nonEmptyGroups.forEach((group) => {
        const section = el('section', 'skill-group');
        section.appendChild(el('h2', '', group.name));

        const list = el('div', 'tag-list');
        group.items.forEach((item) => {
          if (!firstSkillItem && item.evidence_count > 0) {
            firstSkillItem = item;
          }

          const btn = el('button', 'skill-pill', item.name);
          btn.type = 'button';
          if (selectedSkill && selectedSkill.name === item.name) {
            btn.classList.add('selected');
          }

          btn.addEventListener('click', () => {
            selectedSkill = item;
            container.querySelectorAll('.skill-pill').forEach((p) => p.classList.remove('selected'));
            btn.classList.add('selected');
            renderEvidencePanel(item);
          });

          list.appendChild(btn);
        });

        section.appendChild(list);
        container.appendChild(section);
      });

      if (!selectedSkill && firstSkillItem) {
        selectedSkill = firstSkillItem;
        renderEvidencePanel(firstSkillItem);
      }
    } catch (err) {
      container.textContent = `Could not load skills: ${err.message}`;
    }
  }

  function initSkills() {
    const searchInput = document.getElementById('skills-search');
    let timer = null;
    if (searchInput) {
      searchInput.addEventListener('input', () => {
        window.clearTimeout(timer);
        timer = window.setTimeout(() => {
          loadSkills(searchInput.value);
        }, 140);
      });
    }
    loadSkills();
  }

  initSkills();
})();
