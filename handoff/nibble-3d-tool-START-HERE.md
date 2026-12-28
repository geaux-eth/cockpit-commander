# Nibble 3D tool: start here

Handoff from the Squad Leader chat, December 27, 2026. Everything a new chat needs to turn the 3D work into a tool on Nibble This's Tool Shelf. The code is finished enough to build on; the tool page itself is not built yet.

## The goal, in GEAUX's words
- Someone puts in their Nibble, or an item for the studio, and gets pictures **without using AI credits**.
- If it needs no credits, submit it to Nibble This as a tool.
- CD (who runs Nibble This) is interested in the same thing, so GEAUX needs to be able to explain how it works.

## Yes, we have what we need
Both parts are plain JavaScript with three.js (MIT license). No server, no AI and no credits while it runs. Same input, same picture, every time.

| Part | What it does | State |
|---|---|---|
| **Object builder** | Draws an object in 3D with Nibbles outlines and flat colours, from any angle, on a see-through background | Works and looks right. GEAUX: "Those 3D clips are awesome!!!" |
| **Turn tool, small turn** (v9) | Turns a real Nibble picture about -15 to 22 degrees, using his own art | Works. Every trait was looked at on a real Nibble (tools/turn_checklist.md) |
| **Turn tool, all the way round** (v10, v11) | Turns him a full circle, shaped from the official turnaround sheets | GEAUX: "that turnaround looks bad." Don't show it or build on it unless he brings it up |

See them running:
- Object builder: https://geaux-eth.github.io/cockpit-commander/model-shop/
- How it works, in plain words, with code notes for CD at the end: https://geaux-eth.github.io/cockpit-commander/how-it-works/
- Turn tool (this page runs v11, the full circle he didn't like): https://geaux-eth.github.io/cockpit-commander/turn-test/

## Suggested first version (Claude's suggestion, GEAUX hasn't decided)
**Start with objects, add the Nibble turn second.**
1. The member picks an object from a shelf.
2. Drags it to the angle they want, and changes its colours.
3. Presses Save. It lands in their **Forge** as a see-through picture they can put in a Nibble's hands in any scene.

Why first: the look is already approved, the Forge wants exactly this kind of picture, and it needs no Nibble drawn at all. The small Nibble turn can follow as a second tab.

What it can't do: invent a new object from a typed description. Each new object is a short list of instructions somebody (Claude) has to write. The way around it is to let members change what's there: colours, sizes, swapped parts, their Nibble's number on it.

## Questions for GEAUX
1. The tool's name. (No alliteration unless he asks. Give him options.)
2. Objects first, or Nibble turning first?
3. Which objects go on the shelf? Squad Leader's aircraft, power-ups and gear exist now. Should those stay special to his game?
4. Should CD get to use the code in Nibble This itself, or only the finished tool?

## Where the code is
Repo: `geaux-eth/cockpit-commander` (branch `main`). Commit `d18877e` is the copy from the day of this handoff, frozen: https://github.com/geaux-eth/cockpit-commander/tree/d18877ec9034e8c7bada5f25502fc1d8fcc0db9d Squad Leader keeps changing, so **copy the files into a new repo of the tool's own** and leave the game's alone.

**Object builder** (folder `tools/models3d/site/`)
- `kit.js`: the shapes (`loft`, `wing`, `cyl`, `ball`, `ring`, `tube`, `plate`, `decal`, `prop`, `wheel`...) and `Ink`, which draws the outlines.
- `models.js`: every object, in the list `MODELS`. `build(m, options)` makes one. The three squadron aircraft take upgrade levels, which shows how one object can have changeable parts.
- `model-shop/index.html`: a working page around them (drag to turn, a shelf of small pictures, a picture for browsers with no 3D).
- `tools/models3d/thumbs.py`, `look.py`: make the shelf pictures and test pictures.

**Turn tool, small turn (v9)**: commit `fd52575`, folder `turn-test/`
- `relief.js` finds the background and puffs up each shape closed in by a black outline.
- `heads.js` has the head and snout of each of the 8 kinds. `donors.js` and `cut/` hold the real art used for what a hat or bill was hiding.
- `demo.js` turns him and draws the new outline. "Save for a game" makes 12 angles on one see-through sheet.

**The outline trick, in short:** draw the object once into a hidden picture that stores each part's number, which way it faces and how far away it is. Then, for every dot, look at its neighbours. Where the part number changes, the surface bends sharply or something sits in front, draw black. Leave neighbouring stripes with the same id number and they stay paint, with no line between them.

## What Nibble This needs from a tool
Read the current guide first, with the connector's `tool_bridge` or at https://www.nibblethis.wtf/developers/tools.md. The main points on December 27:
- One https page that loads inside Nibble This in a frame. No sign-in, wallet, ads or trackers.
- **Under 1 MB before it can be used, and under 2 seconds on a phone.** Three.js alone is about 0.76 MB, so load the page first and the 3D after, behind a progress bar. Bundle and minify it (`tools/fly3d/build.sh` shows how).
- Use their look: `https://www.nibblethis.wtf/developers/kit.css`, `<body class="nt">`. No second header, no all caps, no drop shadows. This is **not** Squad Leader's paper look.
- Say `nibbles-plugin:ready` with `v: 2`. Ask for `collection` to get the member's Nibbles. Ask for `save` only when they first press Save.
- Get a Nibble's picture with `what: "nibble"` (it comes as data). A plain picture link would block saving.
- Put Save in their bar with `nibbles-plugin:actions`, with an icon.
- Save an object with `to: "forge", kind: "object"`: see-through PNG, cut close, 900 px or less. Save a finished picture with `to: "creations"`: 2048 px or less, under 4 MB.
- `what: "sheets"` gives Ford's official character sheets inside the tool. Never republish them on their own.
- PG-13, and **weapons are wooden toys** on Nibble This. Squad Leader's guns and bombs are drawn as real ones, so leave them off the shelf or make toy versions.
- Works at 360 px wide, buttons 44 px or bigger, Spanish when `theme.lang` is `"es"`.
- Sending it needs the Builder Pass and a linked Nibble. GEAUX has the pass.

## GEAUX's rules
- **Never send, edit or take anything live on Nibble This without his go-ahead.**
- Show him pictures and a link he can try on his phone. Never ask him to approve something he can't see.
- Never model or draw a Nibble from imagination. Use his real picture, and the official sheets for his build (`art/refs/turnarounds/`: Bear, Beaver, Cock, Gecko, Ghost, Gnome, Raccoon, Wolf, Franky, Chico, Pig).
- What a hat or a bubble hides must be real art from another Nibble, never a guessed patch.
- Bubbles are round balls in front of the face. Each kind's features stick out the way that kind's really do.
- Kinds are Bear, Beaver, Cock, Ghost, Gecko, Gnome, Raccoon and Wolf. Never "lizard" or "rooster". Never call them cartoon animals or cute.
- Test in Safari's engine as well as Chrome. Most people will be on an iPhone.

## First steps for the new chat
1. Read this, then the tool guide (`tool_bridge`).
2. Get GEAUX's answers to the four questions.
3. Make a new repo, copy in `kit.js`, `models.js` and the model shop page, and dress the page in Nibble This's kit.
4. Add colour changing, then Save to the Forge.
5. Test it on a phone outside Nibble This, then inside it. Send GEAUX the link. Send it to the Tool Shelf only when he says so.
