(() => {
  const { apiFetch, el, showToast } = window.PortfolioApp;

  const LIKED_KEY = 'akshith_liked_projects';
  const state = {
    category: 'all',
    query: '',
  };

  function getLikedSet() {
    try {
      const raw = JSON.parse(localStorage.getItem(LIKED_KEY) || '[]');
      return new Set(Array.isArray(raw) ? raw : []);
    } catch {
      return new Set();
    }
  }

  function saveLikedSet(set) {
    localStorage.setItem(LIKED_KEY, JSON.stringify(Array.from(set)));
  }

  async function loadProjects() {
    const container = document.getElementById('projects-container');
    const statusText = document.getElementById('projects-status');
    if (!container) return;

    const params = new URLSearchParams();
    if (state.category !== 'all') params.set('category', state.category);
    if (state.query.trim()) params.set('q', state.query.trim());

    try {
      const data = await apiFetch(`/api/projects?${params.toString()}`);
      const likedSet = getLikedSet();
      container.replaceChildren();

      if (statusText) {
        statusText.textContent = `Showing ${data.items.length} of ${data.total} projects`;
      }

      if (!data.items.length) {
        container.appendChild(el('p', 'muted-note', 'No projects match that filter. Try clearing the search box.'));
        return;
      }

      data.items.forEach((proj) => {
        const card = el('article', 'project-entry');

        const top = el('div', 'project-entry-top');
        top.appendChild(el('span', 'project-status', proj.status));
        card.appendChild(top);

        card.appendChild(el('h2', '', proj.title));
        card.appendChild(el('p', 'project-entry-summary', proj.summary));

        const highlights = el('ul', 'clean-bullets');
        proj.highlights.forEach((line) => {
          highlights.appendChild(el('li', '', line));
        });
        card.appendChild(highlights);

        const tags = el('div', 'tag-list');
        proj.tech.forEach((t) => tags.appendChild(el('span', 'tag', t)));
        card.appendChild(tags);

        const actions = el('div', 'project-entry-actions');
        const leftCluster = el('div', 'action-cluster');

        if (proj.repo_url) {
          const repoLink = el('a', 'text-link', `${proj.repo_label} ↗`);
          repoLink.href = proj.repo_url;
          repoLink.target = '_blank';
          repoLink.rel = 'noopener noreferrer';
          leftCluster.appendChild(repoLink);
        } else {
          leftCluster.appendChild(el('span', 'muted-note', 'Architecture specification in progress'));
        }

        const likeBtn = el('button', 'like-btn');
        likeBtn.type = 'button';
        const isLiked = likedSet.has(proj.slug);
        if (isLiked) likeBtn.classList.add('liked');
        likeBtn.textContent = `Appreciate (${proj.likes || 0})`;

        likeBtn.addEventListener('click', async () => {
          likeBtn.disabled = true;
          try {
            const res = await apiFetch(`/api/projects/${encodeURIComponent(proj.slug)}/like`, {
              method: 'POST',
            });
            likedSet.add(proj.slug);
            saveLikedSet(likedSet);
            likeBtn.classList.add('liked');
            likeBtn.textContent = `Appreciate (${res.likes})`;
            showToast(`Recorded appreciation for ${proj.short_title}`);
          } catch (err) {
            showToast(err.message);
          } finally {
            likeBtn.disabled = false;
          }
        });

        actions.appendChild(leftCluster);
        actions.appendChild(likeBtn);
        card.appendChild(actions);

        container.appendChild(card);
      });
    } catch (err) {
      container.textContent = `Could not load projects: ${err.message}`;
    }
  }

  function initProjects() {
    const urlCategory = new URLSearchParams(window.location.search).get('category');
    if (urlCategory) state.category = urlCategory;

    const tabs = Array.from(document.querySelectorAll('.tab-btn'));
    tabs.forEach((btn) => {
      const cat = btn.dataset.category || 'all';
      btn.classList.toggle('active', cat === state.category);

      btn.addEventListener('click', () => {
        state.category = cat;
        tabs.forEach((t) => t.classList.toggle('active', t === btn));
        loadProjects();
      });
    });

    const searchInput = document.getElementById('project-search');
    let timer = null;
    if (searchInput) {
      searchInput.addEventListener('input', () => {
        window.clearTimeout(timer);
        timer = window.setTimeout(() => {
          state.query = searchInput.value;
          loadProjects();
        }, 160);
      });
    }

    loadProjects();
  }

  initProjects();
})();
