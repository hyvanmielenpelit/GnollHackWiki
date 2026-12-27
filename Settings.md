![settings](/uploads/Settings/settings.webp)

> 👉 **The settings on GnollHack's Settings screen are available only in the modern ports.**

## 💡 Built-In Setting Descriptions

You do not need this page to find out what a setting does. Every setting on the Settings screen carries its own description inside the game:

- **Tap or click a setting's name** (not its switch) to open a popup with a full description of what the setting does and what each value means.
- **On desktop**, hovering over a setting's name shows a short one-line summary as a tooltip, and the mouse cursor changes to an info cursor over any name that has one.

The Settings screen itself is a single scrolling page. The headings below are the sections you scroll through, in the order they appear in the game. The settings for text size, dark menus, motion, and sound are gathered on [[Accessibility]].

## ⚙️ General Settings

| Setting Name | Options / Values | Default | Description |
| :----------- | :--------------: | :-----: | :---------- |
| **GPU Acceleration** | On / Off | On | Enables and disables the GPU acceleration of the game. If disabled, the game uses CPU for rendering graphics. Note that GPU acceleration can cause crashes on some systems. |
| **Graphics** | Tiles / ASCII | Tiles | Shows the game in 2D tile graphics or in ASCII text. |
| **Map FPS** | Default / The display's refresh rate, half of it, and its other whole-number divisions of 20 FPS or more | Default | Determines the max refresh rate of the game map. A lower value saves battery, and a higher one makes the game smoother. The values depend on the display: 20, 30, and 60 FPS at 60 Hz; 30, 45, and 90 FPS at 90 Hz; 20, 24, 30, 40, 60, and 120 FPS at 120 Hz. A display below 60 Hz counts as 60 Hz. **Default** shows its value in the list: 60 FPS at 60 Hz and 120 Hz, 36 FPS at 72 Hz, 37.5 FPS at 75 Hz, 45 FPS at 90 Hz, and 48 FPS at 144 Hz, and at most 60 FPS when **Platform Render Loop** is off. |
| **Animation Speed** | Quadruple / Triple / Double / Faster / Normal / Slower / Half | Normal | Determines how fast attacks, spells, effects and scenery play. The game waits for them accordingly: half as long at **Double**, and twice as long at **Half**. Movement and on-screen texts always keep their speed.<br>The list shows only the speeds that the selected **Map FPS** can play evenly: **Normal** and **Half** at 48 FPS or less; also **Double** and **Slower** at 60 FPS; **Triple**, **Faster**, **Normal**, **Slower**, and **Half** at 90 FPS; and all except **Triple** at 120 FPS. Tap the setting's name to see which **Map FPS** values offer the others. |
| **Screen Resolution** | Multiple resolutions | Native | *(Windows only)* Determines the rendering resolution of the game map. |
| **Screen Scale** | Default / 50% to 250% | Default | Custom scale to make UI components larger or smaller than normal. Default is the same as 100%. |
| **Menu and Text Size** | 100% to 200% | 100% | Makes the text in menus, text windows and the message window larger, on top of **Screen Scale**, without enlarging the rest of the game screen. |
| **Cursor Style** | Green Block / Underline | Green Block | *(ASCII graphics only)* Determines the way how the player character is indicated in the game. |
| **Hide Navigation** | On / Off | On | *(Android only)* Determines whether to hide the operating system navigation buttons in the bottom of the screen. |
| **Hide Status Bar** | On / Off | On | *(iOS only)* Determines if the top status bar of the operating system is hidden. |
| **Show Battery** | On / Off | Off | Displays a battery icon in the status bar indicating the current battery level. |
| **Show FPS** | On / Off | Off | Displays a frames-per-second icon in the status bar indicating the current refresh rate of the game. |
| **Show Zoom** | On / Off | Off | Displays a zoom icon in the status bar indicating the current zoom level of the map. |
| **Windowed Mode** | On / Off | Off | *(Desktop only)* Determines if the game runs in windowed or fullscreen mode. |
| **Edge to Edge** | On / Off | Off | *(Mobile only)* Determines whether the game expands to cover the safe area of the screen (such as screen cutouts or notches). Changing this setting requires you to restart the game to take effect. |
| **Avoid Rounded Corners** | On / Off | On | *(Android only)* Moves the game's controls inward where the screen's rounded corners would cut them off, using the corner size the device reports. Tapping the setting's name shows the corner radius your device reports. |
| **Silent Mode** | On / Off | Off | Game sounds and music are not played if turned on. |
| **Dark Mode** | On / Off | Off | **Off (Light mode):** Menu and text window backgrounds are light and texts are black.<br>**On (Dark mode):** Menu and text window backgrounds are dark and texts are white. |
| **Tournament Mode** | On / Off | Off | Toggles several other settings to values required by tournaments like [[Junethack]]. Also forces on [[Casual-Classic Mode]]. More info about [[Tournament Mode]]. |

## 🧭 Adventuring Settings

| Setting Name | Options / Values | Default | Description |
| :----------- | :--------------: | :-----: | :---------- |
| **Starting and Gifted Pets** | On / Off | On | Determines whether the player starts with a pet and receives gifted pets in special situations. Turn off the setting (or enable the option) if you are attempting a petless conduct. Mirrors the `pets_not_gifted` option (with inverted value). |
| **Allow Ghost Levels** | On / Off | On | Determines if the game uses so-called bones files of dead characters. |
| **Initial Spells to Favorites** | On / Off | On | **On:** A new character's starting spells go to Favorites, the first tab of the Spells radial menu, and are listed under Favorites in the spell lists.<br>**Off:** A new character starts with no favorites, and the starting spells are only in Known Spells.<br>Applies only when a new character is created. A saved game keeps its favorites. |
| **New Spells to Favorites** | On / Off | On | **On:** A spell you learn goes to the first empty slot of Favorites, the first tab of the Spells radial menu, and is listed under Favorites in the spell lists. A message tells you so.<br>**Off:** New spells appear only in Known Spells, and you add them to Favorites yourself. |

## 📐 Layout Settings

| Setting Name | Options / Values | Default | Description |
| :----------- | :--------------: | :-----: | :---------- |
| **Simple Command Layout** | On / Off | Off *(Desktop)* / On *(Mobile)* | **Off:** Shows two rows of commands in the bottom of the screen, and extra commands in more commands.<br>**On:** Shows one row of commands and only the most important extra commands in more commands. |
| **Alternative Zoom Button** | On / Off | Off | Displays the alternative zoom toggle button in the top-right corner of the map. |
| **Travel Mode Button** | On / Off | Off | Displays the travel mode toggle button in the top-right corner of the map. |
| **Auto-Dig Button** | On / Off | Off | Displays the auto-dig toggle button in the top-right corner of the map. |
| **Ignore Stopping Button** | On / Off | Off | Displays the ignore stopping toggle button in the top-right corner of the map. |
| **Desktop Buttons** | On / Off | On *(Desktop)* / Off *(Mobile)* | Determines whether Stats and Equipment buttons are shown on the left and right side of command buttons. |
| **Skill Context Button** | On / Off | On | Determines whether to show the skill context button on the left side of the screen. |
| **Polearm Context Button** | On / Off | On | Determines whether to show the polearm context button on the left side of the screen. |
| **Single Commands Page** | On / Off | On *(Desktop)* / Off *(Mobile)* | Uses a single large commands page instead of several categorized pages. |

## 📊 Status Bar Settings

| Setting Name | Options / Values | Default | Description |
| :----------- | :--------------: | :-----: | :---------- |
| **Classic Status Bar** | On / Off | Off | **Off:** Shows the modern graphical game status bar.<br>**On:** Shows the game status bar in text in the NetHack style. |
| **Desktop Status Bar** | On / Off | On *(Desktop)* / Off *(Mobile)* | Displays ability scores and other extra information on the status bar. |
| **Show Score** | On / Off | On *(Desktop)* / Off *(Mobile)* | Displays the game score on the status bar. |
| **Show XP** | On / Off | On *(Desktop)* / Off *(Mobile)* | Displays experience points on the status bar. |
| **Right-Aligned on 2nd Row** | On / Off | Off | Moves the display location of score, experience points and gold to the 2nd status bar row. |
| **Show Status Screen** | On / Off | Off | Toggle for showing the status screen. The same as tapping the middle area of the status bar. |

## 🖥️ Interface Settings

| Setting Name | Options / Values | Default | Description |
| :----------- | :--------------: | :-----: | :---------- |
| **Grid** | On / Off | Off | Determines if the game shows grid lines in the game for easier tile position discernment. |
| **Grid Opacity** | Default (100%) / 5% to 100% | Default (100%) | Adjusts the opacity of the grid lines if they are shown. |
| **Hit Point Bars** | On / Off | Off | Determines if the game shows hit point bars under the player character, pets, and monsters. |
| **Player Mark** | On / Off | Off | Determines if a green targeting icon is displayed above the player character. |
| **Targeting** | On / Off | Off | Determines if a red targeting icon is displayed above hostile monsters. |
| **Show Pets** | On / Off | On | Determines if the game shows pet icons in the top of the game screen (under the game status bar). |
| **Pet Rows** | 1 to 4 / Maximum | 2 | Determines how many rows of pet icons are allowed in the top of the screen. |
| **Orbs** | On / Off | On | Determines if health and mana orbs are shown in the top left corner of the screen. |
| **Show Max Hit Points** | On / Off | Off | Determines if maximum hit points are shown under the current hit points in the health orb. |
| **Show Max Mana** | On / Off | Off | Determines if maximum mana is shown under the current mana in the mana orb. |
| **Messages** | 1 to 50 | 5 | Determines the number of messages shown in the bottom left corner of the screen. |
| **Show All** | On / Off | Off | Toggle for showing all messages. The same as tapping the message area in the game screen. |
| **Walk Arrows** | On / Off | On | Determines if there are walk arrows when Travel Mode is disabled. |
| **Default Auto-Center** | On / Off | On | Determines if the Auto-Center button in the game screen is enabled by default. |

## 🖌️ Drawing Settings

| Setting Name | Options / Values | Default | Description |
| :----------- | :--------------: | :-----: | :---------- |
| **Lighter Unlit Areas** | On / Off | On | **Off:** Unlit areas are darker.<br>**On:** Unlit areas are lighter. |
| **Colored X-Ray Vision** | On / Off | On | Determines whether tiles and creatures seen through X-Ray Vision are highlighted with a semi-transparent blue overlay tint. |
| **Draw Wall Ends** | On / Off | On | Determines if the game draws wall end graphics. Can be disabled to save processor time. |

## ✨ Effects Settings

| Setting Name | Options / Values | Default | Description |
| :----------- | :--------------: | :-----: | :---------- |
| **Damage Flash** | On / Off | Off | **Off:** The map edges do not flash.<br>**On:** The edges of the map flash red when you lose hit points, stronger with the share of your maximum hit points that you lose. Quick hits add up. If you lose a level, the flash is violet. The edges flash at most twice a second. |
| **Critical Health Glow** | On / Off | On | **Off:** The map edges do not glow for critical health.<br>**On:** The edges of the map glow red for as long as the critical mark is shown. The glow slowly swells and ebbs, faster as your hit points run out, and is dark red if you have mummy rot. With more than one danger, the colors alternate. |
| **Critical Status Glow** | On / Off | On | **Off:** The map edges do not glow for deadly conditions.<br>**On:** The edges of the map glow slowly in the color of the condition: golden for petrification, green for slime, blue for strangulation, cyan for suffocation, white for food poisoning, and crimson for terminal illness. With more than one danger, the colors alternate. |
| **Orb Effects** | On / Off | Off | **Off:** The health orb shows only your hit points.<br>**On:** The glass of the health orb flashes red when you lose hit points, and violet when you lose a level. The orb glows red when your health is critical, and in the color of a condition that is about to kill you. With more than one danger, the colors alternate. Has no effect when the orbs are hidden. |
| **Breathing Animations** | On / Off | On | Determines if the game shows the breathing animations of various creatures. |
| **Item Twinkles** | On / Off | On | **Off:** Items never twinkle.<br>**On:** Wands, rings, amulets, gems, coins, items of gold, platinum, orichalcum, mithril, adamantium, or crystal, and exceptional, mythic, or elementally enchanted items twinkle now and then, less often once you have seen them up close. Weapons twinkle only when they are one of those. Keys, candles, and other small items that you have not examined twinkle a few times each. |

## 📏 Format Settings

| Setting Name | Options / Values | Default | Description |
| :----------- | :--------------: | :-----: | :---------- |
| **Metric System** | On / Off | Off | Enables the metric system, displaying weights in kilograms (`kg`), grams (`g`), or tons. If disabled (default), the game uses the imperial system, displaying weights in pounds (`lbs` / `lb`), ounces (`oz`), or hundredweights (`cwt`). Mirrors the `metric_system` option. |
| **Show Dice as Ranges** | On / Off | On | Converts traditional D&D-style dice notation (like `2d6`) into a simple range (like `2-12`) in item descriptions. If disabled, traditional XdY notation is used. Mirrors the `show_dice_as_ranges` option. |
| **Show Damage Formula** | On / Off | Off | Shows the underlying dice formula (e.g., `1d6+2`) used to calculate an item's damage when examining it. Mirrors the `show_damage_formula` option. |

## 🎨 Menu Appearance Settings

| Setting Name | Options / Values | Default | Description |
| :----------- | :--------------: | :-----: | :---------- |
| **Menu Fade Effects** | On / Off | On | Determines whether the texts in the menu and text pages fade in and out when opening and closing the page. Only available on Android. |
| **Improved Menu Images** | On / Off | On | **Off:** Nearest neighbour (faster but worse quality).<br>**On:** Bilinear interpolation (slower but better quality). |
| **Highlighted Menu Keys** | On / Off | On *(Desktop)* / Off *(Mobile)* | **Off:** Hotkeys are grayed.<br>**On:** Hotkeys are colored black/white based on light/dark mode. |
| **Show Equipment Icons** | On / Off | On | Displays equipment slot icons in the inventory menu. |
| **Equipment Flip Animation** | On / Off | On | Enables a 3D flip animation when moving between inventory and equipment screens. |
| **Worn Shows Equipment** | On / Off | On | Determines whether the worn item command (`]`) shows a full graphical equipment screen with all body slots or a plain text list of currently worn items. Mirrors the `worn_shows_equipment` option. |

## 🕹️ Behavior Settings

| Setting Name | Options / Values | Default | Description |
| :----------- | :--------------: | :-----: | :---------- |
| **Empty Wish is Nothing** | On / Off | On | **Off:** A random item is received if the wish is left blank.<br>**On:** Nothing is received. Keep on to preserve wishless conduct. |
| **Character Click Action** | On / Off | Off | Binds clicking or tapping on the player character to execute an action appropriate to the location (e.g., descending stairs or resting). Mirrors the `self_click_action` option. |
| **OK on Double Click** | On / Off | Off | Double-clicking a menu item also presses OK button automatically in menus. |
| **Get Position Arrows** | On / Off | Off | When asked to select a location, the location is selected by moving around a tile-based game cursor using arrow icons or keyboard, rather than clicking a location on the map. Looking at the map follows **Look Arrows** instead. |
| **Look Arrows** | On / Off | Off *(Desktop)* / On *(Mobile)* | **On:** When you look at the map, for example with Far Look (`/`), travel mode turns off for the prompt. With **Walk Arrows** on, the arrows then move the cursor one square at a time, the message line describes each square, and the middle of the arrows picks the square. This suits touch screens, where a tap would pick at once.<br>**Off:** A click or tap picks the square to describe, and Far Look asks for the next square until you cancel. On the desktop versions, with **Hover in Get Position** on, moving the pointer moves the cursor and describes each square. |
| **Hover in Get Position** | On / Off | On *(Desktop)* / Off *(Mobile)* | **On:** In every location prompt without arrows, moving the mouse or a hovering pen moves the cursor, and a click or tap picks the square under it. Over the game's buttons, orbs and status bar the cursor stays where it is. A prompt that uses arrows (**Get Position Arrows**, **Look Arrows**) is moved with the arrows instead. Hovering works on the desktop versions; elsewhere the cursor moves with keys, the controller or the arrows.<br>**Off:** Hovering does not move the cursor. While aiming an area spell or scroll, the first click or tap moves the cursor and its preview, and a click or tap on the cursor's square casts. Holding does nothing. |
| **Auto-Dig** | On / Off | On | Automatically attempts to dig through solid rock or walls when moving into, clicking, or tapping them if wielding a suitable digging tool (like a pick-axe or mattock). Mirrors the `autodig` option. |
| **Ignore Stopping** | On / Off | Off | Prevents automated pathfinding travel from stopping when your character passes over items, closed doors, or engravings. Mirrors the `ignore_stopping` option. |
| **Quick Engrave Text** | Text String | None | The default text written when using the quick engrave command. Mirrors the `engrave_quicktext` option. The ▼ button next to the text field lists the last 20 texts you have used, newest first: select one to use it, × removes one, and **Clear History** removes them all from the device. |
| **Quick Engrave Style** | Always ask / Always finger / Last item | Always ask | Selects which engraving method or tool is automatically chosen when executing the quick engrave command: ask every time, always use finger, or use last item. Mirrors the `engrave_quickstyle` option. |

## ⌨️ Keyboard Settings

| Setting Name | Options / Values | Default | Description |
| :----------- | :--------------: | :-----: | :---------- |
| **Key Bindings** | Edit | None | *(Desktop, and Android and iOS with a hardware keyboard)* Opens the [[Key Bindings]] screen, where you can give game commands, movement, and interface actions keys of your own, apply presets such as WASD, save your own presets, and undo or reset your changes. |
| **Default Vi-Keys** | On / Off | Off | **Off**: The default setting for the `number_pad` option is `2` (numbers for movement).<br>**On**: The default setting is `0` (vi-keys for movement). |
| **Show Keyboard Shortcuts** | On / Off | On *(Desktop)* / Off *(Mobile, Steam Deck)* | Determines if keyboard shortcuts are shown in menus. |
| **Disable Windows Key** | On / Off | Off | *(Windows only)* Prevents the Windows key from opening the Start menu, to avoid accidental focus loss during gameplay. |
| **Allow Option Keys** | On / Off | Off | *(macOS only)* **Off:** Option works as Alt, so Option and a key is that key's Alt command.<br>**On:** Option and a key types the character your keyboard layout puts there when it is a regular character, such as `@` on Option+2 in the Finnish layout. Other Option combinations remain Alt commands. |

## 🖱️ Mouse Settings

These settings appear only on the desktop versions, including the Steam Deck. [[Desktop Features]] describes each action and the default actions of each role.

| Setting Name | Options / Values | Default | Description |
| :----------- | :--------------: | :-----: | :---------- |
| **Right Mouse Button** | Action | By Role | Configures the game command bound to a right mouse button click. The default "by role" setting triggers role-specific default actions. Mirrors the `right_click_command` option. |
| **Middle Mouse Button** | Action | By Role | Configures the game command bound to a middle mouse button click. The default "by role" setting triggers role-specific default actions. Mirrors the `middle_click_command` option. |

## 🎮 Controller Settings

These settings appear on the Steam Deck, and on desktop Linux, macOS, Windows, Android, and iOS once a controller has been detected. See [[Steam Deck Controls]].

| Setting Name | Options / Values | Default | Description |
| :----------- | :--------------: | :-----: | :---------- |
| **Use Controller** | On / Off | On | Determines if you can play with a game controller or the Steam Deck's built-in controls. |
| **Hide Command Bar** | On / Off | On | Hides the command bar and the OK and Cancel buttons of menus while you are using the controller. They keep their space, so nothing on the screen moves. A touch outside the visible buttons, the mouse, a key, or disconnecting the controller brings them back. When off, the **Bar Commands** section is also shown. |
| **Hide Stone Buttons** | On / Off | On | Hides the image buttons in the top-right corner of the game screen, such as Menu, Cancel, and Minimap, while you are using the controller. A touch outside the visible buttons, the mouse, a key, or disconnecting the controller brings them back. |
| **Move Left Buttons** | On / Off | On | Available only while **Hide Stone Buttons** is on. Affects only a landscape screen, while you are using the controller.<br>**On:** The buttons below the health and mana orbs (Monster, Polearm, Effects, Wield Last, and Skills) move to the top-right corner, where the hidden stone buttons were, so that they do not cover the messages. At most four of them show there.<br>**Off:** They stay below the orbs, as they always do on a portrait screen. |
| **Play Style** | Directional / Traditional | Directional | How you move and fight on the map with the controller.<br>**Directional:** Your character faces a direction. A attacks or talks to what is in front, holding X turns in place, and a command that asks for a direction goes the way you face. See [[Directional Play Style]].<br>**Traditional:** Walking into a monster attacks it, A does what is possible on your own square, and a radial menu asks for directions. See [[Traditional Play Style]]. |
| **Grid While Turning** | On / Off | On | Shown only while **Play Style** is Directional.<br>**On:** While you hold X to turn, the map shows its grid, which helps you line up a direction and count squares. **Grid Opacity** sets how strong the grid is.<br>**Off:** The grid shows only when **Grid** is on.<br>The grid is not drawn in ASCII graphics. |
| **Aim and Confirm** | On / Off | Off | Shown only while **Play Style** is Traditional.<br>**On:** Tilting the left stick aims at the square next to you in that direction without moving: a gold chevron points at it, and a hostile monster there is tinted red. A moves there, and holding A keeps moving. R1 + A, or L3 and then A, runs. With the stick centered, A works as usual, and the D-pad still moves at once.<br>**Off:** The left stick moves as soon as you tilt it. |
| **Hint Size** | 100% to 200% | 100% | The size of the controller button hints: the strip at the bottom of the game screen, the hints in the Wiki, Overseer and file dialogs, and the hints below radial menus. Menus, text windows and messages also follow **Menu and Text Size**; the rest of the game's text follows **Screen Scale**. |
| **R2 Action** | Command | By Role | The command R2 runs when pressed alone. If the command asks for a direction, it goes the way you face in the Directional play style. In the Traditional play style, keep R2 held to choose the direction in a radial, and release R2 to confirm. **By Role** runs Cast Quick for Healers, Monks, Priests and Wizards, whose new games start with Magic Arrow or Minor Healing as the quick spell, or Cast while no quick spell is set; Polearm for Knights; and Fire for the others. |
| **L2 Action** | Command | Kick | The command L2 runs when pressed alone. By Role works here too. |
| **L1 + R2 Action** | Command | Cast | The command R2 runs while you hold L1. **By Role** picks Cast, which opens your spell list, for Healers, Monks, Priests and Wizards, and Throw for the others. |
| **R1 + L2 Action** | Command | Throw | The command L2 runs while you hold R1. By Role works as in **L1 + R2 Action**. |
| **Back Grip L4** | Command | None | Configures the command bound to the L4 back grip. Does nothing while you hold L1 or R1, or B in the Directional play style, to prevent accidental presses. Needs GnollHack's Steam Input layout. Appears only when the controller has back grips. |
| **Back Grip L5** | Command | None | Configures the command bound to the L5 back grip. Does nothing while you hold L1 or R1, or B in the Directional play style, to prevent accidental presses. Needs GnollHack's Steam Input layout. Appears only when the controller has back grips. |
| **Back Grip R4** | Command | None | Configures the command bound to the R4 back grip. Does nothing while you hold L1 or R1, or B in the Directional play style, to prevent accidental presses. Needs GnollHack's Steam Input layout. Appears only when the controller has back grips. |
| **Back Grip R5** | Command | None | Configures the command bound to the R5 back grip. Does nothing while you hold L1 or R1, or B in the Directional play style, to prevent accidental presses. Needs GnollHack's Steam Input layout. Appears only when the controller has back grips. |

## 🔘 Quick Radials Settings

When the Controller section is shown and **Use Controller** is on, this section sets the eight actions of the Right Quick and Left Quick radial menus, in **Right Quick 1** to **Right Quick 8** and **Left Quick 1** to **Left Quick 8**. See [[Steam Deck Controls]].

## 📱 Bar Commands Settings

This section enables you to specify which commands are displayed in the command bar. It is hidden when the Controller section is shown and both **Use Controller** and **Hide Command Bar** are on.

## 🔊 Volume Settings

| Setting Name | Description |
|---|---|
| **Master** | Changes the volume of all sounds and music. |
| **Music** | Changes the volume of music. |
| **Ambient** | Changes the volume of ambient sounds. |
| **Dialogue** | Changes the volume of voice overs. |
| **Effects** | Changes the volume of sound effects. |
| **Interface** | Changes the volume of interface sounds, such as button clicks. |

## 📢 Forum Posting Settings

| Setting Name | Options / Values | Default | Description |
| :----------- | :--------------: | :-----: | :---------- |
| **Post Game Progress** | On / Off | Off | Posts updates of new events of your journey to a selected channel on a Discord Server. |
| **Webhook Link** | URL | player-log channel on the GnollHack Discord server | Specifies the webhook link to the channel on a Discord server where your game progress is posted. |
| **Post Diagnostic Data** | On / Off | Off | Enables posting of anonymous game diagnostics and crash logs to the developer server. |

## 🌐 Server Posting Settings

| Setting Name | Options / Values | Default | Description |
| :----------- | :--------------: | :-----: | :---------- |
| **Account** | URL | account.gnollhack.com | Enables you to access and specify the GnollHack Server web address. |
| **User Name** | Text | None | Your user name on the GnollHack server. |
| **Password** | Text | None | Your password on the GnollHack server. |
| **Post Top Scores** | On / Off | Off | Posts your score to the GnollHack Server when your game has ended. |
| **Share Bones Files** | On / Off | Off | Posts bones files to the server, and allows you to encounter other players' dead characters' ghosts (if Allow Ghost Levels is on). |
| **Use Blacklist** | On / Off | Off | Determines whether to use blacklist or whitelist in blocking unwanted users' bones files. |
| **Whitelist/Blacklist** | Comma-separated names | None | List of allowed or blocked user names on the GnollHack server for bones files. |
| **Save File Tracking** | On / Off | Off | *(Desktop only)* Determines whether the save files are tracked by the GnollHack Server. |

## 📹 Replays Settings

| Setting Name | Options / Values | Default | Description |
| :----------- | :--------------: | :-----: | :---------- |
| **Record Game** | On / Off | Off | Determines whether the game records a replay of your game. |
| **Show Recording** | On / Off | On | Determines whether a red dot appears on the status bar to indicate that game recording is on. |
| **Auto-Upload to Cloud** | On / Off | Off | Determines whether the saved replay is automatically uploaded to an Azure cloud storage. Needs a GnollHack account under **Server Posting**, or a custom **Cloud Storage**. |
| **Cloud Storage** | URL / Edit | None | Specifies a custom Azure cloud storage connection string to upload replays to. |

## 🐺 Gnoll Overseer Settings

These settings control the core in-game behavior of the [[Gnoll Overseer|/Guides/Introduction to Gnoll Overseer]], the optional in-game AI advisor. The Overseer is free and fully opt-in: nothing is sent to it during play until you open it. Opening it from a game sends a snapshot of your game (if **Send Game Context** is on), and the Overseer greets you right away.

| Setting Name | Options / Values | Default | Description |
| :----------- | :--------------: | :-----: | :---------- |
| **Send Game Context** | On / Off | On | Determines whether a snapshot of your current game (character attributes, inventory, surrounding dungeon tiles, and recent messages) is sent to the Overseer when you open it during gameplay. With this off, the Overseer can answer only general questions. |
| **Client Data Access** | On / Off | On | Determines whether the Overseer may request additional data from your game client, such as the full message history. This data is sent to your AI provider for processing. |
| **Data Consent** | Accepted / None | None | Shows whether you have accepted the AI data processing disclosure. This is not a toggle: press **Revoke** to withdraw your consent, and the disclosure will appear again the next time you open the Overseer. |

> 💡 **Whether the Overseer may give spoilers, how detailed its answers are, choosing an AI model, providing your own API key (BYOK), and managing conversation history are all set in the Overseer web interface at [overseer.gnollhack.com](https://overseer.gnollhack.com), not in these settings.** See [[/Guides/Advanced Guide to Gnoll Overseer]] and [[Overseer AI Providers]].

## 🛠️ System Settings

| Setting Name | Options / Values | Default | Description |
| :----------- | :--------------: | :-----: | :---------- |
| **Developer Mode** | On / Off | Off | Activates [[Developer Mode]], which enables [[Wizard Mode]] and editing the [[options]] file. |
| **Debug Logging** | On / Off | Off | Debug information is written in the app log. |
| **Low-Level Logging** | On / Off | Off | Extensive logging of various low-level events. Can clog the app log quickly. |
| **Screen Logging** | On / Off | Off | Toggles printing of log messages directly on the game screen. |
| **Frame Time Profiler** | On / Off | Off | Gathers data on frame times, to investigate stuttering. Requires [[Developer Mode]]. |
| **Frame Marker** | On / Off | Off | Draws an overlay along the top edge of the game screen that identifies each displayed frame, so that frames can be told apart when the screen is filmed. Shown only while the frame time data is being recorded. Requires [[Developer Mode]]. |
| **Debug Post Channel** | On / Off | Off | Use an alternative post channel instead of the one specified under Post Game Progress. |
| **Show Memory** | On / Off | Off | Shows the current managed memory usage on the game screen. |
| **Low Disk Space Warning** | On / Off | On | Displays a warning if free disk space is low (less than 5 GB) to prevent save game corruption. |
| **Crash Info Warnings** | On / Off | On | *(Android only)* Shows a notice when GnollHack starts if Android closed it during the previous session because the device ran out of memory, with advice on freeing memory. Not shown on the first start after an update or a fresh install. |
| **Load Sound Banks** | On / Off | On | Determines if the sound banks are loaded. Can be disabled to save memory, but the game will have no sounds. |
| **Streaming Banks to Memory** | On / Off | Off | **Off:** Streamed from their default location (or to disk).<br>**On:** Read to memory and streamed from there (uses more memory). |
| **Streaming Banks to Disk** | On / Off | Off | **Off:** Streamed from their default location (or to memory).<br>**On:** Copied to the storage and streamed from there (uses more storage space). |
| **Longer Message History** | On / Off | Off | Shows 16,384 last messages instead of 250, and adds a search bar. Switches off automatically for performance reasons upon adding new messages or restarting. |
| **Hide Message History** | On / Off | Off | The game will not show latest messages at all. Useful for taking cleaner screenshots. |
| **Use Single Dumplog** | On / Off | On | **Off:** The game asks whether to open plain text or HTML dumplog.<br>**On:** Opens the dumplog based on the **Use HTML Dumplog** setting. |
| **Use HTML Dumplog** | On / Off | On | If **Use Single Dumplog** is **On**, determines if the dumplog is plain text (**Off**) or HTML (**On**). |
| **GZip Replay Compression** | On / Off | On | **Off:** Zip format is used.<br>**On:** GZip format is used. |
| **Platform Render Loop** | On / Off | On | **Off:** UI framework specific animation system is used.<br>**On:** Platform-specific render loop linking to display refresh rate is used. |
| **Runtime GL Effects** | On / Off | Off | *(Experimental)* Enables runtime GL shaders for advanced visual effects on the map. |
| **GL Only on Map** | On / Off | Off | **Off:** Skia GL rendering is used on map, menus, and more commands page.<br>**On:** Skia GL rendering is used only on map. Other pages use CPU-based rendering. |
| **Mipmapping on Map** | On / Off | Off | *(Android, iOS, and Windows only)* Toggles whether mipmapping is used in map rendering. Mostly obsolete. |
| **Adjust Rectangles** | On / Off | On | Toggles whether the game adjusts tile rectangles to prevent Skia from drawing non-existing lines between tiles. |
| **Fix Filtering** | On / Off | On *(iOS)* / Off *(Others)* | Adjusts texture coordinates to prevent graphics filtering artifacts on some devices. |
| **Tile Batching** | On / Off | On | *(All platforms except iOS)* **Off:** Every floor and carpet tile is drawn with its own draw call.<br>**On:** Such tiles are collected and drawn in a single batched call, which saves processor time. |
| **Text Caching** | On / Off | On *(Android, Windows)* / Off *(iOS)* | *(Android, iOS, and Windows only)* **Off:** Text is reshaped on every frame.<br>**On:** Shaped text is cached and reused, which reduces memory allocation and makes garbage collection pauses less frequent, at the cost of some extra memory. |
| **Direct GL Draw** | On / Off | On *(Android 12 and later)* / Off *(Older)* | *(Android only)* **On:** The map is drawn on its own display surface, which the system composites directly. This is usually smoother.<br>**Off:** The map is drawn into a texture that is composited with the rest of the game screen. Try this if the map flickers, stays black, or shows graphical glitches.<br>Cannot be changed during a game. Takes effect when the next game or replay starts. |
| **Metal Rendering** | On / Off | On *(macOS)* / Off *(iOS)* | *(iOS and macOS only)* **Off:** The game is drawn with OpenGL (OpenGL ES on iOS), which Apple has deprecated but which still works.<br>**On:** The game is drawn with Metal, Apple's current graphics interface.<br>On macOS, the change takes effect when GnollHack is started next time. On iOS, it takes effect when the next game or replay starts. |
| **Application Menu Entry** | On / Off | Varies | *(Linux AppImage only)* **On:** GnollHack has an entry with its icon in your desktop's application menu, which starts this AppImage file. If you move the AppImage, the entry follows it the next time you start the game from the new place.<br>**Off:** The entry and its icon are removed. Other menu entries are not affected.<br>The switch is disabled when an AppImage manager, such as Gear Lever or AppImageLauncher, already has an entry for this file. |
| **On Switching Apps** | Save Game / Checkpoint | Save Game on phones and tablets, Checkpoint on computers | **Save Game**: The game is automatically saved and restored when the player returns. Menus close.<br>**Checkpoint**: The game creates a checkpoint and doesn't close menus, but recovers to checkpoint if terminated. |
| **Map GPU Cache** | Number | Varies | Determines the cache size for Skia GPU rendering for the map. Large numbers can lead to out of memory. |
| **Menu GPU Cache** | Number | Varies | Determines the cache size for Skia GPU rendering for the menu and more commands pages. |
