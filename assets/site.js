"use strict";

function setupCatalogue(form) {
  const articles = Array.from(document.querySelectorAll(".paper"));
  const families = Array.from(document.querySelectorAll("[data-family-btn]"));
  const categorySwitcher = document.querySelector(".category-switcher");
  const categoryButtons = Array.from(categorySwitcher.querySelectorAll("[data-goal-btn]"));
  const indexHeading = document.querySelector(".contenthead");
  const selects = Array.from(form.querySelectorAll("select"));
  const groups = document.querySelectorAll(".techgroup, .categorygroup, .familyblock");
  const empty = document.querySelector("#empty");
  const status = document.querySelector(".result");
  const address = new URL(location.href);
  const query = form.elements.namedItem("q");
  let family = address.searchParams.get("family") || "";
  if (!families.some(button => button.dataset.familyBtn === family)) family = "";
  let goal = address.searchParams.get("goal") || "";
  if (goal === "Steering") goal = "Performance improvement";
  if (!categoryButtons.some(button => button.dataset.goalBtn === goal)) goal = "";
  query.value = address.searchParams.get("q") || "";
  for (const select of selects) {
    const initial = address.searchParams.get(select.name);
    if (Array.from(select.options).some(option => option.value === initial)) {
      select.value = initial;
    }
  }

  function update(sync = true) {
    const terms = query.value.trim().toLowerCase().split(/\s+/).filter(Boolean);
    const active = Object.fromEntries(selects.map(select => [select.name, select.value]));
    let count = 0;
    for (const article of articles) {
      const data = article.dataset;
      const haystack = [data.search, data.tech, data.venue, data.year, data.goal].join(" ").toLowerCase();
      const matches = (!family || data.family === family)
        && (!active.tech || data.tech.split("|").includes(active.tech))
        && (!goal || data.goal === goal)
        && (!active.venue || data.venue === active.venue)
        && (!active.year || data.year === active.year)
        && terms.every(term => haystack.includes(term));
      article.hidden = !matches;
      if (matches) count++;
    }
    for (const group of groups) group.hidden = !group.querySelector(".paper:not([hidden])");
    for (const button of families) button.setAttribute("aria-pressed", String(button.dataset.familyBtn === family));
    for (const button of categoryButtons) button.setAttribute("aria-pressed", String(button.dataset.goalBtn === goal));
    status.textContent = count + (count === 1 ? " entry" : " entries");
    empty.hidden = count !== 0;
    if (sync && location.protocol !== "file:") {
      const url = new URL(location.href);
      for (const [key, value] of Object.entries({ ...active, goal, family, q: query.value.trim() })) {
        if (value) url.searchParams.set(key, value);
        else url.searchParams.delete(key);
      }
      history.replaceState(null, "", url);
    }
  }

  form.addEventListener("submit", event => event.preventDefault());
  query.addEventListener("input", () => update());
  for (const select of selects) select.addEventListener("change", () => update());
  form.addEventListener("reset", () => {
    family = "";
    goal = "";
    requestAnimationFrame(() => update());
  });
  document.querySelector("#clear-empty").addEventListener("click", () => form.reset());
  for (const button of categoryButtons) {
    button.addEventListener("click", () => {
      if (button.dataset.goalBtn === goal) return;
      const scrolledPastFilters = form.getBoundingClientRect().bottom < categorySwitcher.offsetHeight;
      goal = button.dataset.goalBtn;
      update();
      if (scrolledPastFilters) indexHeading.scrollIntoView();
    });
  }
  for (const button of families) {
    button.addEventListener("click", () => {
      family = button.dataset.familyBtn;
      update();
      if (form.getBoundingClientRect().top < 0) indexHeading.scrollIntoView();
    });
  }
  // The overview links also work after a visitor has narrowed the list.
  for (const anchor of document.querySelectorAll(".distribution a")) {
    anchor.addEventListener("click", event => {
      const section = document.querySelector(anchor.hash);
      const first = section.querySelector(".paper");
      query.value = "";
      selects.forEach(select => { select.value = ""; });
      family = first.dataset.family;
      update();
      if (section.hidden) {
        event.preventDefault();
        indexHeading.scrollIntoView();
      }
    });
  }
  categorySwitcher.hidden = false;
  update(false);
}

const form = document.querySelector("#filters");
if (form) setupCatalogue(form);

for (const table of document.querySelectorAll(".board table")) {
  const selector = table.closest(".board").querySelector(".protocol-select");
  if (selector) selector.addEventListener("change", () => {
    for (const body of table.tBodies) body.hidden = body.dataset.setting !== selector.value;
    for (const header of table.querySelectorAll("[aria-sort]")) header.removeAttribute("aria-sort");
  });
  for (const button of table.querySelectorAll(".sort")) {
    button.addEventListener("click", () => {
      const header = button.closest("th");
      const previous = header.getAttribute("aria-sort");
      const ascending = previous ? previous === "descending" : button.textContent.includes("↓");
      for (const other of table.querySelectorAll("[aria-sort]")) other.removeAttribute("aria-sort");
      header.setAttribute("aria-sort", ascending ? "ascending" : "descending");
      const col = Number(button.dataset.col);
      const body = table.querySelector("tbody:not([hidden])");
      const rows = Array.from(body.rows);
      rows.sort((a,b) => {
        const left = Number(a.cells[col].textContent);
        const right = Number(b.cells[col].textContent);
        if (!Number.isFinite(left)) return Number.isFinite(right) ? 1 : 0;
        if (!Number.isFinite(right)) return -1;
        return (left - right) * (ascending ? 1 : -1);
      });
      body.append(...rows);
    });
  }
}

