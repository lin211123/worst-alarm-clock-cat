"""World's Worst Alarm Clock: Wake the Cat.

Draws one caption-free 1024x1024 PNG to /output/entry.png with the
Python standard library only. The visual joke is contrast: on the
left a little alarm clock is giving everything it has -- bells
ringing, megaphone out, sweat flying, a hammer, trumpet and bucket
already tried and dropped on the floor -- while on the right a huge
orange cat sleeps through all of it on a pillow, one ear barely
twitched. No text anywhere; the clock's exhaustion against the
cat's total indifference has to read instantly.
"""

import math
import os
import struct
import zlib

W = H = 1024
px = bytearray(W * H * 3)


def put(x, y, c):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        px[i:i + 3] = bytes(c)


def rect(x0, y0, x1, y1, c):
    for y in range(max(0, y0), min(H, y1)):
        for x in range(max(0, x0), min(W, x1)):
            put(x, y, c)


def ellipse(cx, cy, rx, ry, c):
    for y in range(cy - ry, cy + ry + 1):
        for x in range(cx - rx, cx + rx + 1):
            if ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2 <= 1:
                put(x, y, c)


def ring(cx, cy, r, thick, c, a0=0.0, a1=2 * math.pi):
    steps = max(60, int(r * 6))
    for i in range(steps + 1):
        a = a0 + (a1 - a0) * i / steps
        for t in range(-thick // 2, thick // 2 + 1):
            put(int(cx + (r + t) * math.cos(a)),
                int(cy + (r + t) * math.sin(a)), c)


def line(x0, y0, x1, y1, thick, c):
    n = max(abs(x1 - x0), abs(y1 - y0), 1) * 2
    for i in range(n + 1):
        x = x0 + (x1 - x0) * i / n
        y = y0 + (y1 - y0) * i / n
        ellipse(int(x), int(y), thick // 2, thick // 2, c)


def tri(x0, y0, x1, y1, x2, y2, c):
    minx, maxx = min(x0, x1, x2), max(x0, x1, x2)
    miny, maxy = min(y0, y1, y2), max(y0, y1, y2)
    d = (y1 - y2) * (x0 - x2) + (x2 - x1) * (y0 - y2)
    for y in range(miny, maxy + 1):
        for x in range(minx, maxx + 1):
            a = ((y1 - y2) * (x - x2) + (x2 - x1) * (y - y2)) / d
            b = ((y2 - y0) * (x - x2) + (x0 - x2) * (y - y2)) / d
            if a >= 0 and b >= 0 and a + b <= 1:
                put(x, y, c)


# --- room: dawn wall, floor, window with a rising sun ---
for y in range(H):
    t = y / H
    c = (int(250 - 60 * t), int(214 - 70 * t), int(170 - 40 * t))
    rect(0, y, W, y + 1, c)
rect(0, 800, W, H, (146, 102, 72))
for i in range(6):
    line(0, 830 + i * 34, W, 822 + i * 34, 4, (122, 84, 58))
rect(742, 70, 972, 330, (255, 244, 214))
rect(742, 70, 972, 330, (255, 244, 214))
ellipse(857, 262, 58, 58, (255, 183, 71))
rect(742, 285, 972, 330, (255, 214, 150))
for x0, y0, x1, y1 in [(742, 70, 972, 84), (742, 316, 972, 330),
                       (742, 70, 756, 330), (958, 70, 972, 330),
                       (850, 70, 864, 330), (742, 193, 972, 207)]:
    rect(x0, y0, x1, y1, (120, 84, 60))

# rug under the cat
ellipse(680, 850, 330, 92, (176, 84, 92))
ellipse(680, 850, 285, 74, (196, 104, 110))
ellipse(680, 850, 235, 56, (214, 128, 130))

# --- the cat: huge, orange, asleep on a pillow ---
ellipse(700, 790, 265, 78, (240, 236, 250))          # pillow
ellipse(700, 778, 250, 66, (252, 250, 255))
ORANGE = (244, 140, 52)
DARK = (205, 102, 34)
CREAM = (255, 224, 178)
ellipse(705, 665, 255, 150, ORANGE)                  # curled body
ellipse(705, 700, 190, 105, (250, 160, 78))
ellipse(520, 640, 118, 108, ORANGE)                  # head resting left
tri(438, 578, 462, 478, 512, 552, ORANGE)            # ears
tri(548, 548, 606, 468, 618, 566, ORANGE)
tri(456, 562, 470, 506, 498, 548, (255, 183, 165))
tri(566, 540, 598, 494, 602, 550, (255, 183, 165))
ellipse(520, 690, 72, 48, CREAM)                     # muzzle
ellipse(520, 662, 16, 11, (232, 110, 130))           # nose
ring(472, 628, 26, 7, (90, 52, 30), 0.15 * math.pi, 0.85 * math.pi)
ring(572, 628, 26, 7, (90, 52, 30), 0.15 * math.pi, 0.85 * math.pi)
ring(520, 688, 22, 6, (90, 52, 30), 0.1 * math.pi, 0.9 * math.pi)
for i, x in enumerate(range(610, 900, 58)):          # back stripes
    ring(x, 600 + (i % 2) * 26, 44, 13, DARK,
         1.15 * math.pi, 1.75 * math.pi)
for x in (478, 520, 562):                            # forehead stripes
    line(x, 548, x, 586, 9, DARK)
# tail wrapped around the front, tip flicking
ring(700, 690, 235, 44, ORANGE, 0.05 * math.pi, 0.95 * math.pi)
for a in (0.25, 0.45, 0.65, 0.82):
    x = int(700 + 235 * math.cos(a * math.pi))
    y = int(690 + 235 * math.sin(a * math.pi) * 0.62)
    line(x - 8, y - 20, x + 8, y + 20, 12, DARK)
ellipse(930, 760, 34, 26, ORANGE)
ellipse(455, 790, 62, 30, ORANGE)                    # front paw
for dx in (-28, 0, 28):
    line(455 + dx, 772, 455 + dx, 800, 6, DARK)
# sleep bubbles drifting up, bigger as they rise
for cx, cy, r in [(648, 428, 15), (706, 362, 23), (772, 284, 32)]:
    ring(cx, cy, r, 6, (255, 255, 255))

# --- the alarm clock: small, frantic, out of ideas ---
CX, CY, R = 238, 560, 138
# ringing motion arcs
for r in (185, 225, 265):
    ring(CX, CY - 40, r, 9, (214, 84, 70), -0.72 * math.pi, -0.28 * math.pi)
    ring(CX, CY - 40, r, 9, (214, 84, 70), -0.02 * math.pi, 0.38 * math.pi)
# legs and feet, mid-jump
line(CX - 70, CY + 118, CX - 118, CY + 196, 20, (70, 70, 84))
line(CX + 70, CY + 118, CX + 128, CY + 182, 20, (70, 70, 84))
ellipse(CX - 132, CY + 202, 40, 16, (52, 52, 66))
ellipse(CX + 142, CY + 188, 40, 16, (52, 52, 66))
# bells and hammer
line(CX - 88, CY - 104, CX - 150, CY - 168, 16, (70, 70, 84))
line(CX + 88, CY - 104, CX + 150, CY - 168, 16, (70, 70, 84))
ellipse(CX - 168, CY - 178, 62, 44, (245, 184, 64))
ellipse(CX + 168, CY - 178, 62, 44, (245, 184, 64))
ellipse(CX - 186, CY - 194, 24, 14, (255, 222, 130))
ellipse(CX + 150, CY - 194, 24, 14, (255, 222, 130))
line(CX, CY - 132, CX - 34, CY - 196, 14, (70, 70, 84))
ellipse(CX - 42, CY - 204, 22, 22, (214, 84, 70))
# body and face
ellipse(CX, CY, R + 14, R + 14, (214, 84, 70))
ellipse(CX, CY, R, R, (255, 250, 238))
for i in range(12):                                  # hour ticks
    a = i * math.pi / 6
    line(int(CX + 104 * math.cos(a)), int(CY + 104 * math.sin(a)),
         int(CX + 122 * math.cos(a)), int(CY + 122 * math.sin(a)),
         9, (70, 70, 84))
line(CX, CY, CX + 6, CY - 88, 13, (52, 52, 66))      # hands near seven
line(CX, CY, CX - 72, CY + 44, 13, (52, 52, 66))
ellipse(CX, CY, 14, 14, (214, 84, 70))
# exhausted squeezed-shut eyes and a shouting mouth
ring(CX - 52, CY - 48, 24, 8, (52, 52, 66), 1.1 * math.pi, 1.9 * math.pi)
ring(CX + 52, CY - 48, 24, 8, (52, 52, 66), 1.1 * math.pi, 1.9 * math.pi)
ellipse(CX, CY + 62, 30, 38, (120, 52, 48))
ellipse(CX, CY + 82, 20, 16, (232, 120, 120))
ellipse(CX - 88, CY + 28, 24, 14, (255, 178, 160))   # flushed cheeks
ellipse(CX + 88, CY + 28, 24, 14, (255, 178, 160))
# sweat drops flying off
for cx, cy in [(CX - 190, CY - 90), (CX - 216, CY - 20),
               (CX + 196, CY - 110), (CX + 222, CY - 34)]:
    tri(cx, cy - 26, cx - 13, cy + 12, cx + 13, cy + 12, (110, 190, 240))
    ellipse(cx, cy + 10, 13, 12, (110, 190, 240))
# arm with a megaphone aimed at the cat
line(CX + 128, CY + 30, CX + 196, CY - 6, 20, (70, 70, 84))
tri(CX + 196, CY - 34, CX + 196, CY + 22, CX + 292, CY + 58, (245, 184, 64))
tri(CX + 196, CY - 34, CX + 292, CY - 70, CX + 292, CY + 58, (245, 184, 64))
ellipse(CX + 292, CY - 6, 18, 64, (214, 84, 70))
for r in (46, 82, 118):                              # shout arcs
    ring(CX + 300, CY - 6, r, 8, (214, 84, 70),
         -0.32 * math.pi, 0.32 * math.pi)
# other arm waving a feather at the cat's nose
line(CX - 128, CY + 30, CX - 196, CY - 30, 20, (70, 70, 84))
line(CX - 196, CY - 30, CX - 214, CY - 128, 8, (120, 120, 140))
ellipse(CX - 218, CY - 156, 24, 48, (150, 210, 235))
line(CX - 218, CY - 198, CX - 214, CY - 114, 5, (90, 160, 200))

# --- already tried, dropped on the floor: trumpet, bucket, hammer ---
line(96, 918, 236, 918, 16, (245, 184, 64))
tri(236, 918, 300, 884, 300, 952, (245, 184, 64))
for x in (140, 176, 212):
    ellipse(x, 896, 13, 13, (214, 150, 40))
tri(356, 880, 452, 880, 436, 962, (110, 150, 190))
tri(356, 880, 372, 962, 436, 962, (110, 150, 190))
ellipse(404, 880, 48, 13, (150, 190, 225))
line(472, 982, 566, 934, 15, (150, 104, 64))
rect(554, 902, 626, 940, (96, 96, 112))


def write_png(path):
    raw = b"".join(b"\x00" + bytes(px[y * W * 3:(y + 1) * W * 3])
                   for y in range(H))

    def chunk(kind, data):
        c = struct.pack(">I", len(data)) + kind + data
        return c + struct.pack(">I", zlib.crc32(kind + data) & 0xFFFFFFFF)

    png = (b"\x89PNG\r\n\x1a\n"
           + chunk(b"IHDR", struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0))
           + chunk(b"IDAT", zlib.compress(raw, 9))
           + chunk(b"IEND", b""))
    with open(path, "wb") as f:
        f.write(png)


def main():
    os.makedirs("/output", exist_ok=True)
    write_png("/output/entry.png")


if __name__ == "__main__":
    main()
