"""Briefing Room (Dec 21): the room with its corners cleared by ChatGPT (art/brief/room_v8_empty.png) + the flag and the parachute
rack cut-outs (art/brief/flag_v3_cut.png, rack_cut.png) stood on the floor where the old flag and filing cabinet were, each with a
soft contact shadow. Nothing in the room is repainted. Out: art/brief/room_v8.png (+ the layers' boxes printed for the game)."""
import numpy as np, sys
from PIL import Image, ImageFilter
D = 'art/brief/'
room = Image.open(D + 'room_v8_empty.png').convert('RGBA'); W, H = room.size
def grade(im, sat, val):   # one even colour grade over the whole cut-out so it sits in the room's faded palette (no local repainting)
    a = np.asarray(im).astype(np.float32); rgb = a[..., :3]; g = rgb.mean(2, keepdims=True)
    rgb = (g + (rgb - g) * sat) * val; a[..., :3] = rgb.clip(0, 255); return Image.fromarray(a.astype(np.uint8))
def place(cut, height, cx, floor, shadow_w, sat=1., val=1.):
    im = grade(Image.open(D + cut), sat, val); bb = im.getbbox(); im = im.crop(bb)
    s = height / im.height; im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    x, y = round(cx - im.width / 2), round(floor - im.height)
    sh = Image.new('L', (W, H), 0); sw, shh = shadow_w, shadow_w * .16
    from PIL import ImageDraw
    ImageDraw.Draw(sh).ellipse((cx - sw / 2, floor - shh / 2, cx + sw / 2, floor + shh / 2), fill=120)
    sh = sh.filter(ImageFilter.GaussianBlur(6))
    dark = Image.new('RGBA', (W, H), (40, 24, 12, 255)); dark.putalpha(sh)
    room.alpha_composite(dark); room.alpha_composite(im, (x, y))
    print(cut, 'box', x, y, im.width, im.height)
place('flag_v3_cut.png', 440, 122, 878, 120, .84, .94)   # matched to the platform's wood: saturation .60, brightness .72
place('rack_cut.png', 330, 1137, 880, 175, .92, .98)
room.convert('RGB').save(D + 'room_v8.png')
