#!/usr/bin/env python3
"""Check the Graphical NetHack Ports and Variants pages against their own entries.

Usage:
    python check_ports_page.py [root]

The list is seven pages: the hub, "Graphical NetHack Ports and Variants.md", and
six subpages in the "Graphical NetHack Ports" folder. They are found under root,
which defaults to the repository root, three directories above this file. Each
problem is printed on its own line as path:line: message, and the exit code is 1
when there is any. The script checks the pages' format and internal consistency:
the entry headings, the entries' first lines with their Since years and input icons, their bodies (the
lead, the labeled fact bullets, and the Get it line), and the signing marks of their link lines, the
two At a Glance tables with their header rows and Since cells, the artwork table, the order of the sections of the
hub and of the Which One to Pick page, the links from How to Use This List on the hub to the Which
One to Pick page and the three entry pages, the lists on the Which One to Pick page with their
headings and the index that links them, and the links between the seven pages. It cannot check
facts about the projects.

The icons are written as escapes so that this file stays ASCII.
"""

import datetime
import re
import sys
from pathlib import Path

VS16 = "\ufe0f"
MIDDLE_DOT = " \u00b7 "
# Between a list item's name, with its note, and its icons.
ITEM_SEPARATOR = "\u00b7"

STAR = "\u2b50"
BOLT = "\u26a1"
CURRENT = "\u2705"
OLDER = "\U0001f570"
WEB = "\U0001f30d"
DESKTOP = "\U0001f5a5"
MUSIC = "\U0001f3b5"
MUTED = "\U0001f507"
MAC = "\U0001f4f1"
KEYPAD = "\U0001f520"
CLOUD = "\u2601"
WARNING = "\u26a0"
GREEN = "\U0001f7e2"
YELLOW = "\U0001f7e1"
EXPERIMENT = "\U0001f9ea"
STORE = "\U0001f3ea"
DOWNLOAD = "\U0001f4be"
ART_ORIGINAL = "\U0001f3a8"
ART_AI = "\U0001f916"
ART_EXISTING = "\U0001f9e9"
ART_GENERIC = "\U0001f4e6"
ART_BORROWED = "\u2696"
ART_UNSTATED = "\u2754"
INFO = "\u2139"
SIGNED = "\U0001f6e1"
SIGN_UNKNOWN = "\u2753"
UNSIGNED = "\u2b55"
KEYBOARD = "\u2328"
MOUSE = "\U0001f5b1"
TOUCH = "\U0001f446"
GAMEPAD = "\U0001f3ae"

# The input icons, in the order they appear in an Input field, and the field of a
# version that has none of them.
INPUT_ORDER = (KEYBOARD, MOUSE, TOUCH, GAMEPAD)
INPUT_ORDER_TEXT = "\u2328\ufe0f \U0001f5b1\ufe0f \U0001f446 \U0001f3ae"
NO_INPUT = "\u2014"
# The input methods that are primary on each class of platform. An entry may show
# an input icon only when one of its link lines names a platform of such a class.
PRIMARY_INPUTS = (
    (re.compile(r"\b(Android|iPhone|iPad|mobile web browsers|tablets)\b"), (TOUCH,)),
    (re.compile(r"\b(Windows|macOS|Linux|MS-DOS)\b|\bDesktop (and mobile )?web browsers\b"),
     INPUT_ORDER),
    (re.compile(r"\bSteam Deck\b"), (TOUCH, GAMEPAD)),
    (re.compile(r"\b(Nintendo 3?DS|Meta Quest)\b"), (GAMEPAD,)),
)

# The signing marks, best first: signed, not confirmed, not signed.
SIGN_MARKS = (SIGNED, SIGN_UNKNOWN, UNSIGNED)
# A platform whose name starts with one of these gets a signing mark after it.
SIGNABLE = ("Windows", "macOS", "Android", "iPhone", "iPad")
SIGNABLE_NAME = re.compile(r"^(" + "|".join(SIGNABLE) + r")\b(?: \([^)]*\))?")
# Platforms whose apps always come from the App Store, so are always signed.
APP_STORE_ONLY = ("iPhone", "iPad")
# The device lists that show the signing mark of their platforms.
SIGN_LISTS = {
    "iPhone or iPad": ("iPhone", "iPad"),
    "Android phone or tablet": ("Android",),
    "Mac": ("macOS",),
    "Windows PC": ("Windows",),
}
# The line that stands before the link list of every entry.
GET_IT = "**Get it:**"
# The labels of an entry's fact bullets, in the order they appear in an entry.
ENTRY_LABELS = (
    "Game", "Graphics", "Art icons", "Features", "Sound", "Languages", "Controls", "Saves",
    "Online play", "Offline play", "Requirements", "Install", "Development", "Name")
# The most visible characters a lead and the text of a fact bullet may have.
LEAD_MAX = 300
BULLET_MAX = 400
LABEL_BULLET = re.compile(r"^- \*\*([^*:]+):\*\* (.+)$")
# A platform list is split at the commas that are not inside parentheses.
PLATFORM_SPLIT = re.compile(r", (?![^(]*\))")

NEEDS_VS16 = (OLDER, DESKTOP, KEYBOARD, MOUSE, CLOUD, WARNING, ART_BORROWED, SIGNED)
ITEM_ICONS = (STAR, BOLT, CURRENT, OLDER, WEB, DESKTOP, MUSIC, ART_ORIGINAL) + SIGN_MARKS + (
    MAC, KEYPAD, CLOUD, WARNING)
MARK_ORDER = (MAC, KEYPAD, DESKTOP, CLOUD, WARNING)
# The first art icon is the default look; the others, in this order, are for the
# other tile sets a player can select.
ART_ORDER = (ART_ORIGINAL, ART_AI, ART_EXISTING, ART_GENERIC, ART_BORROWED)
ART_ICONS = ART_ORDER + (ART_UNSTATED,)
# An art icon that needs an explanation in the Notes cell even when it stands alone.
ART_NEEDS_NOTE = (ART_AI, ART_GENERIC, ART_BORROWED, ART_UNSTATED)
ART_ORDER_TEXT = "\U0001f3a8 \U0001f916 \U0001f9e9 \U0001f4e6 \u2696\ufe0f"
STATUS_NAMES = {
    GREEN: "**In active development**",
    YELLOW: "Maintained",
    EXPERIMENT: "**Experiment**",
}
STATUS_GROUP = {GREEN: 1, YELLOW: 1, EXPERIMENT: 2}
# The second field of an entry's first line: the year work on the project began.
SINCE_FIELD = re.compile(r"^Since (\d{4})$")
# The year of NetHack's first release; no project on the list began earlier.
SINCE_MIN = 1987

# The seven pages: key, path under the root, wikilink path, and the H1 on the first
# line. The hub takes its title from its file name and has no H1.
PAGE_TABLE = (
    ("hub", "Graphical NetHack Ports and Variants.md",
     "/Graphical NetHack Ports and Variants", None),
    ("stores", "Graphical NetHack Ports/Online Stores.md",
     "/Graphical NetHack Ports/Online Stores",
     "Graphical NetHack Ports in Online Stores"),
    ("install", "Graphical NetHack Ports/Install on Your Device.md",
     "/Graphical NetHack Ports/Install on Your Device",
     "Graphical NetHack Ports to Install on Your Device"),
    ("web", "Graphical NetHack Ports/Play in a Web Browser.md",
     "/Graphical NetHack Ports/Play in a Web Browser",
     "Graphical NetHack Ports to Play in a Web Browser"),
    ("pick", "Graphical NetHack Ports/Which One to Pick.md",
     "/Graphical NetHack Ports/Which One to Pick",
     "Which Graphical NetHack Port to Pick?"),
    ("art", "Graphical NetHack Ports/Artwork and Credits.md",
     "/Graphical NetHack Ports/Artwork and Credits",
     "Artwork and Credits of Graphical NetHack Ports"),
    ("unlisted", "Graphical NetHack Ports/Unmaintained and Not Listed.md",
     "/Graphical NetHack Ports/Unmaintained and Not Listed",
     "Unmaintained and Unlisted Graphical NetHack Ports"),
)
# A wikilink path that starts like this names one of the seven pages.
LIST_LINK_PREFIX = "Graphical NetHack Ports"

GLANCE_SECTION = "At a Glance"
# The At a Glance tables, under H3 headings in this order, and the statuses each holds.
GLANCE_TABLES = (
    ("In Active Development and Maintained", (GREEN, YELLOW)),
    ("Experiments", (EXPERIMENT,)),
)
# The header row of both At a Glance tables: every column heading except Price links its group in
# Icons Used in This List, so Price is the only unlinked heading.
GLANCE_HEADER = (
    "| [[Port or Variant|#port-or-variant]] | [[Game|#game]] | [[Get It|#get-it]] | [[Status|#status]] "
    "| [[Since|#since]] | [[Audio|#audio]] | [[Art|#art]] | [[Input|#input]] | Price | [[Runs On|#runs-on]] |")
# The row under a table's header row.
TABLE_DELIMITER = re.compile(r"^\|\s*:?-")
TILE_SET_HEADING = "Tile Sets Shared by Several Projects"
TILE_SET_ANCHOR = "tile-sets-shared-by-several-projects"
# The page each section the checker reads must be on. The lists are read from
# the third-level headings of the pick page, and the artwork rows from the art
# page before the tile set heading.
SECTION_PAGES = {
    GLANCE_SECTION: "hub",
    TILE_SET_HEADING: "art",
}
# The second-level sections of the hub and of the pick page, in order, without their icons.
SECTION_ORDER = {
    "hub": (
        "How to Use This List", "At a Glance", "Icons Used in This List", "Most Developed Interfaces",
        "Unmaintained and Not Listed", "Artwork and Credits Details", "About This List", "Learn More",
        "Validity"),
    "pick": (
        "Jump to a List", "Order and Signs", "By Device", "By Controls", "By Game", "By Language",
        "By Look and Sound", "Online Play", "Offline Play", "Validity"),
}
# The section of the hub that sends a reader to the pick page and to the three entry pages.
HOW_TO_USE = "How to Use This List"
# The keys of the pages that section must link.
HOW_TO_USE_LINKS = ("pick", "stores", "install", "web")
# The section of the pick page that links every list, under one heading per group of lists.
PICK_INDEX = "Jump to a List"
# The third-level headings of the pick page that are not lists.
PICK_NOT_LISTS = {"Signs"}
# The text of a group heading of the index, and a bullet under it: a link and nothing else.
INDEX_GROUP = re.compile(r"^\[\[([^|\]]+)\|#([^\]]+)\]\]$")
INDEX_BULLET = re.compile(r"^- \[\[([^|\]]+)\|#([^\]]+)\]\]$")
# The entry pages and the kind of entry each holds. On an entry page, every
# second-level heading is an entry, named for its project, except the headings
# named in NOT_ENTRIES, and no heading is deeper than the second level.
ENTRY_PAGES = {
    "stores": "store",
    "install": "install",
    "web": "web",
}
NOT_ENTRIES = {"Validity"}

# Lists named for a device hold the installable entries whose link list names
# one of these platforms.
DEVICE_LISTS = {
    "iPhone or iPad": r"\b(iPhone|iPad)\b",
    "Android phone or tablet": r"\bAndroid\b",
    "Mac": r"\bmacOS\b",
    "Windows PC": r"\bWindows\b",
    "Linux PC": r"\bLinux\b",
    "Steam Deck": r"Steam Deck",
}
DESKTOP_WEB_LIST = "Desktop web browser"
MOBILE_WEB_LIST = "Mobile web browser"
TABLET_NOTE = "tablets held sideways, not phones"
MAC_LISTS = {"Mac"}
# A bare macOS means Apple silicon only; a native build for Intel Macs is named.
INTEL_PLATFORM = "macOS (Apple silicon and Intel)"
INTEL_NOTE = "also Intel Macs"
OBSOLETE_MAC_NAMES = ("Apple silicon Mac", "macOS (Apple silicon)")
# Each of these lists holds every project that has its input icon, once.
TOUCH_SCREEN_LIST = "Touch screen"
INPUT_LISTS = {
    "Game controller": GAMEPAD,
    "Mouse": MOUSE,
    TOUCH_SCREEN_LIST: TOUCH,
}
# The lists that show the keypad mark and sort by it.
TOUCH_LISTS = {"iPhone or iPad", "Android phone or tablet", MOBILE_WEB_LIST}
CURRENT_LIST = re.compile(r"^Vanilla NetHack \d")
OLDER_LIST = "An older version of vanilla NetHack"
VARIANT_LIST = "A NetHack variant"
PUBLIC_SERVER_LIST = "Playing on a public server"
# Holds every installable entry except the clients in the public server list,
# and the browser entries that have an Offline play bullet.
OFFLINE_LIST = "Playing without an internet connection"
# Holds every project whose first art icon is the original-artwork icon.
ORIGINAL_ART_LIST = "Original artwork"
ART_TABLE = "Artwork and Credits"
NOTE_CALLOUT = f"> {INFO}{VS16} **Note:**"
WARNING_CALLOUT = f"> {WARNING}{VS16} **Warning:**"

# A link to a heading: [[Text|#anchor]] on the same page, or [[Text|Page#anchor]].
LINK = re.compile(r"\[\[([^|\]]+)\|([^\]|#]*)#([^\]]+)\]\]")
ITEM = re.compile(r"^(\d+)\. \[\[([^|\]]+)\|([^\]|#]*)#([^\]]+)\]\](.*)$")
# What may follow the link of a list item: a note, then the separator and the icons.
ITEM_TAIL = re.compile(rf"^(?: \([^)]*\))?(?: {ITEM_SEPARATOR}(?: \S+)+)?$")
# Any wikilink: an optional text, a page that may be empty, and an optional anchor.
WIKILINK = re.compile(r"\[\[(?:([^|\]]+)\|)?([^\]|#]*)(?:#([^\]|]+))?\]\]")
CELL_SPLIT = re.compile(r"\|(?![^\[]*\]\])")
LINK_LINE = re.compile(r"^- \[[^\]]+\]\([^)]+\): (.+)$")
# The parts of a Game cell: the first, then each one after a comma. A variant other
# than the project itself is named in parentheses.
GAME_FIRST = re.compile(
    rf"^(Vanilla \d[\d.]* ({CURRENT}|{OLDER})( \([^)]+\))?|Variant( \([^)]+\))?)$")
GAME_NEXT = re.compile(
    rf"^(\d[\d.]* ({CURRENT}|{OLDER})( \([^)]+\))?|variant \([^)]+\)|variants)$")
VALIDITY = re.compile(r"^\*\*Last web scan:\*\* [A-Z][a-z]+ \d{1,2}, \d{4}\.$")

problems = []
pages = {}


class Page:
    def __init__(self, order, key, path, link, h1):
        self.order = order
        self.key = key
        self.path = path
        self.link = link
        self.h1 = h1
        self.found = False
        self.lines = []
        self.anchors = set()
        self.sections = set()
        # The second-level headings, as (line number, name without its icon).
        self.headings = []
        self.scan = None

    def add_anchor(self, anchor):
        """Record a heading's anchor. Gollum numbers a repeated one: -1 for the second, then -2."""
        name, number = anchor, 0
        while name in self.anchors:
            number += 1
            name = f"{anchor}-{number}"
        self.anchors.add(name)


def problem(key, line_no, message):
    problems.append((pages[key].order, line_no, pages[key].path, message))


def slug(text):
    """Return the anchor Gollum gives a heading with this text."""
    return re.sub(r"[^0-9a-z]+", "-", text.lower()).strip("-")


def plain(text):
    return text.replace(VS16, "")


def show(icons):
    return " ".join(i + VS16 if i in NEEDS_VS16 else i for i in icons)


def visible(text):
    """Return the text a reader sees: each link is replaced with its text."""
    text = re.sub(r"\[\[([^|\]]+)\|[^\]]+\]\]", r"\1", text)
    text = re.sub(r"\[\[([^\]]+)\]\]", r"\1", text)
    return re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)


def section_name(title):
    return re.sub(r"^[^\w]+", "", title).strip()


class Entry:
    def __init__(self, name, page, kind, line_no):
        self.name = name
        self.anchor = slug(name)
        self.page = page
        self.kind = kind
        self.line_no = line_no
        self.first = None
        self.body = []
        self.star = False
        self.bolt = False
        self.status = None
        # The year of the Since field, or None when the field is not a year.
        self.since = None
        self.music = False
        self.art = []
        self.inputs = []
        self.marks = set()
        self.versions = set()
        self.platforms = []
        self.intel = False
        # The signing marks of the link lines, by signable platform.
        self.signs = {}
        # The labels of the fact bullets, in the order they appear.
        self.labels = []

    def best_sign(self, platforms):
        marks = [m for p in platforms for m in self.signs.get(p, [])]
        return min(marks, key=SIGN_MARKS.index) if marks else None


def check_mac_names(key, line_no, where, text):
    for old in OBSOLETE_MAC_NAMES:
        if old in text:
            problem(key, line_no, f"{where}: '{old}' is no longer a platform name; write 'macOS' or '{INTEL_PLATFORM}'.")


def sign_tokens(text):
    return [t for t in plain(text).split() if t in SIGN_MARKS]


def parse_link_signs(e, line_no, platforms):
    """Check the signing marks of one link line, record them on the entry, and
    return the line's platforms without them."""
    stripped = []
    for part in PLATFORM_SPLIT.split(platforms):
        marks = sign_tokens(part)
        bare = " ".join(t for t in part.split() if plain(t) not in SIGN_MARKS)
        stripped.append(bare)
        m = SIGNABLE_NAME.match(bare)
        if e.kind == "web":
            if marks:
                problem(e.page, line_no, f"Entry '{e.name}': a browser entry gets no signing mark.")
            continue
        if not m:
            if marks:
                problem(e.page, line_no, f"Entry '{e.name}': '{bare}' is not a signable platform and gets no "
                                         "signing mark.")
            continue
        platform = m.group(1)
        if len(marks) != 1:
            problem(e.page, line_no, f"Entry '{e.name}': '{bare}' needs exactly one signing mark, "
                                     f"{' '.join(SIGN_MARKS)}, after the platform.")
        elif not plain(part).startswith(m.group(0) + " " + marks[0]):
            problem(e.page, line_no, f"Entry '{e.name}': the signing mark goes directly after '{m.group(0)}'.")
        if platform in APP_STORE_ONLY and any(s != SIGNED for s in marks):
            problem(e.page, line_no, f"Entry '{e.name}': {platform} apps come from the App Store and are always "
                                     f"{SIGNED}.")
        e.signs.setdefault(platform, []).extend(marks)
    return ", ".join(stripped)


def parse_entry(e):
    if e.first is None:
        problem(e.page, e.line_no, f"Entry '{e.name}' has no first line.")
        return
    line_no, first = e.first
    if any(s in first for s in SIGN_MARKS):
        problem(e.page, line_no, f"Entry '{e.name}': a signing mark goes after a platform in the link list, "
                                 "never on the first line.")
    fields = first.split(MIDDLE_DOT)
    if len(fields) not in (6, 7):
        problem(e.page, line_no, f"Entry '{e.name}': the first line needs 6 or 7 fields separated by ' \u00b7 '.")
        return
    head = re.match(
        rf"^(?:({STAR}) )?(?:({BOLT}) )?({GREEN}|{YELLOW}|{EXPERIMENT}) (.+)$", plain(fields[0])
    )
    if not head:
        problem(e.page, line_no, f"Entry '{e.name}': the first field must be [\u2b50 ][\u26a1 ]status icon and status name.")
    else:
        e.star = bool(head.group(1))
        e.bolt = bool(head.group(2))
        e.status = head.group(3)
        if head.group(4) != STATUS_NAMES[e.status]:
            problem(e.page, line_no, f"Entry '{e.name}': status icon and name '{head.group(4)}' do not match.")
    since = SINCE_FIELD.match(fields[1])
    if not since:
        problem(e.page, line_no, f"Entry '{e.name}': the second field must be 'Since' and a four-digit year, "
                                 "such as 'Since 2019'.")
    else:
        e.since = int(since.group(1))
        this_year = datetime.date.today().year
        if not SINCE_MIN <= e.since <= this_year:
            problem(e.page, line_no, f"Entry '{e.name}': the Since year {e.since} is not between {SINCE_MIN} "
                                     f"and {this_year}.")
    audio = fields[3].strip()
    if audio not in (MUSIC, MUTED):
        problem(e.page, line_no, f"Entry '{e.name}': the fourth field must be the audio icon alone.")
    e.music = audio == MUSIC
    art = plain(fields[4]).split()
    if not art or any(a not in ART_ICONS for a in art):
        problem(e.page, line_no, f"Entry '{e.name}': the fifth field must hold one or more art icons and nothing else.")
    e.art = [a for a in art if a in ART_ICONS]
    if len(set(e.art)) != len(e.art):
        problem(e.page, line_no, f"Entry '{e.name}': an art icon is repeated.")
    if ART_UNSTATED in e.art[1:]:
        problem(e.page, line_no, f"Entry '{e.name}': \u2754 can only be the first art icon.")
    later = [a for a in e.art[1:] if a in ART_ORDER]
    if later != sorted(later, key=ART_ORDER.index):
        problem(e.page, line_no, f"Entry '{e.name}': the art icons after the first must be in the order {ART_ORDER_TEXT}.")
    inputs = plain(fields[5]).split()
    e.inputs = [i for i in INPUT_ORDER if i in inputs]
    if inputs != [NO_INPUT] and (not inputs or any(i not in INPUT_ORDER for i in inputs)):
        problem(e.page, line_no, f"Entry '{e.name}': the sixth field must hold one or more input icons and nothing "
                                 f"else, or '{NO_INPUT}' alone.")
    elif inputs != [NO_INPUT] and inputs != e.inputs:
        problem(e.page, line_no, f"Entry '{e.name}': the input icons must be in the order {INPUT_ORDER_TEXT}, once each.")
    if len(fields) == 7:
        marks = plain(fields[6]).split()
        if any(m not in MARK_ORDER for m in marks):
            problem(e.page, line_no, f"Entry '{e.name}': the seventh field may hold only marks.")
        known = [m for m in marks if m in MARK_ORDER]
        if known != sorted(set(known), key=MARK_ORDER.index):
            problem(e.page, line_no, f"Entry '{e.name}': marks must be in the order \U0001f4f1 \U0001f520 \U0001f5a5\ufe0f \u2601\ufe0f \u26a0\ufe0f, once each.")
        e.marks = set(known)
    body = plain("\n".join(e.body))
    e.versions = {v for v in (CURRENT, OLDER) if v in body}
    e.platforms = []
    for n, line in enumerate(e.body, line_no + 1):
        m = LINK_LINE.match(line)
        if m:
            e.platforms.append(parse_link_signs(e, n, m.group(1)))
    if not e.platforms:
        problem(e.page, e.line_no, f"Entry '{e.name}' has no link list.")
    e.intel = any(INTEL_PLATFORM in p for p in e.platforms)
    for p in e.platforms:
        check_mac_names(e.page, e.line_no, f"Entry '{e.name}', link list", p)
    if DESKTOP in e.marks and e.kind != "web":
        problem(e.page, line_no, f"Entry '{e.name}': only a browser entry can be marked \U0001f5a5\ufe0f.")
    if CLOUD in e.marks and e.kind != "web":
        problem(e.page, line_no, f"Entry '{e.name}': only a browser entry can be marked \u2601\ufe0f.")
    if CLOUD in e.marks and WARNING in e.marks:
        problem(e.page, line_no, f"Entry '{e.name}': \u2601\ufe0f replaces \u26a0\ufe0f; an entry never has both.")
    if TOUCH in e.inputs and DESKTOP in e.marks:
        problem(e.page, line_no, f"Entry '{e.name}': an entry marked \U0001f5a5\ufe0f has no touch controls, so it cannot have {TOUCH}.")
    if TOUCH in e.inputs and KEYPAD in e.marks:
        problem(e.page, line_no, f"Entry '{e.name}': an entry marked {KEYPAD} is not a full mobile port, so it cannot have {TOUCH}.")
    primary = {i for p in e.platforms for pattern, icons in PRIMARY_INPUTS
               if pattern.search(p) for i in icons}
    for i in e.inputs:
        if i not in primary:
            problem(e.page, line_no, f"Entry '{e.name}': {show([i])} is not a primary input method of any platform "
                                     "in its link list.")
    if e.bolt and e.kind != "store":
        problem(e.page, line_no, f"Entry '{e.name}': only an Online Stores entry can start with \u26a1.")
    check_entry_body(e)


def check_entry_body(e):
    """Check the lead, the fact bullets, and the Get it line of an entry, and
    record the labels of its fact bullets."""
    first_no = e.first[0]
    who = f"Entry '{e.name}'"
    order_text = ", ".join(ENTRY_LABELS)
    started = False
    callout = False
    get_it = None
    early_links = []
    last = -1
    texts = {}
    for n, line in enumerate(e.body, first_no + 1):
        if not line.strip():
            continue
        label = LABEL_BULLET.match(line)
        if not started:
            started = True
            if line.startswith(("- ", ">", "|", "**")):
                problem(e.page, n, f"{who} has no lead: a paragraph of one or two sentences follows the first line.")
            else:
                size = len(visible(line))
                if size > LEAD_MAX:
                    problem(e.page, n, f"{who}: the lead has {size} visible characters; the limit is {LEAD_MAX}.")
                continue
        if line == GET_IT:
            if get_it is None:
                get_it = n
            else:
                problem(e.page, n, f"{who}: '{GET_IT}' stands only once, before the link list.")
        elif LINK_LINE.match(line):
            if get_it is None:
                early_links.append(n)
        elif get_it is not None:
            problem(e.page, n, f"{who}: only the link list follows '{GET_IT}'.")
        elif label:
            name, text = label.groups()
            if name not in ENTRY_LABELS:
                problem(e.page, n, f"{who}: '{name}' is not a label; the labels are {order_text}.")
                continue
            if name in texts:
                problem(e.page, n, f"{who}: the label '{name}' is used twice.")
            elif ENTRY_LABELS.index(name) < last:
                problem(e.page, n, f"{who}: the bullet '{name}' is out of order; the labels go in the order "
                                   f"{order_text}.")
            last = max(last, ENTRY_LABELS.index(name))
            texts.setdefault(name, text)
            e.labels.append(name)
            size = len(visible(text))
            if size > BULLET_MAX:
                problem(e.page, n, f"{who}: the bullet '{name}' has {size} visible characters; the limit is "
                                   f"{BULLET_MAX}.")
        elif line.startswith("- "):
            problem(e.page, n, f"{who}: a bullet is a fact bullet, '- **Label:** text', or a link line.")
        elif line.startswith(">"):
            callout = True
            if not line.startswith(WARNING_CALLOUT):
                problem(e.page, n, f"{who}: the only callout of an entry is '{WARNING_CALLOUT}'.")
        elif line.startswith("|"):
            problem(e.page, n, f"{who}: an entry holds no table.")
        else:
            problem(e.page, n, f"{who} has a second paragraph; every fact after the lead goes in a labeled bullet.")
    if get_it is None:
        problem(e.page, first_no, f"{who}: '{GET_IT}' must stand on its own line before the link list.")
    for n in early_links if get_it is not None else ():
        problem(e.page, n, f"{who}: a link line goes after '{GET_IT}'.")

    def need(name, why):
        if name not in texts:
            problem(e.page, first_no, f"{who}: {why} needs a '{name}' bullet.")

    need("Controls", "every entry")
    if e.kind == "web":
        if WARNING in e.marks or CLOUD in e.marks:
            need("Saves", "a browser entry marked \u26a0\ufe0f or \u2601\ufe0f")
    else:
        if WARNING in e.marks and not callout:
            need("Saves", "an entry marked \u26a0\ufe0f that has no warning callout")
        if "Offline play" in texts:
            problem(e.page, first_no, f"{who}: only a browser entry has an 'Offline play' bullet.")
    tile_set_link = f"|{pages['art'].link}#{TILE_SET_ANCHOR}]]"
    if ART_BORROWED in e.art[1:] and tile_set_link not in texts.get("Art icons", ""):
        problem(e.page, first_no, f"{who}: a later \u2696\ufe0f needs an 'Art icons' bullet that names the tile set "
                                  f"and links {tile_set_link[1:-2]}.")


def split_row(line):
    cells = [c.strip() for c in CELL_SPLIT.split(line.strip())]
    return cells[1:-1]


def check_runs_on_signs(line_no, name, runs_on, project):
    """Each signable platform in Runs On carries the best signing mark of the
    project's link lines for it, before every other mark."""
    for part in PLATFORM_SPLIT.split(plain(runs_on)):
        marks = sign_tokens(part)
        m = SIGNABLE_NAME.match(part)
        if not m:
            if marks:
                problem("hub", line_no, f"At a Glance row '{name}': '{part}' in Runs On is not a signable "
                                        "platform and gets no signing mark.")
            continue
        platform = m.group(1)
        best = min((s for p in project for s in [p.best_sign([platform])] if s),
                   key=SIGN_MARKS.index, default=None)
        rest = part[m.end():].split()
        if len(marks) != 1 or not rest or rest[0] != marks[0]:
            problem("hub", line_no, f"At a Glance row '{name}': '{m.group(0)}' in Runs On needs one signing "
                                    "mark, directly after the platform and before every other mark.")
        elif best is None:
            problem("hub", line_no, f"At a Glance row '{name}': no link line names {platform} with a signing mark.")
        elif marks[0] != best:
            problem("hub", line_no, f"At a Glance row '{name}': {platform} in Runs On is {marks[0]}, but the best "
                                    f"mark of the link lines for it is {best}.")


def check_table(rows, entries):
    """Check the At a Glance rows. Return (line number, name, anchor) of each, sorted
    by name across both tables, and the entries of each row's project, the one the
    row links to first."""
    table_statuses = dict(GLANCE_TABLES)
    covered = {}
    names = {}
    linked = []
    projects = []
    for line_no, line, table in rows:
        cells = split_row(line)
        if len(cells) != 10:
            problem("hub", line_no, "At a Glance row must have 10 cells.")
            continue
        first, game, get_it, status, since, audio, art, inputs, _price, runs_on = cells
        m = LINK.match(first)
        if not m:
            problem("hub", line_no, "At a Glance row must start with a link to an entry.")
            continue
        name, _page, anchor = m.groups()
        if table is None:
            headings = " or ".join(f"'### {t}'" for t, _ in GLANCE_TABLES)
            problem("hub", line_no, f"At a Glance row '{name}' must be under {headings}.")
        else:
            names.setdefault(table, []).append((line_no, name))
        e = entries.get(anchor)
        if e is None:
            problem("hub", line_no, f"At a Glance row '{name}' links to a missing entry #{anchor}.")
            continue
        linked.append((line_no, name, anchor))
        project = [e]
        web_link = re.search(rf"\[\[{WEB}\|[^\]|#]*#([^\]]+)\]\]", plain(get_it))
        if web_link:
            w = entries.get(web_link.group(1))
            if w is None or w.kind != "web":
                problem("hub", line_no, f"At a Glance row '{name}': \U0001f30d links to #{web_link.group(1)}, which is not a browser entry.")
            else:
                project.append(w)
        projects.append(project)
        for p in project:
            if p.anchor in covered:
                problem("hub", line_no, f"Entry '{p.name}' is in two At a Glance rows.")
            covered[p.anchor] = line_no
        rest = plain(first[m.end():])
        if (STAR in rest) != e.star:
            problem("hub", line_no, f"At a Glance row '{name}': \u2b50 does not match the entry.")
        if (BOLT in rest) != any(p.bolt for p in project):
            problem("hub", line_no, f"At a Glance row '{name}': \u26a1 does not match the entries.")
        kinds = {p.kind for p in project}
        g = plain(get_it)
        if (STORE in g) != ("store" in kinds):
            problem("hub", line_no, f"At a Glance row '{name}': \U0001f3ea does not match the entries.")
        if "install" in kinds and DOWNLOAD not in g:
            problem("hub", line_no, f"At a Glance row '{name}': an Install on Your Device entry needs \U0001f4be.")
        if (WEB in g) != ("web" in kinds):
            problem("hub", line_no, f"At a Glance row '{name}': \U0001f30d does not match the entries.")
        if WEB in g and e.kind != "web" and not web_link:
            problem("hub", line_no, f"At a Glance row '{name}': \U0001f30d must link to the browser entry.")
        if e.status and plain(status) != e.status:
            problem("hub", line_no, f"At a Glance row '{name}': the Status cell does not match the entry.")
        if table is not None and e.status and e.status not in table_statuses[table]:
            other = next(t for t, s in GLANCE_TABLES if e.status in s)
            problem("hub", line_no, f"At a Glance row '{name}' is {STATUS_NAMES[e.status].strip('*')}; "
                                    f"it belongs in the '{other}' table.")
        if e.since is not None and since != str(e.since):
            problem("hub", line_no, f"At a Glance row '{name}': the Since cell must be '{e.since}', the year of "
                                    "the entry, and nothing else.")
        for p in project[1:]:
            if None not in (p.since, e.since) and p.since != e.since:
                problem(p.page, p.first[0], f"Entry '{p.name}': its Since year differs from that of '{e.name}', the same project.")
        if (plain(audio) == MUSIC) != e.music:
            problem("hub", line_no, f"At a Glance row '{name}': the Audio cell does not match the entry.")
        if plain(art).split() != e.art:
            problem("hub", line_no, f"At a Glance row '{name}': the Art cell does not match the entry's art icons.")
        for p in project[1:]:
            if p.art != e.art:
                problem(p.page, p.first[0], f"Entry '{p.name}': its art icons differ from those of '{e.name}', the same project.")
        want = [i for i in INPUT_ORDER if any(i in p.inputs for p in project)] or [NO_INPUT]
        if plain(inputs).split() != want:
            problem("hub", line_no, f"At a Glance row '{name}': the Input cell must be '{show(want)}', the input "
                                    "icons of the project's entries.")
        if any(i in runs_on for i in INPUT_ORDER):
            problem("hub", line_no, f"At a Glance row '{name}': an input icon goes in the Input cell, never in Runs On.")
        versions = set().union(*(p.versions for p in project))
        gp = plain(game)
        parts = re.split(r", (?![^(]*\))", gp)
        if not GAME_FIRST.match(parts[0]) or not all(GAME_NEXT.match(p) for p in parts[1:]):
            problem("hub", line_no, f"At a Glance row '{name}': the Game cell '{game}' must be "
                    "'Vanilla' and its versions, 'Variant', or 'Variant (Name)'; after vanilla "
                    "versions, a variant is 'variant (Name)', or 'variants' for a server or client.")
        if re.search(rf"\b[Vv]ariant \({re.escape(name)}\)", gp):
            problem("hub", line_no, f"At a Glance row '{name}': a variant's own row says 'Variant' "
                    "without repeating its name.")
        for v in (CURRENT, OLDER):
            if (v in gp) != (v in versions):
                problem("hub", line_no, f"At a Glance row '{name}': {v} in the Game cell does not match the entries' descriptions.")
        marks = set().union(*(p.marks for p in project))
        cell_marks = {k for k in MARK_ORDER if k in plain(runs_on)}
        if cell_marks != marks:
            problem("hub", line_no, f"At a Glance row '{name}': the Runs On marks do not match the entries' marks.")
        if re.search(rf"({WARNING}|{CLOUD}) ({KEYPAD}|{DESKTOP})", plain(runs_on)):
            problem("hub", line_no, f"At a Glance row '{name}': in Runs On, \u2601\ufe0f and \u26a0\ufe0f come after \U0001f520 or \U0001f5a5\ufe0f.")
        if MAC in plain(runs_on) and not re.search(rf"macOS(?: [{''.join(SIGN_MARKS)}])? {MAC}", plain(runs_on)):
            problem("hub", line_no, f"At a Glance row '{name}': \U0001f4f1 goes only after 'macOS'.")
        check_runs_on_signs(line_no, name, runs_on, project)
        if SIGN_UNKNOWN in art:
            problem("hub", line_no, f"At a Glance row '{name}': {SIGN_UNKNOWN} is a signing mark; the Art cell "
                                    f"uses {ART_UNSTATED} for graphics of unstated origin.")
        if ART_UNSTATED in runs_on:
            problem("hub", line_no, f"At a Glance row '{name}': {ART_UNSTATED} is an art icon; the Runs On cell "
                                    f"uses {SIGN_UNKNOWN} for a signature that is not confirmed.")
        check_mac_names("hub", line_no, f"At a Glance row '{name}', Runs On", runs_on)
        if (INTEL_PLATFORM in runs_on) != any(p.intel for p in project):
            problem("hub", line_no, f"At a Glance row '{name}': '{INTEL_PLATFORM}' in Runs On does not match the entries' link lists.")
    for a, e in entries.items():
        if a not in covered:
            problem(e.page, e.line_no, f"Entry '{e.name}' has no At a Glance row.")
    for table, _statuses in GLANCE_TABLES:
        table_names = names.get(table, [])
        sorted_names = sorted(table_names, key=lambda x: x[1].lower())
        if table_names != sorted_names:
            problem("hub", table_names[0][0], f"The rows of the At a Glance table '{table}' are not in "
                    "alphabetical order: " + ", ".join(n for _, n in sorted_names))
    return sorted(linked, key=lambda x: x[1].lower()), projects


def check_art_table(art_rows, linked, entries):
    """Check the artwork table against the At a Glance rows."""
    if not art_rows:
        problem("art", 0, f"The {ART_TABLE} table was not found before the tile set heading.")
        return
    targets = []
    for row_no, line in art_rows:
        cells = split_row(line)
        if len(cells) != 5:
            problem("art", row_no, f"{ART_TABLE} row must have 5 cells.")
            continue
        first, art, _graphics, _made_by, notes = cells
        m = LINK.match(first)
        if not m:
            problem("art", row_no, f"{ART_TABLE} row must start with a link to an entry.")
            continue
        name, _page, anchor = m.groups()
        targets.append(anchor)
        e = entries.get(anchor)
        if e is None:
            continue
        icons = plain(art).split()
        if SIGN_UNKNOWN in icons:
            problem("art", row_no, f"{ART_TABLE} row '{name}': {SIGN_UNKNOWN} is a signing mark; the Art cell "
                                   f"uses {ART_UNSTATED} for graphics of unstated origin.")
        if icons != e.art:
            problem("art", row_no, f"{ART_TABLE} row '{name}': the Art cell does not match the entry's art icons.")
        if (len(icons) > 1 or any(i in ART_NEEDS_NOTE for i in icons)) and not notes:
            problem("art", row_no, f"{ART_TABLE} row '{name}': the Notes cell must say what each icon is for.")
    want = [a for _, _, a in linked]
    if targets != want:
        problem("art", art_rows[0][0], f"The {ART_TABLE} table must have one row per At a Glance row, in alphabetical "
                                "order and with the same links: " + ", ".join(n for _, n, _a in linked))


def check_tile_set_note(lines):
    """The tile set table is followed by a note callout before the next heading."""
    start = None
    for n, line in enumerate(lines):
        heading = re.match(r"^#{2,6} (.+)$", line)
        if heading and section_name(heading.group(1)) == TILE_SET_HEADING:
            start = n
            break
    if start is None:
        return
    table = False
    for line in lines[start + 1:]:
        if re.match(r"^#{2,6} ", line):
            break
        if line.startswith("|"):
            table = True
        elif table and line.startswith(NOTE_CALLOUT):
            return
    problem("art", start + 1, f"'{TILE_SET_HEADING}' needs its table, and a '{NOTE_CALLOUT}' line after it.")


def expected_icons(e, title):
    icons = []
    if e.star:
        icons.append(STAR)
    if e.bolt:
        icons.append(BOLT)
    if CURRENT_LIST.match(title):
        icons.append(CURRENT)
    elif title == OLDER_LIST:
        icons.append(OLDER)
    elif title != VARIANT_LIST:
        icons += [v for v in (CURRENT, OLDER) if v in e.versions]
    if e.kind == "web":
        icons.append(WEB)
        if DESKTOP in e.marks:
            icons.append(DESKTOP)
    if e.music:
        icons.append(MUSIC)
    if e.art[:1] == [ART_ORIGINAL]:
        icons.append(ART_ORIGINAL)
    sign = list_sign(e, title)
    if sign:
        icons.append(sign)
    if MAC in e.marks and title in MAC_LISTS:
        icons.append(MAC)
    if KEYPAD in e.marks and title in TOUCH_LISTS:
        icons.append(KEYPAD)
    if CLOUD in e.marks and title != OFFLINE_LIST:
        icons.append(CLOUD)
    if warned(e, title):
        icons.append(WARNING)
    return icons


def list_sign(e, title):
    """The signing mark an item shows: only in the device lists of signable
    platforms, the best mark of the entry's link lines for that list's platforms."""
    if title not in SIGN_LISTS:
        return None
    return e.best_sign(SIGN_LISTS[title])


def warned(e, title):
    """Offline, a server cannot keep the games, so a cloud mark counts as a warning."""
    return WARNING in e.marks or (CLOUD in e.marks and title == OFFLINE_LIST)


def order_key(e, name, title):
    status = 0 if e.star else STATUS_GROUP.get(e.status, 2)
    if warned(e, title):
        group = 5
    elif KEYPAD in e.marks and title in TOUCH_LISTS:
        group = 4
    elif MAC in e.marks and title in MAC_LISTS:
        group = 3
    else:
        group = 0
    if title not in SIGN_LISTS:
        return (group, status, name.lower())
    sign = list_sign(e, title)
    rank = SIGN_MARKS.index(sign) if sign else len(SIGN_MARKS)
    return (group, status, rank, name.lower())


def check_list(title, items, entries):
    seen = set()
    numbered = []
    for expected_no, (line_no, line) in enumerate(items, 1):
        m = ITEM.match(line)
        number, name, _page, anchor, tail = m.groups()
        if int(number) != expected_no:
            problem("pick", line_no, f"[{title}] item '{name}' is numbered {number}, expected {expected_no}.")
        if anchor in seen:
            problem("pick", line_no, f"[{title}] '{name}' is listed twice.")
        seen.add(anchor)
        e = entries.get(anchor)
        if e is None:
            problem("pick", line_no, f"[{title}] '{name}' links to a missing entry #{anchor}.")
            continue
        tail = tail.strip()
        note = None
        if tail.startswith("("):
            close = tail.find(")")
            note = tail[1:close]
            tail = tail[close + 1:].strip()
        separated = tail.startswith(ITEM_SEPARATOR)
        if separated:
            tail = tail[len(ITEM_SEPARATOR):].strip()
        tokens = tail.split()
        if tokens and not separated:
            problem("pick", line_no, f"[{title}] '{name}': ' {ITEM_SEPARATOR} ' must stand between the name, with its note, and the icons.")
        elif separated and not tokens:
            problem("pick", line_no, f"[{title}] '{name}' has no icons, so it ends without ' {ITEM_SEPARATOR} '.")
        elif not ITEM_TAIL.match(m.group(5)):
            problem("pick", line_no, f"[{title}] '{name}': write the item as 'N. [[Name|Page#anchor]] (note) {ITEM_SEPARATOR} icons', with single spaces.")
        for t in tokens:
            base = plain(t)
            if base not in ITEM_ICONS:
                problem("pick", line_no, f"[{title}] '{name}': unexpected text '{t}' after the link.")
            elif base in NEEDS_VS16 and t != base + VS16:
                problem("pick", line_no, f"[{title}] '{name}': {base} must be followed by U+FE0F.")
        actual = [plain(t) for t in tokens]
        expected = expected_icons(e, title)
        if actual != expected:
            problem("pick", line_no, f"[{title}] '{name}' ends with '{show(actual)}', expected '{show(expected)}'.")
        if title == OLDER_LIST and not note:
            problem("pick", line_no, f"[{title}] '{name}' needs the version in parentheses.")
        if title == MOBILE_WEB_LIST:
            tablets = any("tablets held sideways" in p for p in e.platforms)
            if tablets and note != TABLET_NOTE:
                problem("pick", line_no, f"[{title}] '{name}' needs the note ({TABLET_NOTE}).")
        intel = title in MAC_LISTS and e.intel
        if intel and note != INTEL_NOTE:
            problem("pick", line_no, f"[{title}] '{name}' needs the note ({INTEL_NOTE}).")
        if note == INTEL_NOTE and not intel:
            problem("pick", line_no, f"[{title}] '{name}': the note ({INTEL_NOTE}) goes only in the Mac list, on an entry whose links name '{INTEL_PLATFORM}'.")
        if title in DEVICE_LISTS and e.kind == "web":
            problem("pick", line_no, f"[{title}] '{name}' is a browser version; it belongs only in the web browser lists.")
        numbered.append((line_no, name, e))
    keys = [order_key(e, n, title) for _, n, e in numbered]
    if keys != sorted(keys):
        right = [n for _, n, _e in sorted(numbered, key=lambda x: order_key(x[2], x[1], title))]
        problem("pick", numbered[0][0] if numbered else 0, f"[{title}] is out of order; expected: " + ", ".join(right))
    return {e.anchor for _, _, e in numbered}


def check_offline(line_no, listed, clients, entries):
    want = {a for a, e in entries.items() if e.kind != "web"} - clients
    for a in sorted(want - listed):
        problem("pick", line_no, f"[{OFFLINE_LIST}] is missing '{entries[a].name}', an installable version that is not a public server client.")
    for a in sorted(listed & clients):
        problem("pick", line_no, f"[{OFFLINE_LIST}] lists '{entries[a].name}', which is in the public server list.")
    web = {a for a, e in entries.items() if e.kind == "web"}
    offline = {a for a in web if "Offline play" in entries[a].labels}
    for a in sorted(offline - listed):
        problem("pick", line_no, f"[{OFFLINE_LIST}] is missing '{entries[a].name}', a browser version whose entry has an 'Offline play' bullet.")
    for a in sorted((listed & web) - offline):
        problem("pick", line_no, f"[{OFFLINE_LIST}] lists '{entries[a].name}', a browser version whose entry has no 'Offline play' bullet.")


def check_original_art(line_no, listed, linked, entries):
    want = {a for _, _, a in linked if entries[a].art[:1] == [ART_ORIGINAL]}
    for a in sorted(want - listed):
        problem("pick", line_no, f"[{ORIGINAL_ART_LIST}] is missing '{entries[a].name}', whose first art icon is \U0001f3a8.")
    for a in sorted(listed - want):
        problem("pick", line_no, f"[{ORIGINAL_ART_LIST}] lists '{entries[a].name}'; it holds the entries that the "
                         "At a Glance rows link to and whose first art icon is \U0001f3a8.")


def input_list_entries(icon, projects):
    """The entry an input list links for each project with the icon: the installable
    entry when it has the icon, and otherwise the browser entry."""
    want = {}
    for project in projects:
        having = [p for p in project if icon in p.inputs]
        if having:
            best = min(having, key=lambda p: p.kind == "web")
            want[best.anchor] = best
    return want


def check_input_list(title, line_no, listed, projects):
    icon = INPUT_LISTS[title]
    want = input_list_entries(icon, projects)
    for a in sorted(want.keys() - listed):
        problem("pick", line_no, f"[{title}] is missing '{want[a].name}', whose Input field has {show([icon])}.")
    by_anchor = {p.anchor: project for project in projects for p in project}
    for a in sorted(listed - want.keys()):
        e = next((p for p in by_anchor.get(a, []) if p.anchor == a), None)
        if e is None:
            continue
        better = next((p.name for p in by_anchor[a] if p.anchor in want), None)
        if better:
            problem("pick", line_no, f"[{title}] lists '{e.name}'; for this project it links '{better}'.")
        else:
            problem("pick", line_no, f"[{title}] lists '{e.name}', whose Input field has no {show([icon])}.")


def check_membership(title, line_no, listed, entries):
    if title in DEVICE_LISTS:
        pattern = re.compile(DEVICE_LISTS[title])
        want = {a for a, e in entries.items()
                if e.kind != "web" and any(pattern.search(p) for p in e.platforms)}
    elif title == DESKTOP_WEB_LIST:
        want = {a for a, e in entries.items() if e.kind == "web"}
    elif title == MOBILE_WEB_LIST:
        want = {a for a, e in entries.items() if e.kind == "web"
                and any("mobile web browsers" in p or "tablets held sideways" in p for p in e.platforms)}
    else:
        return
    for a in sorted(want - listed):
        problem("pick", line_no, f"[{title}] is missing '{entries[a].name}', whose links name that platform.")
    for a in sorted(listed - want):
        problem("pick", line_no, f"[{title}] lists '{entries[a].name}', whose links do not name that platform.")


def check_section_order(page):
    """The second-level sections of the hub and of the pick page are fixed, in a fixed order."""
    want = list(SECTION_ORDER[page.key])
    found = [name for _, name in page.headings]
    if found == want:
        return
    line_no = next((n for (n, name), w in zip(page.headings, want) if name != w), 0)
    problem(page.key, line_no, "The '## ' sections of this page must be exactly these, in this order: "
            + ", ".join(want) + ".")


def check_index(heading_no, index, groups):
    """The index of the pick page links every list once, under its group, in page order.
    The index is (line number, group, list names) for each group heading, and the groups are
    (section, list names) for each section of the page that holds a list."""
    if not index:
        problem("pick", heading_no, f"'{PICK_INDEX}' was not found, or it has no '### ' heading that "
                                    "links a group.")
        return
    want_groups = [g for g, _ in groups]
    if [g for _, g, _ in index] != want_groups:
        problem("pick", heading_no, f"[{PICK_INDEX}] must have one heading for each group that holds lists, "
                                    "in this order: " + ", ".join(want_groups) + ".")
    page_lists = dict(groups)
    for line_no, group, names in index:
        if group in page_lists and names != page_lists[group]:
            problem("pick", line_no, f"[{PICK_INDEX}] '{group}' must link each of its lists once, in page "
                                     "order: " + ", ".join(page_lists[group]) + ".")


def read_index_group(line_no, title):
    """Check one group heading of the index, and return its group with an empty list of names."""
    m = INDEX_GROUP.match(title)
    if not m:
        problem("pick", line_no, f"[{PICK_INDEX}] a group heading is '### [[Group|#anchor]]'.")
        return line_no, title, []
    group, anchor = m.groups()
    # The index heading comes first on the page, so the group's own heading is the second one.
    if anchor != slug(group) + "-1":
        problem("pick", line_no, f"[{PICK_INDEX}] the link '{group}' must have the anchor #{slug(group)}-1.")
    return line_no, group, []


def read_index_bullet(line_no, line, index):
    """Check one bullet of the index, and add the list it links to the last group."""
    m = INDEX_BULLET.match(line)
    if not m:
        problem("pick", line_no, f"[{PICK_INDEX}] a bullet is '- [[List|#anchor]]'.")
        return
    name, anchor = m.groups()
    if anchor != slug(name):
        problem("pick", line_no, f"[{PICK_INDEX}] the link '{name}' must have the anchor #{slug(name)}.")
    if not index:
        problem("pick", line_no, f"[{PICK_INDEX}] '{name}' is not under a group heading.")
        return
    index[-1][2].append(name)


def start_list(lists, groups, line_no, title, section):
    """Record a list of the pick page, and its name under its second-level section."""
    lists.append((line_no, title, []))
    if not groups or groups[-1][0] != section:
        groups.append((section, []))
    groups[-1][1].append(title)


def read_page(root, page):
    """Read one page and check its encoding. Return False when the file is missing."""
    path = root / page.path
    if not path.is_file():
        problem(page.key, 0, "The page was not found.")
        return False
    raw = path.read_bytes()
    if raw.startswith(b"\xef\xbb\xbf"):
        problem(page.key, 1, "The file starts with a UTF-8 BOM.")
    if raw.count(b"\r\n") != raw.count(b"\n") or raw.count(b"\r") != raw.count(b"\n"):
        problem(page.key, 0, "The file mixes line endings; it must be CRLF only.")
    if not raw.endswith(b"\r\n"):
        problem(page.key, 0, "The file must end with CRLF.")
    text = raw.decode("utf-8").lstrip("\ufeff").replace("\r\n", "\n")
    for i, ch in enumerate(text):
        if ch in NEEDS_VS16 and text[i + 1:i + 2] != VS16:
            problem(page.key, text.count("\n", 0, i) + 1, f"{ch} must be followed by U+FE0F.")
    page.lines = text.split("\n")
    page.found = True
    first = page.lines[0]
    if page.h1 is None:
        if first.startswith("# "):
            problem(page.key, 1, "The hub takes its title from its file name and has no H1.")
    elif first != f"# {page.h1}":
        problem(page.key, 1, f"The first line must be '# {page.h1}'.")
    return True


def check_links(entries):
    """Check every link between the seven pages, and return the pages the hub links."""
    by_link = {p.link: p for p in pages.values()}
    hub_links = set()
    for page in pages.values():
        for n, line in enumerate(page.lines, 1):
            for m in WIKILINK.finditer(line):
                path, anchor = m.group(2), m.group(3)
                if not path:
                    target = page
                elif path in by_link:
                    target = by_link[path]
                    if target is page:
                        problem(page.key, n, f"Link to {path} names its own page; write [[...|#anchor]].")
                    elif page.key == "hub":
                        hub_links.add(target.key)
                else:
                    if path.lstrip("/").startswith(LIST_LINK_PREFIX):
                        problem(page.key, n, f"Link to {path} is not one of the seven pages' wikilink paths.")
                    continue
                if anchor is None or anchor in target.anchors:
                    continue
                e = entries.get(anchor)
                if e is not None and e.page != target.key:
                    problem(page.key, n, f"Link to #{anchor} points at {target.path}, but the entry '{e.name}' "
                                         f"is on {pages[e.page].path}.")
                else:
                    problem(page.key, n, f"Link to #{anchor} has no matching heading on {target.path}.")
    return hub_links


def main():
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parents[3]
    for order, (key, path, link, h1) in enumerate(PAGE_TABLE):
        pages[key] = Page(order, key, path, link, h1)

    entries = {}
    page_entries = {}
    rows = []
    glance_headings = []
    glance_headers = []
    art_rows = []
    lists = []
    list_groups = []
    index = []
    index_no = 0
    how_to_use_no = 0
    how_to_use_links = set()

    for page in pages.values():
        if not read_page(root, page):
            continue
        section = None
        glance_table = None
        entry = None
        list_title = None
        tile_sets = False
        for n, line in enumerate(page.lines, 1):
            heading = re.match(r"^(#{2,6}) (.+)$", line)
            if heading:
                level, title = len(heading.group(1)), heading.group(2).strip()
                name = section_name(title)
                page.add_anchor(slug(visible(title)))
                entry = None
                list_title = None
                if name in SECTION_PAGES:
                    page.sections.add(name)
                    if SECTION_PAGES[name] != page.key:
                        problem(page.key, n, f"The section '{name}' belongs on {pages[SECTION_PAGES[name]].path}.")
                if name == TILE_SET_HEADING:
                    tile_sets = True
                if level == 2:
                    section = name
                    page.headings.append((n, name))
                    if page.key == "pick" and name == PICK_INDEX:
                        index_no = n
                    if page.key == "hub" and name == HOW_TO_USE:
                        how_to_use_no = n
                if page.key == "pick" and level == 3 and section == PICK_INDEX:
                    index.append(read_index_group(n, title))
                elif page.key == "pick" and level == 3 and name not in PICK_NOT_LISTS:
                    list_title = name
                    start_list(lists, list_groups, n, list_title, section)
                glance_table = None
                if (page.key == "hub" and section == GLANCE_SECTION and level == 3
                        and name in dict(GLANCE_TABLES)):
                    glance_table = name
                    glance_headings.append((n, name))
                if page.key in ENTRY_PAGES and level != 2:
                    problem(page.key, n, f"'{title}' is a level {level} heading; every heading of an entry page "
                                         "is a '## ' heading.")
                if page.key in ENTRY_PAGES and name not in NOT_ENTRIES:
                    if name != title:
                        problem(page.key, n, f"Entry heading '{title}': an entry heading is the project's name, "
                                             "with no icon.")
                    entry = Entry(title, page.key, ENTRY_PAGES[page.key], n)
                    if entry.anchor in entries:
                        problem(page.key, n, f"Two entries have the anchor #{entry.anchor}.")
                    entries[entry.anchor] = entry
                    page_entries.setdefault(page.key, []).append(entry)
                continue
            if entry is not None:
                if entry.first is None:
                    if line.strip():
                        entry.first = (n, line)
                else:
                    entry.body.append(line)
            if page.key == "hub" and section == HOW_TO_USE:
                how_to_use_links.update(m.group(2) for m in WIKILINK.finditer(line))
            if page.key == "hub" and section == GLANCE_SECTION and line.startswith("|"):
                # A table row that stands directly above a delimiter row is a header row.
                if TABLE_DELIMITER.match(page.lines[n] if n < len(page.lines) else ""):
                    glance_headers.append(glance_table)
                    if line != GLANCE_HEADER:
                        problem(page.key, n, "The header row of an At a Glance table must be exactly: "
                                             + GLANCE_HEADER)
                elif line.startswith("| [["):
                    rows.append((n, line, glance_table))
            if page.key == "art" and not tile_sets and line.startswith("| [["):
                art_rows.append((n, line))
            if page.key == "pick":
                t = re.match(r"^\*\*(.+)\*\*$", line)
                if t:
                    # Read as the list it titles, so that its items are still checked.
                    problem(page.key, n, f"'{line}': A list title is a '### ' heading.")
                    list_title = t.group(1)
                    start_list(lists, list_groups, n, list_title, section)
                elif section == PICK_INDEX and line.startswith("- "):
                    read_index_bullet(n, line, index)
                elif ITEM.match(line):
                    if list_title is None:
                        problem(page.key, n, "List item outside a list.")
                    else:
                        lists[-1][2].append((n, line))
            elif ITEM.match(line):
                problem(page.key, n, f"A list item belongs on {pages['pick'].path}.")
            if VALIDITY.match(line):
                page.scan = line

    for name, key in SECTION_PAGES.items():
        if pages[key].found and name not in pages[key].sections:
            problem(key, 0, f"The section '{name}' was not found.")
    if pages["hub"].found:
        table_order = [t for t, _ in GLANCE_TABLES]
        found_tables = [t for _, t in glance_headings]
        for t in table_order:
            if t not in found_tables:
                problem("hub", 0, f"The At a Glance table '{t}' was not found.")
        if set(found_tables) == set(table_order) and found_tables != table_order:
            problem("hub", glance_headings[0][0], "The At a Glance table headings must appear once each, in "
                    "this order: " + ", then ".join(f"'### {t}'" for t in table_order) + ".")
        for line_no, t in glance_headings:
            if t not in glance_headers:
                problem("hub", line_no, f"The At a Glance table '{t}' has no header row.")
    for key in SECTION_ORDER:
        if pages[key].found:
            check_section_order(pages[key])
    if pages["hub"].found:
        for key in HOW_TO_USE_LINKS:
            if pages[key].link not in how_to_use_links:
                problem("hub", how_to_use_no, f"'{HOW_TO_USE}' must link {pages[key].link}.")
    if pages["pick"].found:
        check_index(index_no, index, list_groups)

    for e in entries.values():
        parse_entry(e)
    for key, es in page_entries.items():
        names = [e.name for e in es]
        if names != sorted(names, key=str.lower):
            problem(key, es[0].line_no, "The entries of this page are not in alphabetical order: "
                    + ", ".join(sorted(names, key=str.lower)))

    linked, projects = check_table(rows, entries)
    if pages["art"].found:
        check_art_table(art_rows, linked, entries)
        check_tile_set_note(pages["art"].lines)

    titles = {t for _, t, _ in lists}
    required = set(DEVICE_LISTS) | {DESKTOP_WEB_LIST, MOBILE_WEB_LIST, OLDER_LIST, VARIANT_LIST,
                                    PUBLIC_SERVER_LIST, OFFLINE_LIST, ORIGINAL_ART_LIST} | set(INPUT_LISTS)
    if pages["pick"].found:
        for t in sorted(required - titles):
            problem("pick", 0, f"List '{t}' was not found; update DEVICE_LISTS or the list names in this script.")
        if not any(CURRENT_LIST.match(t) for t in titles):
            problem("pick", 0, "The list for the current vanilla version was not found.")
    listed_by_title = {}
    for line_no, title, items in lists:
        if not items:
            problem("pick", line_no, f"[{title}] has no items.")
            continue
        listed = check_list(title, items, entries)
        listed_by_title[title] = (line_no, listed)
        check_membership(title, line_no, listed, entries)
        if title in INPUT_LISTS:
            check_input_list(title, line_no, listed, projects)
    if OFFLINE_LIST in listed_by_title:
        line_no, listed = listed_by_title[OFFLINE_LIST]
        clients = listed_by_title.get(PUBLIC_SERVER_LIST, (0, set()))[1]
        check_offline(line_no, listed, clients, entries)
    if ORIGINAL_ART_LIST in listed_by_title:
        line_no, listed = listed_by_title[ORIGINAL_ART_LIST]
        check_original_art(line_no, listed, linked, entries)

    hub_links = check_links(entries)
    if pages["hub"].found:
        for page in pages.values():
            if page.key != "hub" and page.key not in hub_links:
                problem("hub", 0, f"The hub must link {page.link} at least once.")

    found = [p for p in pages.values() if p.found]
    for page in found:
        if page.scan is None:
            problem(page.key, 0, "The '**Last web scan:** Month D, YYYY.' line is missing.")
    scans = {p.scan for p in found if p.scan is not None}
    if len(scans) > 1:
        for page in found:
            if page.scan is not None:
                problem(page.key, 0, f"The Last web scan dates of the pages differ; this one has '{page.scan}'.")

    for _order, line_no, path, message in sorted(problems):
        print(f"{path}:{line_no}: {message}")
    item_count = sum(len(i) for _, _, i in lists)
    print(f"Checked {len(found)} pages, {len(entries)} entries, {len(rows)} table rows, {len(lists)} lists, "
          f"{item_count} list items: {len(problems)} problems.")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
