---
name: wiki_controller_images
description: "Required before editing Steam Deck Controls.md, Directional Play Style.md, Traditional Play Style.md, Key Bindings.md, Controller Support in GnollHack, Caves of Qud, and Shiren the Wanderer.md, the image uploads/Home/gnollhack-devices.webp, or any image under uploads/Steam Deck Controls/, uploads/Key Bindings/, or uploads/Controller Support in GnollHack, Caves of Qud, and Shiren the Wanderer/: those images are rendered from HTML templates in this skill with headless Chrome and Pillow, never edited by hand. Covers rebuilding them, the Home page's device lineup, the keyboard data generator, the -vN file naming that keeps caches fresh, and updating a template when the game's controls, play styles, defaults, hint strip, facing marker, radial menus, default keys, key binding presets, or Key Bindings screen change, or when the comparison page's layouts of Caves of Qud or Shiren the Wanderer change."
---

# Controller Images

The templates in `image_sources\` draw every image under `uploads/Steam Deck Controls/`,
`uploads/Key Bindings/`, and
`uploads/Controller Support in GnollHack, Caves of Qud, and Shiren the Wanderer/`: the Steam Deck drawings, the map-control diagrams, the hint strips, the
facing marker, the radial menus, the button badges, the drawn keyboards of the Key Bindings screen, the labeled
drawing of that screen, and the Steam Deck drawings of the two other games on
`Controller Support in GnollHack, Caves of Qud, and Shiren the Wanderer.md`. They also draw
`uploads/Home/gnollhack-devices.webp`, the Home page's device lineup: real screenshots of the game on a
monitor, a laptop, a tablet, a phone, and a Steam Deck. Each template is an HTML page with an inline SVG that headless Chrome
renders at device scale factor 2; Pillow crops the result and saves it as WebP. Never edit or
replace one of those images by hand.

## When to Use

Use this skill when one of these changes in the game or on `Steam Deck Controls.md`,
`Directional Play Style.md` or `Traditional Play Style.md`:

- The "Controls on the Map" table of either play style, or the Directional style's tables of
  turning and of taps and holds.
- The Directional style's facing marker or its line.
- The trigger defaults, the secondary trigger defaults, or the Quick radial defaults.
- The hint strip on the map, in either play style.
- A radial menu, including the Spells radial and its Actions radial.
- A spell or command tile in the `GnollHackTileSet` repository that the Spells radial images show.
- A button badge.
- The game's default keys, its commands (`extcmdlist` in `src\cmd.c`), or a built-in key binding
  preset: regenerate `keyboard-data.js` (see Rebuilding), then rebuild the Key Bindings images.
- The drawn keyboard of the Key Bindings screen: its colors, marks, arrows or text fitting.
- The Key Bindings screen's layout or captions: its pickers, buttons, selectors, details bar,
  Actions panel or footer.
- The default controls of Caves of Qud or Shiren, as the comparison page states them.
- The platforms or input methods of `Home.md`'s Other Highlights list, or a screenshot that the
  device lineup shows.

`Gamepad Support.md` restates, in its Play Styles table, what the buttons of each play style do
with no button held; update it when either "Controls on the Map" table changes.

Update the matching template (see the Files table), rebuild only what changed, and look at each
PNG under `<output directory>\png\` before copying the WebP files.

## Rebuilding

Needs Google Chrome at `C:\Program Files\Google\Chrome\Application\chrome.exe`, Python 3 with
Pillow, a clone of `hyvanmielenpelit/GnollHack` at `C:\hmp\GnollHack` (game fonts and icons),
a clone of `hyvanmielenpelit/GnollHackTileSet` at `C:\hmp\GnollHackTileSet` (spell and command
tiles of the Spells radial), a clone of `hyvanmielenpelit/GnollHackPressKit` at
`C:\hmp\GnollHackPressKit` (four screenshots of the device lineup; a missing one leaves an empty
screen without an error), and the wiki at `C:\hmp\GnollHackWiki` (wiki fonts). Run it from this skill's directory, with an
output directory outside every repository, such as the session scratch directory:

```powershell
python image_sources\build_images.py <output directory>
```

The WebP files land in `<output directory>\webp\<upload folder>\`; copy those under
`webp\Steam Deck Controls\` to `C:\hmp\GnollHackWiki\uploads\Steam Deck Controls\`, those
under `webp\Key Bindings\` to `C:\hmp\GnollHackWiki\uploads\Key Bindings\`, and those under
`webp\Controller Support in GnollHack, Caves of Qud, and Shiren the Wanderer\` to the folder of
the same name under `C:\hmp\GnollHackWiki\uploads\`, and those under `webp\Home\` to
`C:\hmp\GnollHackWiki\uploads\Home\`. Extra arguments
limit the run to the outputs whose file name contains one of them, for example
`python image_sources\build_images.py <output directory> radial-`. A rebuild from unchanged
sources gives byte-identical files on the same machine, except `radial-spells-favorites.webp`
and `radial-spells-known.webp`, which can differ from one run to the next; compare those by
eye. Chrome runs with `--run-all-compositor-stages-before-draw`, without which a large drawing
can be captured before it is fully painted.

### Keyboard Data

The Key Bindings images draw the keys from `image_sources\keyboard-data.js`, which
`image_sources\keyboard_dump\` generates from the game's own key binding code. The project links
the files under `win\win32\xpl\GnollHackX\GnollHackX\KeyBindings\` of `C:\hmp\GnollHack` by
absolute path, as the game's unit test project does, loads the engine catalog that project
keeps in `TestData\KeyBindingCatalog.txt`, and measures text with SkiaSharp and the game's Lato
fonts. It needs the .NET SDK of the game's unit test project. Run it before the image build
whenever the game's default keys, commands, presets or Key Bindings screen change, with its
build output outside every repository:

```powershell
dotnet run --project image_sources\keyboard_dump\keyboard_dump.csproj --artifacts-path <scratch>\keyboard_dump -- image_sources\keyboard-data.js
```

The output is deterministic, so an unchanged game gives an identical file. Before trusting it,
compare the command names and keys of `KeyBindingCatalog.txt` with `extcmdlist`,
`default_extra_bindings` and `spkeys_binds` in `src\cmd.c`: the catalog is a snapshot of one
build of the game, which also lists the debug-only commands. Correct a lagging key in
`Program.cs`, never in `keyboard-data.js`.

## File Names and Caching

Every file under `/uploads/` is cached under its name: for a day in browsers, and for a week at
the CDN. An upload replaced under the same name keeps showing the old image until the CDN is
purged by hand, so an image whose content changes gets a new name instead:

- It takes the next `-v<N>` suffix: `hint-strip.webp` becomes `hint-strip-v2.webp`, and
  `hint-strip-v2.webp` becomes `hint-strip-v3.webp`.
- Change the name in three places: the `FIGURES` entry or the glyph output name in
  `build_images.py`, every reference on the wiki pages, and the file under `uploads/`.
- Delete the old file once no page references it. Check the references with a search across
  every `.md` file in the wiki.
- The suffix only goes up. An image whose content did not change keeps its name.

## Files

| File | Draws | Follows in `C:\hmp\GnollHack` |
|------|-------|-------------------------------|
| `build_images.py` | Runs every template and writes the WebP files into a folder per upload folder: glyphs, diagrams and `key-anatomy.webp` lossless; radial renders, the Key Bindings screen, the three keyboards and the Home page's device lineup at quality 90, which keeps their text clean and their files near or under 100 KB, the lineup under 200 KB | |
| `common.css` | Font faces (wiki Lato and Cinzel, game Immortal, Lato, Underwood, Diablo and DejaVu Sans Mono) and the wiki theme tokens | |
| `gh.js` | Badges, hint rows and radial menus, ported to SVG | `win\win32\xpl\GnollHackX\GnollHackX\Gamepad\GHGamepadHintRenderer.cs`, `Gamepad\GHGamepadGlyphs.cs`, `Radial\GHRadialMenuRenderer.cs`, `Radial\GHRadialGeometry.cs`, `Radial\GHRadialTuning.cs` |
| `deck.js` | The Steam Deck drawing (front, top edge, back), with held controls in gold, and the leader-line callouts | An original drawing; proportions checked against Valve's tech-specs page |
| `devices.js` | The monitor, laptop, tablet, phone and game controller of the device lineup, and the helper that puts a screenshot on a screen | Original drawings in the colors of `deck.js`, without logos or a product's trade dress |
| `device-lineup.html` | `gnollhack-devices.webp`, in the Home page's upload folder; the table at the top names the screenshot of each device | Not a game file: four screenshots of `C:\hmp\GnollHackPressKit\screenshots\` and the tablet's below; the devices must match the Other Highlights list of `Home.md` |
| `screens\gnollhack-ipad-landscape.png` | The tablet's screen in the device lineup: an iPad screenshot, stored without metadata | The press kit has no tablet screenshot. If it ever gets one, point `device-lineup.html` at that file and delete this copy |
| `glyph.html` | One button badge, `?name=` from `GH.BUTTONS`; 41 glyphs | `GHGamepadHintRenderer.cs`, `GHGamepadGlyphs.cs` |
| `steam-deck-front.html` | `steam-deck-front.webp` | |
| `steam-deck-top-back.html` | `steam-deck-top-back-v2.webp`; the back grips have no default commands | `GHApp.Gamepad.cs`, `DefaultGamepadGripCommand` |
| `map-controls.html` | The Traditional play style: `map-controls.webp`, `map-controls-l1-v3.webp`, `map-controls-r1-v2.webp` (`?layer=alone`, `l1`, `r1`). The Directional play style, with `?style=directional`: `map-controls-directional-v2.webp`, `-directional-x-v2.webp`, `-directional-b-v2.webp`, `-directional-l1-v3.webp`, `-directional-r1-v2.webp`, `-directional-l1-r1-v3.webp` (`layer=alone`, `x`, `b`, `l1`, `r1`, `l1r1`). With `&title=GnollHack` on the Directional `layer=alone`: `controls-gnollhack-v2.webp` in the comparison page's upload folder, the same drawing titled with the game's name instead of "Alone" | The "Controls on the Map" table of `Traditional Play Style.md`, and the tables of `Directional Play Style.md`; `Pages\Game\GamePage.Gamepad.cs`, `HandleNormalGamepadButton`; `GHApp.Gamepad.cs`, `DefaultGamepadTriggerCommand` and `DefaultGamepadTriggerSecondaryCommand` |
| `comparison-controls.html` | `controls-caves-of-qud.webp` and `controls-shiren.webp` (`?game=qud`, `shiren`), in the comparison page's upload folder: what each control of a Steam Deck does in the other game with no button held. Shiren's actions sit on the Steam Deck control in the same position as on a Nintendo Switch | Not a game file: the Steam Deck table of the Caves of Qud Wiki's Controls page (`https://wiki.cavesofqud.com/wiki/Controls`), and the Gamers-high controls list (`https://gamers-high.com/shiren6/basis/control.html`); the callouts must match the tables of `Controller Support in GnollHack, Caves of Qud, and Shiren the Wanderer.md` |
| `hint-strip.html` | `hint-strip-v4.webp` (Traditional), `hint-strip-directional-v3.webp` (`?style=directional`): one row per held state | `Pages\Game\GamePage.Gamepad.cs`, `BuildGamepadHints`; `Gamepad\GHGamepadHintRenderer.cs`, `LayoutRow` (a row too wide takes two lines) |
| `facing-marker.html` | `facing-marker-v3.webp`: the Directional style's facing marker for a straight and a diagonal direction, yourself, up and down, the white arrows of the diagonal lock, the line ahead, and the marker's colors while confused and stunned, on a schematic map | `Pages\Game\GamePage.PaintMap.cs`, `DrawGamepadFacingMarker`, `GetGamepadFacingPointerColor`, `DrawGamepadDiagonalLockArrows` and their colors |
| `radial-actions.html` | `radial-actions-v3.webp` | `GamePage.Gamepad.cs`, `BuildGamepadActionsRadial`; `GHApp.cs`, `InitializeMoreCommandButtons` (page count) |
| `radial-toggles.html` | `radial-toggles-v2.webp`: the View page, the first of two | `GamePage.Gamepad.cs`, `BuildGamepadTogglesRadial`; `Pages\Game\GamePage.Radial.cs`, `DrawRadialOrbIcon` |
| `radial-quick.html` | `radial-quick.webp` | `GamePage.Gamepad.cs`, `BuildGamepadQuickRadial`; `GHApp.cs`, `_defaultGamepadLTSlots`, `_defaultGamepadRTSlots`, `SelectableShortcutButtons` |
| `radial-direction.html` | `radial-direction-v2.webp` | `GamePage.Gamepad.cs`, `BuildGamepadDirectionRadial` |
| `spells.js` | The Spells radial on top of `gh.js`: set tabs, glyph tiles, slot badges, hub runs with symbols, the description band, the fixed hub item; the example spells and the Steam Deck screen frame (800 x 500 CSS pixels at a device-independent pixel scale of 1.25). Spell and command tiles load from `UI\spell-tile\` and `UI\command-tile\` of the `GnollHackTileSet` repository | `Radial\GHRadialMenuRenderer.cs`, `Radial\GHRadialGeometry.cs`, `Pages\Game\GamePage.SpellRadial.cs`, `Spells\GHSpellHotbar.cs`; the example spells' levels and mana costs follow the wiki's spell pages |
| `radial-spells-favorites.html` | `radial-spells-favorites.webp`: Favorites 1/3 with Fireball highlighted, a NEW badge, a spell cooling down, an empty slot | `GamePage.SpellRadial.cs`, `BuildGamepadSpellBrowseDefinition` |
| `radial-spells-known.html` | `radial-spells-known.webp`: the Known Spells ring of schools, Arcane highlighted | `GamePage.SpellRadial.cs`, `AddGamepadSpellKnownPages` |
| `radial-spells-actions.html` | `radial-spells-actions.webp`: the Actions radial of a favorite, Move in Favorites highlighted | `GamePage.SpellRadial.cs`, `BuildGamepadSpellActionsDefinition`; `src\spell.c`, `doaltspellmenu` |
| `keyboard_dump\keyboard_dump.csproj`, `keyboard_dump\Program.cs` | Writes `keyboard-data.js`, compiling the linked key binding files and the files they use from the rest of the game, as the unit test project lists them: for the figures `default` (GnollHack default, Full), `wasd` (WASD with Shift moves far, Compact) and `vikeys` (Vi-keys, Compact), each key's place, corner text, label, category, arrows and flags, the wells, the legend, the first Actions rows and the selected key's details line; and the screen's layout for a 1440 x 900 window | `win\win32\xpl\GnollHackX\GnollHackX\KeyBindings\` (linked); `Pages\MainScreen\KeyBindingsPage.xaml.cs` (`CreateEditor`, `CreateActionItems`, `RefreshDetails`), `KeyBindingsPage.Layout.cs` (`CreateLayoutInput`) |
| `keyboard-data.js` | Generated; never edited by hand | |
| `keyboard.js` | The drawn keyboard in SVG on top of `gh.js`: cap layout and text fitting, chassis, wells, beveled caps, category band and tint, marks, arrows, the selected key, and the legend | `KeyBindings\GHKeyboardViewLayout.cs`, `KeyBindings\GHKeyboardView.cs` (light theme), `KeyBindingsPage.Layout.cs` (`ApplyLegend`), `KeyBindings\GHKeyBindingsPageLayout.cs` (legend sizes) |
| `keyboard.html` | `keyboard-default.webp` (with the legend), `keyboard-wasd.webp`, `keyboard-vi-keys.webp` (`?figure=default`, `wasd`, `vikeys`) | |
| `key-anatomy.html` | `key-anatomy.webp`: the x key of the WASD figure enlarged with its parts labeled, and one key per state | |
| `key-bindings-screen.html` | `key-bindings-screen-v2.webp`: the screen as a labeled drawing with numbered markers, which `Key Bindings.md` lists in the same order | `Pages\MainScreen\KeyBindingsPage.xaml` (captions, fonts), `KeyBindingsPage.xaml.cs` (`KeyBindingsStyle`, the details line), `KeyBindings\GHKeyBindingsPalette.cs`, `Controls\GHFlatButton.cs`, `Controls\GHSegmentedControl.cs` |

## Conventions

- Templates draw in device pixels: the SVG `viewBox` is twice the page's CSS size. The Key
  Bindings templates lay the screen and its keyboard out in DIPs, as the game does, and draw
  them in a group scaled to device pixels.
- The Key Bindings images use the game's light theme (Dark Mode is off by default), and labels
  on the wiki's dark background use the wiki's label color.
- Radial renders use the Steam Deck's proportions, an outer radius of 320 device-independent
  pixels (`GH.radialGeometry`), scaled to the image. The Spells radial images instead size the
  ring for a full 1280 x 800 Steam Deck screen, with the rows the tabs and the description band
  reserve (`SP.geometry`).
- Spell and command tiles load from the `GnollHackTileSet` repository by `file:///` URL in the
  same way.
- Icons and orb art load from `Assets\UI\` of the game by `file:///` URL, so Chrome runs with
  `--allow-file-access-from-files` and a profile of its own under the output directory.
- The templates, like every file in this repository, are UTF-8 without a BOM, with CRLF line
  endings.

## Verification

- A rebuild of the images that were not changed must be byte-identical to the files in
  `uploads/`, apart from the two Spells radial renders named under Rebuilding. A difference means
  the toolchain or the game's assets changed; find out which before copying anything.
- No `.md` file references an image name that no longer exists under `uploads/`.
