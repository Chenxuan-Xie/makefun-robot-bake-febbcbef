"""A tiny flour-dusted robot proudly presents a hilariously lopsided loaf.
Drawn entirely with PIL primitives at 2x, downscaled to 1024x1024."""
import math, os, random
from PIL import Image, ImageDraw, ImageFilter

S = 2
W = 1024
img = Image.new("RGB", (W * S, W * S), (255, 236, 205))
d = ImageDraw.Draw(img, "RGBA")
random.seed(7)

def b(x, y, w, h): return [x*S, y*S, (x+w)*S, (y+h)*S]
def rr(x, y, w, h, r, **kw): d.rounded_rectangle(b(x, y, w, h), radius=r*S, **kw)
def el(x, y, w, h, **kw): d.ellipse(b(x, y, w, h), **kw)
def poly(pts, **kw): d.polygon([(x*S, y*S) for x, y in pts], **kw)
def line(pts, fill, w=6): d.line([(x*S, y*S) for x, y in pts], fill=fill, width=w*S, joint="curve")
def arc(x, y, w, h, a0, a1, fill, wdt=6): d.arc(b(x, y, w, h), a0, a1, fill=fill, width=wdt*S)

# --- warm kitchen wall gradient ---
for y in range(W):
    t = y / W
    c = (int(255-38*t), int(238-62*t), int(205-70*t))
    d.line([(0, y*S), (W*S, y*S)], fill=c, width=S)
# sun glow window left
rr(58, 70, 250, 300, 26, fill=(255, 250, 224), outline=(176, 112, 66), width=10*S)
line([(183, 74), (183, 366)], (176, 112, 66), 8); line([(62, 220), (304, 220)], (176, 112, 66), 8)
el(92, 104, 78, 78, fill=(255, 205, 92))
for cx, cy, s in [(215, 130, 1), (120, 285, .8), (245, 300, .7)]:
    el(cx-42*s, cy-18*s, 84*s, 36*s, fill=(255, 255, 255, 220))
    el(cx-20*s, cy-32*s, 52*s, 40*s, fill=(255, 255, 255, 220))
# bunting across top
cols = [(231, 111, 81), (42, 157, 143), (244, 190, 80), (233, 150, 160)]
for i in range(9):
    x = 330 + i*76; y = 58 + int(26*math.sin(i/8*math.pi))
    poly([(x, y), (x+58, y+6), (x+28, y+58)], fill=cols[i % 4])
line([(330+i*38, 54+int(30*math.sin(i/20*math.pi))) for i in range(21)], (150, 90, 55), 4)
# shelf right with jars
rr(742, 300, 238, 18, 8, fill=(150, 90, 55))
for x, c, h in [(762, (233, 150, 160), 78), (838, (120, 190, 170), 96), (914, (244, 190, 80), 66)]:
    rr(x, 300-h, 56, h, 12, fill=c, outline=(120, 70, 45), width=4*S)
    rr(x+6, 292-h, 44, 14, 6, fill=(120, 70, 45))
    el(x+16, 300-h+26, 24, 24, fill=(255, 255, 255, 160))
# hanging pan
line([(900, 90), (900, 150)], (120, 70, 45), 6)
el(848, 148, 104, 104, fill=(90, 100, 115), outline=(55, 62, 75), width=6*S)
el(872, 172, 56, 56, fill=(140, 152, 168))

# --- counter ---
poly([(0, 800), (1024, 800), (1024, 1024), (0, 1024)], fill=(196, 124, 74))
for i in range(6):
    line([(0, 838+i*34), (1024, 838+i*34)], (172, 102, 58), 3)
rr(-10, 782, 1044, 34, 14, fill=(222, 152, 92), outline=(150, 90, 55), width=4*S)
# flour spill on counter
for cx, cy, rx, ry in [(512, 808, 240, 20), (310, 820, 110, 14), (720, 818, 120, 15)]:
    el(cx-rx, cy-ry, rx*2, ry*2, fill=(255, 252, 244, 235))
# oven glow right behind
rr(788, 560, 196, 222, 22, fill=(105, 72, 58), outline=(70, 45, 38), width=6*S)
rr(812, 606, 148, 118, 16, fill=(255, 150, 60), outline=(70, 45, 38), width=5*S)
rr(812, 606, 148, 118, 16, fill=(255, 190, 90, 120))
for x in (838, 886, 934): el(x, 572, 22, 22, fill=(240, 220, 190), outline=(70, 45, 38), width=3*S)
# flour sack left
poly([(92, 800), (112, 640), (232, 640), (252, 800)], fill=(243, 226, 190), outline=(170, 130, 85), width=5*S)
rr(108, 622, 128, 34, 14, fill=(226, 200, 155), outline=(170, 130, 85), width=4*S)
el(140, 690, 64, 64, fill=(231, 111, 81))
# wheat sprig on sack
line([(172, 742), (172, 700)], (255, 240, 210), 5)
for dy in (0, 14, 28):
    line([(172, 738-dy), (156, 724-dy)], (255, 240, 210), 5)
    line([(172, 738-dy), (188, 724-dy)], (255, 240, 210), 5)
# eggs + bowl left-front
el(258, 742, 150, 62, fill=(42, 157, 143), outline=(28, 110, 100), width=5*S)
for x in (286, 330, 372):
    el(x, 706, 42, 54, fill=(255, 246, 226), outline=(205, 175, 140), width=3*S)
# rolling pin right-front
line([(712, 896), (918, 868)], (226, 178, 120), 36)
line([(684, 900), (716, 894)], (160, 100, 60), 17)
line([(912, 870), (944, 864)], (160, 100, 60), 17)

# ============ ROBOT ============
# soft shadow
el(352, 852, 330, 54, fill=(120, 70, 40, 90))
# legs / feet (tiny, on tiptoe with effort)
line([(470, 790), (452, 848)], (70, 110, 125), 30)
line([(560, 790), (586, 848)], (70, 110, 125), 30)
el(408, 840, 92, 34, fill=(231, 111, 81), outline=(170, 70, 50), width=4*S)
el(548, 840, 92, 34, fill=(231, 111, 81), outline=(170, 70, 50), width=4*S)
# body: round cream/teal, leaning back under the loaf's weight
rr(398, 560, 238, 252, 92, fill=(250, 243, 226), outline=(70, 110, 125), width=7*S)
rr(398, 688, 238, 124, 60, fill=(72, 178, 166))
rr(398, 688, 238, 30, 14, fill=(52, 150, 140))
# belly gauge + buttons
el(478, 724, 78, 78, fill=(255, 250, 235), outline=(70, 110, 125), width=5*S)
arc(490, 736, 54, 54, 180, 360, (231, 111, 81), 7)
line([(517, 763), (540, 744)], (60, 60, 70), 6)
el(508, 754, 18, 18, fill=(60, 60, 70))
for x, c in [(448, (244, 190, 80)), (568, (233, 150, 160))]:
    el(x, 740, 30, 30, fill=c, outline=(70, 110, 125), width=4*S)
# neck
rr(492, 528, 52, 44, 10, fill=(150, 175, 185), outline=(70, 110, 125), width=5*S)
# head: big rounded, tilted proudly (drawn straight, features convey tilt)
rr(372, 330, 292, 224, 96, fill=(250, 243, 226), outline=(70, 110, 125), width=8*S)
# ears / side dials
el(344, 414, 52, 76, fill=(244, 190, 80), outline=(70, 110, 125), width=6*S)
el(640, 414, 52, 76, fill=(244, 190, 80), outline=(70, 110, 125), width=6*S)
el(360, 438, 22, 30, fill=(231, 111, 81)); el(654, 438, 22, 30, fill=(231, 111, 81))
# face screen
rr(404, 362, 228, 158, 72, fill=(38, 52, 66))
# happy closed-arc eyes looking up at loaf + open smile
arc(436, 398, 62, 52, 200, 340, (140, 240, 220), 11)
arc(540, 398, 62, 52, 200, 340, (140, 240, 220), 11)
arc(478, 448, 82, 62, 15, 165, (255, 214, 120), 11)
el(430, 456, 34, 20, fill=(255, 150, 140, 200))
el(574, 456, 34, 20, fill=(255, 150, 140, 200))
# antenna with star

def star(cx, cy, r, fill):
    pts = []
    for i in range(10):
        ang = -math.pi/2 + i*math.pi/5; rad = r if i % 2 == 0 else r*0.45
        pts.append((cx+rad*math.cos(ang), cy+rad*math.sin(ang)))
    poly(pts, fill=fill)


# arms raised, straining to hold loaf overhead-front
line([(412, 620), (296, 516), (322, 404)], (70, 110, 125), 38)
line([(624, 620), (730, 536), (712, 428)], (70, 110, 125), 38)
# oven mitts
el(276, 356, 96, 96, fill=(231, 111, 81), outline=(170, 70, 50), width=6*S)
el(666, 380, 96, 96, fill=(231, 111, 81), outline=(170, 70, 50), width=6*S)
for cx, cy in [(324, 404), (714, 428)]:
    arc(cx-30, cy-34, 60, 60, 200, 340, (255, 220, 200), 6)

# ============ THE LOPSIDED LOAF (hero, tilted, one side ballooned) ============
loaf = Image.new("RGBA", (W*S, W*S), (0, 0, 0, 0))
ld = ImageDraw.Draw(loaf)
def lb(x, y, w, h): return [x*S, y*S, (x+w)*S, (y+h)*S]
# main mass: one smooth blob -- ballooned left dome, drooping flat right side
pts = []
for i in range(72):
    a = i / 72 * 2 * math.pi
    ca, sa = math.cos(a), math.sin(a)
    rx = 292 + 26 * max(0.0, -ca)          # wider on the left
    ry = 132 + 58 * max(0.0, -ca) * max(0.0, -sa)  # tall dome top-left
    x = 508 + rx * ca
    y = 242 + ry * sa + 64 * max(0.0, ca) ** 2 - 14 * max(0.0, ca) * max(0.0, -sa)      # right side sags down
    pts.append((x, y))
for _ in range(2):  # Chaikin smoothing
    pts = [p for pair in zip(pts, pts[1:] + pts[:1])
           for p in ((pair[0][0]*.75+pair[1][0]*.25, pair[0][1]*.75+pair[1][1]*.25),
                     (pair[0][0]*.25+pair[1][0]*.75, pair[0][1]*.25+pair[1][1]*.75))]
ld.polygon([(x*S, y*S) for x, y in pts], fill=(222, 150, 76), outline=(160, 95, 42), width=7*S)
# golden top highlight + crust shading
ld.ellipse(lb(292, 122, 290, 138), fill=(242, 186, 104, 150))
ld.ellipse(lb(548, 238, 196, 84), fill=(238, 176, 96, 130))
ld.arc(lb(252, 128, 380, 248), 25, 145, fill=(190, 118, 52), width=10*S)
# scoring slashes (floury white cuts) on the big dome
for x, y, ln in [(322, 196, 118), (414, 164, 128), (498, 190, 100)]:
    ld.line([(x*S, y*S), ((x+ln)*S, (y-38)*S)], fill=(255, 244, 214), width=17*S)
    ld.line([(x*S, y*S), ((x+ln)*S, (y-38)*S)], fill=(255, 252, 240), width=8*S)
# one sad slash on flat side + a drip of dough escaping
ld.line([(632*S, 300*S), (722*S, 278*S)], fill=(255, 244, 214), width=13*S)
ld.ellipse(lb(762, 322, 44, 74), fill=(240, 196, 128), outline=(160, 95, 42), width=5*S)
ld.ellipse(lb(774, 384, 22, 30), fill=(240, 196, 128), outline=(160, 95, 42), width=4*S)
# flour dusting on loaf
for _ in range(90):
    x = random.gauss(450, 150); y = random.gauss(215, 70); r = random.uniform(3, 11)
    ld.ellipse(lb(x-r, y-r*0.6, r*2, r*1.2), fill=(255, 252, 244, 170))
loaf = loaf.rotate(9, resample=Image.BICUBIC, center=(512*S, 250*S))
img.paste(loaf, (0, 0), loaf)
d = ImageDraw.Draw(img, "RGBA")
# chef hat squashed flat under the loaf's weight, puffs peeking out both sides
el(352, 316, 132, 74, fill=(255, 255, 252), outline=(190, 195, 205), width=5*S)
el(556, 322, 118, 66, fill=(255, 255, 252), outline=(190, 195, 205), width=5*S)
rr(402, 344, 232, 42, 20, fill=(255, 255, 252), outline=(190, 195, 205), width=5*S)
arc(386, 330, 56, 44, 190, 330, (215, 220, 230), 6)
arc(588, 334, 52, 40, 190, 330, (215, 220, 230), 6)
# antenna bent sideways by the loaf, star still shining
line([(648, 360), (748, 338)], (70, 110, 125), 9)
star(766, 332, 27, (244, 190, 80))

arc(168, 150, 90, 150, 110, 250, (190, 120, 70, 200), 7)
arc(196, 176, 70, 110, 110, 250, (190, 120, 70, 160), 6)
arc(792, 196, 80, 130, -70, 70, (190, 120, 70, 200), 7)
# steam curls + tiny hearts of pride
for cx, cy in [(350, 70), (560, 52), (740, 120)]:
    pts = [(cx+22*math.sin(t/22), cy+t) for t in range(0, 66, 6)]
    line(pts, (255, 255, 255, 215), 9)
def heart(cx, cy, s, fill):
    el(cx-s, cy-s*0.7, s, s, fill=fill); el(cx, cy-s*0.7, s, s, fill=fill)
    poly([(cx-s*0.92, cy), (cx+s*0.92, cy), (cx, cy+s*1.25)], fill=fill)
heart(180, 470, 26, (233, 110, 130, 235))
heart(862, 440, 20, (233, 110, 130, 220))
heart(816, 512, 14, (244, 150, 165, 220))

# flour dusted all over robot: splatters, handprint on cheek/body, footprints
for _ in range(130):
    x = random.gauss(518, 130); y = random.gauss(560, 190); r = random.uniform(2.5, 9)
    if 372 < x < 664 and 330 < y < 812:
        el(x-r, y-r*0.65, r*2, r*1.3, fill=(255, 255, 255, random.randint(110, 220)))
for cx, cy in [(452, 648), (596, 600)]:  # flour handprints on body
    el(cx-16, cy-14, 32, 36, fill=(255, 255, 255, 215))
    for dx in (-18, -6, 6, 18):
        el(cx+dx-5, cy-34, 10, 24, fill=(255, 255, 255, 215))
# flour puff clouds at feet
for cx, cy, s in [(420, 862, 1), (620, 866, .8), (300, 880, .6)]:
    for dx, dy, r in [(-38, 0, 26), (0, -14, 34), (38, 0, 26)]:
        el(cx+dx*s-r*s, cy+dy*s-r*s*0.7, r*2*s, r*1.4*s, fill=(255, 252, 244, 200))
# sparkles
for cx, cy, r in [(150, 560, 18), (884, 300, 16), (700, 150, 14), (250, 150, 13)]:
    poly([(cx, cy-r), (cx+r*0.28, cy-r*0.28), (cx+r, cy), (cx+r*0.28, cy+r*0.28),
          (cx, cy+r), (cx-r*0.28, cy+r*0.28), (cx-r, cy), (cx-r*0.28, cy-r*0.28)],
         fill=(255, 214, 110, 235))

out = img.resize((W, W), Image.LANCZOS)
os.makedirs("/output", exist_ok=True)
out.save("/output/entry.png", optimize=True)
print("wrote /output/entry.png", out.size)
