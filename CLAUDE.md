# COCKPIT COMMANDER — standing rules

Design doc: Nibble Games project, `claude/nibbles-flyer-design.md` (the source of truth for story, rules and decisions).
Live: https://geaux-eth.github.io/cockpit-commander/ (GitHub Pages from `main`, root).

- Never send, edit or take anything live on Nibble This without GEAUX's go-ahead.
- Send a preview screenshot with every visual change.
- Never draw a Nibble from imagination. Real Nibble pictures come from the collection's image server. New Nibble art may be made in ChatGPT with the Nibble's real picture attached as the reference (GEAUX's call, Dec 18), or through Nibble This when it can do the job.
- Game UI art (buttons, panels) must be Fordenad-style art made from a prompt, never code-drawn or emoji. Code-drawn pieces in this build are placeholders.
- Character names: Bear, Beaver, Cock, Ghost, Gnome, Gecko, Raccoon, Wolf. Never "lizard" or "rooster". Never use the word "pond".
- Commander Buff Orpington = Cock #1358. Squad = the pilot-helmet Nibbles a player holds (Cock, Bear or Raccoon Pilot Hat).
- Keep everything PG-13; weapons read as wooden toys; downed Gnomes bail out by parachute.
- Check the JS parses and run a bot playthrough before pushing.
- Before writing any art prompt, open the actual reference images and describe colours, markings and details from them, never from memory.
- Squadron aircraft (from the reference sheets): Fighter = olive green, tan worn patches, yellow nose cowling. Bomber = navy blue, light-grey underside, red tail-fin stripes, yellow engine cowlings. Helicopter = grey with a lattice tail boom, cream canopy frame, dark blades with yellow tips. All three carry a yellow "N" on a black circle.
- The look is VINTAGE NIBBLES: the Porco Rosso influence is what makes it vintage. Every piece (world, UI, menus, Hangar, posters) should read as Porco Rosso meets Nibbles.
- Art direction (GEAUX, Dec 18): Nibbles things (planes, weapons, Gnomes, characters, logo) keep the Nibbles look exactly. The world (sky, sea, land, clouds) is painted Porco Rosso style, soft, no outlines. In-between things (UI, Hangar, photos, Wall of Fame) blend the two: Nibbles bold outlines and chunky shapes, coloured from the painted world (cream paper, sky blue, sea teal, sunset peach, logo gold and red; olive only as an accent). Rooms (Hangar etc., GEAUX Dec 19): drawn in the official Franky-world cartoon background style (bold even outlines, flat colours with one soft shade, chunky shapes, like the room behind Franky in franky_holiday_outfit.jpg), with a faded 1940s palette and light paper grain; a soft painted room read as generic AI art and was rejected. Hangars must read as hangars (steel, concrete, bay markings), not tropical.
- UI kit v2 (art/uikit2) is the current UI art; v1 (dark olive and brass) is retired.
- The mechanic's office (GEAUX, Dec 19), at the hangar's left end; keep its room view. What is what, never mix them:
  - Peg rail = the TROPHIES: things knocked off the Gnomes in battle, hung on the pegs. Mostly hats, but clothing too (GEAUX, Dec 19): the Viking Gnomes' trophy is their Viking cloak (fur collar, gold medallion). What goes on which peg waits until the levels are designed.
  - Cork board = MISSION CONTROL: where missions come in, plus repair/fix-it jobs. Not the Wall of Fame.
  - Wall map = future travel: going to other places, other modes.
  - WALL OF FAME = a separate wall in the office, only retired pilots: antique black-and-white photos of each pilot next to his aircraft, in cheap wooden frames like the cork board's.
- Close-ups must keep the exact proportions of the thing in the room view; no invented posts, boards or signs.
- Hats on the rack hang the way they sit on a head: the peg goes inside the headband, the brim rests on the peg, the body of the hat rises above it (gnome tips droop over). Never hung by the tip. Hat art must be well-drawn Gnome hats (from the real Gnome traits) drawn as hanging on a peg like that. Peg rows are spaced so hats on one row don't cover the other.
- Office walls (GEAUX, Dec 19): swipe to turn between 3 walls. Wall 1 (default, the current room view): cork board (mission control) + hat rack (trophies). Swipe right: Wall 2, the MAP = the campaign map of the levels being progressed through: where you start, where to go, places to defend, Franky's house on it, an imagined world map of the Nibbles' land (never call it "the pond"), with subtle nods to other GEAUX games (e.g. Bonkd's Maple Meadow, Todd's home: round lobed trees, never maple trees). Swipe right again: Wall 3, the WALL OF FAME (retired pilots' black-and-white photos next to their aircraft, cheap wooden frames).
- Palette (GEAUX, Dec 19): World War II era Nibbles, not current Nibbles. Fordenad's current bright style is too bright on its own; everything in the office/hangar/map family uses the office's muted, faded, warm palette (umber, dusty khaki, aged cream, faded grey-teal, muted brick red, olive), with Nibbles outlines and shapes. Bright saturated colour = wrong.
- Close-ups take the SHAPE of the thing they show: the cork board, hat rack and map are wider than tall, so their close-ups are landscape and fill the screen's width (the office screen's picture area is the top of the phone screen). Never default to portrait because the phone is portrait.
- Idea (GEAUX, Dec 19, not decided): the Viking mission could be two stages: blue Vikings defending at sea, then green Vikings over land.
- Hangar aircraft (GEAUX, Dec 19): parked planes are new big drawings with the hangar's level of detail (seams, rivets, chipped paint), three-quarter front, nose lower-left, slightly from above; the flying sprites are never reused in the hangar.
- Hangar pilots (GEAUX, Dec 19): every pilot is custom, drawn whole from his real character (Nibble This character sheets), never cropped or pasted heads, never a generic stand-in. Each pilot has two animations: a waiting loop (Bear naps in a chair, Cock leans cool, Raccoon waves to get picked) and a selected one (springs into ready-for-action). 129 pilot-helmet Nibbles exist (66 Cock, 34 Bear, 29 Raccoon).
