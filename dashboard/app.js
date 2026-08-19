(function () {
  const { meta, jobs } = window.DATASET;

  function el(html) {
    const t = document.createElement("template");
    t.innerHTML = html.trim();
    return t.content.firstElementChild;
  }

  function escapeHtml(value) {
    return String(value)
      .replaceAll("&", "&amp;")
      .replaceAll("<", "&lt;")
      .replaceAll(">", "&gt;")
      .replaceAll('"', "&quot;");
  }

  function barList(items, max, altNames) {
    const wrap = document.createElement("div");
    wrap.className = "bars";
    items.forEach((item) => {
      const pct = Math.max(8, (item.jobs / max) * 100);
      const alt = altNames && altNames.has(item.name) ? " alt" : "";
      wrap.appendChild(
        el(`
          <div class="bar-row">
            <span class="name">${escapeHtml(item.name)}</span>
            <div class="track"><div class="fill${alt}" style="width:${pct}%"></div></div>
            <span class="n">${item.jobs}</span>
          </div>
        `),
      );
    });
    return wrap;
  }

  document.getElementById("lede").textContent =
    `Insights from ${meta.n} verified Product Manager-related postings. LinkedIn is the source. Snapshot as of ${meta.asOf}.`;

  document.getElementById("kpis").innerHTML = [
    ["Jobs analyzed", meta.n, "Verified LinkedIn JDs"],
    ["AI-related", `${meta.aiRelatedPct}%`, `${meta.aiRelated} of ${meta.n} Medium–Core`],
    ["Core AI PM", meta.coreAi, "Seat collapses without AI"],
    ["Top location", "TO", `${meta.locations[0].jobs} jobs in Toronto`],
    ["Companies", meta.companies.length, "EvenUp and Lyft posted 2 each"],
  ]
    .map(
      ([label, value, hint]) => `
      <article class="kpi">
        <div class="label">${label}</div>
        <div class="value">${value}</div>
        <div class="hint">${hint}</div>
      </article>`,
    )
    .join("");

  const locMax = Math.max(...meta.locations.map((d) => d.jobs));
  document.getElementById("locations").appendChild(barList(meta.locations, locMax));

  document.getElementById("companies").innerHTML = meta.companies
    .slice(0, 14)
    .map((c) => `<span class="chip">${escapeHtml(c.name)}${c.jobs > 1 ? ` <b>· ${c.jobs}</b>` : ""}</span>`)
    .join("");

  const pMax = Math.max(...meta.productSkills.map((d) => d.jobs));
  const aMax = Math.max(...meta.aiSkills.map((d) => d.jobs));
  const tMax = Math.max(...meta.technicalSkills.map((d) => d.jobs));
  document.getElementById("product-skills").appendChild(barList(meta.productSkills.slice(0, 6), pMax));
  document.getElementById("ai-skills").appendChild(barList(meta.aiSkills, aMax));
  document.getElementById("tech-skills").appendChild(barList(meta.technicalSkills.slice(0, 6), tMax));

  const techMax = Math.max(...meta.aiTech.map((d) => d.jobs), 1);
  document.getElementById("ai-tech").appendChild(
    barList(meta.aiTech, techMax, new Set(["GenAI", "RAG"])),
  );
  const rMax = meta.aiResponsibilities[0]?.jobs || 1;
  document.getElementById("ai-resp").appendChild(barList(meta.aiResponsibilities, rMax));

  const locationSelect = document.getElementById("location");
  locationSelect.innerHTML =
    `<option value="All">All locations</option>` +
    meta.locations.map((d) => `<option value="${escapeHtml(d.name)}">${escapeHtml(d.name)}</option>`).join("");

  const search = document.getElementById("search");
  const relevance = document.getElementById("relevance");
  const tbody = document.getElementById("job-rows");
  const count = document.getElementById("job-count");

  function render() {
    const q = search.value.trim().toLowerCase();
    const rel = relevance.value;
    const loc = locationSelect.value;
    const rows = jobs.filter((job) => {
      if (rel !== "All" && job.aiRelevance !== rel) return false;
      if (loc !== "All" && job.location !== loc) return false;
      if (!q) return true;
      const hay = `${job.company} ${job.title} ${job.industry} ${job.skills.join(" ")}`.toLowerCase();
      return hay.includes(q);
    });
    tbody.innerHTML = rows
      .map(
        (job) => `
        <tr>
          <td>${escapeHtml(job.company)}</td>
          <td><a href="${escapeHtml(job.sourceUrl)}" target="_blank" rel="noreferrer">${escapeHtml(job.title)}</a></td>
          <td>${escapeHtml(job.location)}</td>
          <td><span class="badge ${escapeHtml(job.aiRelevance)}">${escapeHtml(job.aiRelevance)}</span></td>
          <td class="skills-list">${escapeHtml(job.skills.slice(0, 3).join(" · "))}</td>
        </tr>`,
      )
      .join("");
    count.textContent = `Showing ${rows.length} of ${jobs.length}`;
  }

  search.addEventListener("input", render);
  relevance.addEventListener("change", render);
  locationSelect.addEventListener("change", render);
  render();
})();
