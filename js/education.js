(() => {
  const { apiFetch, el } = window.PortfolioApp;

  async function refreshEducation() {
    const tableBody = document.getElementById('education-tbody');
    const credsContainer = document.getElementById('credentials-list');
    const statsLabel = document.getElementById('resume-stats-label');

    try {
      const data = await apiFetch('/api/education');

      if (tableBody) {
        tableBody.replaceChildren();
        data.education.forEach((row) => {
          const tr = el('tr');
          tr.appendChild(el('td', '', row.qualification));
          tr.appendChild(el('td', '', row.institution));
          tr.appendChild(el('td', '', row.year));
          tr.appendChild(el('td', '', row.result));
          tableBody.appendChild(tr);
        });
      }

      if (credsContainer) {
        credsContainer.replaceChildren();
        data.credentials.forEach((cred) => {
          const item = el('article', 'compact-item');
          item.appendChild(el('div', 'item-meta', cred.issuer));
          item.appendChild(el('h3', '', cred.title));
          item.appendChild(el('p', '', cred.detail));
          credsContainer.appendChild(item);
        });
      }

      if (statsLabel && data.resume_stats) {
        statsLabel.textContent =
          `Resume views: ${data.resume_stats.views} · Downloads: ${data.resume_stats.downloads}`;
      }
    } catch (err) {
      if (credsContainer) credsContainer.textContent = `Unable to load education data: ${err.message}`;
    }
  }

  function initResumeViewer() {
    const previewBtn = document.getElementById('toggle-resume-preview');
    const downloadLink = document.getElementById('download-resume-link');
    const viewerWrap = document.getElementById('resume-viewer-wrap');
    const frame = document.getElementById('resume-pdf-frame');

    if (previewBtn && viewerWrap && frame) {
      previewBtn.addEventListener('click', () => {
        const opening = viewerWrap.hidden;
        if (opening && !frame.getAttribute('src')) {
          frame.setAttribute('src', '/api/resume/view');
          window.setTimeout(refreshEducation, 500);
        }
        viewerWrap.hidden = !opening;
        previewBtn.textContent = opening ? 'Hide Inline PDF' : 'Preview Resume Inline';
      });
    }

    if (downloadLink) {
      downloadLink.addEventListener('click', () => {
        window.setTimeout(refreshEducation, 700);
      });
    }
  }

  refreshEducation();
  initResumeViewer();
})();
