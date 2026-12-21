---
name: wiki-controller-images
description: "Required before editing Steam Deck Controls.md, Directional Play Style.md, Traditional Play Style.md, Key Bindings.md, or any image under uploads/Steam Deck Controls/ or uploads/Key Bindings/: those images are rendered from HTML templates in this skill with headless Chrome and Pillow, never edited by hand. Covers rebuilding them, the keyboard data generator, the -vN file naming that keeps caches fresh, and updating a template when the game's controls, play styles, defaults, hint strip, facing marker, radial menus, default keys, key binding presets, or Key Bindings screen change."
---

The full skill lives in this repository's tool-neutral agent directory (`.agents/`),
which is shared with other AI coding agents. This file is only a pointer.

Read `.agents/skills/wiki_controller_images/SKILL.md` (path relative to the repository root) in full
before proceeding, and follow it. Any `references/` files it links are relative to that
same directory.
