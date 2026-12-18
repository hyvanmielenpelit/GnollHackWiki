// Full-screen viewer for page images that the text column scales down
(function () {
  "use strict";

  // The theme's desktop breakpoint; narrower windows get no expand buttons
  const MIN_VIEWPORT = "(min-width: 1012px)";

  // Page images not inside a link and not sized by the author
  const images = [...document.querySelectorAll("#wiki-body .main-content > .markdown-body img")].filter(function (img) {
    return !img.closest("a") && !img.hasAttribute("width") && !img.hasAttribute("height") &&
      !img.style.width && !img.style.height;
  });
  if (!images.length || typeof HTMLDialogElement !== "function") {
    return;
  }

  const media = matchMedia(MIN_VIEWPORT);
  const buttons = new Map();
  let dialog, viewerImage;

  const altText = function (img) {
    return (img.getAttribute("alt") || "").trim();
  };

  // True when the column draws the image narrower than its natural width
  const qualifies = function (img) {
    return media.matches && img.complete && img.naturalWidth > 0 &&
      img.naturalWidth > img.getBoundingClientRect().width + 1;
  };

  const build = function () {
    dialog = document.createElement("dialog");
    dialog.className = "gh-lightbox";
    const bar = document.createElement("form");
    bar.method = "dialog";
    bar.className = "gh-lightbox-bar";
    const close = document.createElement("button");
    close.className = "btn gh-lightbox-close";
    close.autofocus = true;
    close.textContent = "Close";
    bar.appendChild(close);
    viewerImage = document.createElement("img");
    viewerImage.className = "gh-lightbox-image";
    viewerImage.alt = "";
    dialog.append(bar, viewerImage);
    document.body.appendChild(dialog);

    // A click beside the image closes the viewer
    dialog.addEventListener("click", function (event) {
      if (!event.target.closest(".gh-lightbox-image, .gh-lightbox-bar")) {
        dialog.close();
      }
    });
    dialog.addEventListener("close", function () {
      viewerImage.removeAttribute("src");
    });
  };

  const open = function (img) {
    if (!dialog) {
      build();
    }
    const alt = altText(img);
    dialog.setAttribute("aria-label", alt || "Image");
    viewerImage.src = img.currentSrc || img.src;
    viewerImage.alt = alt;
    dialog.showModal();
  };

  // Wraps the image in a frame that holds its expand button
  const frame = function (img) {
    const wrapper = document.createElement("span");
    wrapper.className = "gh-image-frame";
    const button = document.createElement("button");
    button.type = "button";
    button.className = "gh-image-expand";
    const alt = altText(img);
    button.setAttribute("aria-label", alt ? "View image full screen: " + alt : "View image full screen");
    button.title = "View full screen";
    button.addEventListener("click", function () {
      open(img);
    });
    img.addEventListener("click", function () {
      if (!button.hidden) {
        open(img);
      }
    });
    img.before(wrapper);
    wrapper.append(img, button);
    buttons.set(img, button);
    return button;
  };

  const update = function (img) {
    const ok = qualifies(img);
    let button = buttons.get(img);
    if (!button) {
      if (!ok) {
        return;
      }
      button = frame(img);
    }
    button.hidden = !ok;
    img.classList.toggle("gh-image-zoomable", ok);
  };

  const observer = new ResizeObserver(function (entries) {
    for (const entry of entries) {
      update(entry.target);
    }
  });

  for (const img of images) {
    if (img.complete) {
      update(img);
    } else {
      img.addEventListener("load", function () {
        update(img);
      }, { once: true });
    }
    observer.observe(img);
  }

  media.addEventListener("change", function () {
    images.forEach(update);
  });
})();
