// Full-screen viewer for page tables that need more width than the text column has
(function () {
  "use strict";

  // The width from which the sidebar is beside the text; narrower windows, where it is
  // below the text, get no expand buttons
  const MIN_VIEWPORT = "(min-width: 768px)";

  // A table qualifies when both its unwrapped width and the room in the viewer are at
  // least this many times the width it has on the page
  const MIN_WIDTH_RATIO = 1.1;

  // The viewer's left and right margins together, as in the theme, in pixels
  const VIEWER_MARGINS = 32;

  const tables = [...document.querySelectorAll("#wiki-body .main-content > .markdown-body table")].filter(function (table) {
    return !table.parentElement.closest("table");
  });
  if (!tables.length || typeof HTMLDialogElement !== "function") {
    return;
  }

  const media = matchMedia(MIN_VIEWPORT);
  const buttons = new Map();
  let dialog, title, scroller;

  // The text of the nearest heading above the table
  const headingText = function (table) {
    let text = "";
    for (const heading of document.querySelectorAll("#wiki-body .main-content > .markdown-body :is(h1, h2, h3, h4, h5, h6)")) {
      if (!(heading.compareDocumentPosition(table) & Node.DOCUMENT_POSITION_FOLLOWING)) {
        break;
      }
      text = heading.textContent.trim();
    }
    return text || document.title;
  };

  const build = function () {
    dialog = document.createElement("dialog");
    dialog.className = "gh-lightbox gh-table-viewer";
    dialog.setAttribute("aria-labelledby", "gh-table-viewer-title");
    const bar = document.createElement("form");
    bar.method = "dialog";
    bar.className = "gh-lightbox-bar";
    title = document.createElement("h1");
    title.id = "gh-table-viewer-title";
    title.className = "gh-table-viewer-title";
    const close = document.createElement("button");
    close.className = "btn gh-lightbox-close";
    close.textContent = "Close";
    bar.append(title, close);
    scroller = document.createElement("div");
    scroller.className = "gh-table-viewer-scroll markdown-body";
    scroller.tabIndex = 0;
    scroller.autofocus = true;
    scroller.setAttribute("role", "region");
    scroller.setAttribute("aria-labelledby", "gh-table-viewer-title");
    dialog.append(bar, scroller);
    document.body.appendChild(dialog);

    // A link to a section of this page closes the viewer, so the section shows
    scroller.addEventListener("click", function (event) {
      const link = event.target.closest("a[href]");
      if (link && link.hash && link.origin === location.origin && link.pathname === location.pathname) {
        dialog.close();
      }
    });
    dialog.addEventListener("close", function () {
      scroller.replaceChildren();
    });
  };

  // A copy without ids, which stay unique, and without image expand buttons
  const copyOf = function (table) {
    const copy = table.cloneNode(true);
    copy.removeAttribute("id");
    copy.querySelectorAll("[id]").forEach(function (element) {
      element.removeAttribute("id");
    });
    copy.querySelectorAll(".gh-image-expand").forEach(function (button) {
      button.remove();
    });
    copy.querySelectorAll(".gh-image-zoomable").forEach(function (img) {
      img.classList.remove("gh-image-zoomable");
    });
    return copy;
  };

  const open = function (table) {
    if (!dialog) {
      build();
    }
    title.textContent = headingText(table);
    scroller.replaceChildren(copyOf(table));
    dialog.showModal();
  };

  // Wraps the table in a frame that holds its expand button
  const frame = function (table) {
    const wrapper = document.createElement("div");
    wrapper.className = "gh-table-frame";
    const button = document.createElement("button");
    button.type = "button";
    button.className = "gh-table-expand";
    button.setAttribute("aria-label", "View table full screen: " + headingText(table));
    button.title = "View full screen";
    button.addEventListener("click", function () {
      open(table);
    });
    table.before(wrapper);
    const rail = document.createElement("div");
    rail.className = "gh-table-rail";
    rail.appendChild(button);
    wrapper.append(rail, table);
    buttons.set(table, button);
    return button;
  };

  // The width each table takes when no cell wraps; laid out once for all tables
  const naturalWidths = function () {
    for (const table of tables) {
      table.style.width = "max-content";
      table.style.maxWidth = "none";
    }
    const widths = tables.map(function (table) {
      return table.offsetWidth;
    });
    for (const table of tables) {
      table.style.width = "";
      table.style.maxWidth = "";
    }
    return widths;
  };

  const update = function () {
    const natural = media.matches ? naturalWidths() : [];
    const room = document.documentElement.clientWidth - VIEWER_MARGINS;
    const qualifies = tables.map(function (table, i) {
      const wanted = table.offsetWidth * MIN_WIDTH_RATIO;
      return media.matches && wanted > 0 && room >= wanted &&
        (natural[i] >= wanted || table.scrollWidth > table.clientWidth + 1);
    });
    tables.forEach(function (table, i) {
      let button = buttons.get(table);
      if (!button) {
        if (!qualifies[i]) {
          return;
        }
        button = frame(table);
      }
      button.hidden = !qualifies[i];
    });
  };

  const observer = new ResizeObserver(update);
  for (const table of tables) {
    observer.observe(table);
  }
  media.addEventListener("change", update);
})();
