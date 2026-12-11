# Zenless Zone Zero UI sample (design only)

This is a look-and-feel sample the owner approved on 2026-12-11. It is not part of RoleForge and nothing loads it.
It is kept here, not in the add-on repositories. It is on its own branch and never on the `media-*` branches
that players load pictures from.

Open `index.html` in a browser from this folder. Everything it needs is in the folder.

## Screens
| Screen | What it shows |
|---|---|
| Agents | All 67 Agents in a grid you can filter by element. Opening one slides in the full-body art, shows a glitch effect on the name, and lists faction, element, specialty, the Agent's line and stats. On phones it opens as a full-screen sheet. |
| Hollow | The map is a wall of TVs. Screens not yet explored show static, and a screen flashes on when you step onto it. Tiles are fight, event, resonium or exit. Also shows the Ether exposure bar, the squad and a log. Move with the arrow keys, the pad, or by tapping a screen. |
| Signal Search | A featured banner, a 90-search guarantee counter, and recent results. A search plays static, then a beam in the rank's colour (S gold, A purple), then the result cards flip in. |

The Proxy / Agent switch at the top changes the role text.

The background moves throughout: halftone dots, a giant scrolling "NEW ERIDU", hazard tape and CRT scanlines.
Changing screens plays a slanted black-and-lime wipe.

**Combat was removed (owner's decision).** RoleForge play is TRPG-style, so an action-combat HUD does not fit.

## Pictures
All pictures come from the official site's own content API (zenless.hoyoverse.com, channel 287 for Agents and 286
for factions):
- `A/full/`: transparent full-body art, cropped to the figure.
- `A/por/`: face-to-shoulder portraits. The site has no large ones, so `tools/face.py` finds each face by matching
  the small official eye-crop against the large home art, and `tools/crop.py` crops from it. Four needed a manual
  fix: Alice, Astra Yao, Ellen and Pan Yinhu.
- `A/ic/`: element and specialty icons.
- `A/camp/`: faction badges.

## Unknown or made-up data
- Sunbringer's and Claret Flint's specialty has no English name on the site, so it shows "Specialty".
- Cunning Hares and Obol Squad have no badge on the site.
- Stats and the S/A ranks are placeholders.

## Fonts
Saira, Chakra Petch, JetBrains Mono and Anuphan, all under the OFL. The licence texts are in `F/`.

## Previews
`previews/` has the walkthrough videos (PC and phone) and the screenshots.
