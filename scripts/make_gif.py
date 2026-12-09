"""Genera una GIF dimostrativa di uno spinner in terminale con i verbi napoletani.

Uso: python3 -I make_gif.py <out.gif>
"""
import sys
from PIL import Image, ImageDraw, ImageFont

OUT = sys.argv[1]
W, H = 960, 300
BG = (24, 24, 27)
FG = (220, 220, 220)
DIM = (120, 120, 128)
ACCENT = (217, 119, 87)  # corallo
BORDER = (63, 63, 70)

font = ImageFont.truetype("/System/Library/Fonts/Menlo.ttc", 22, index=0)
small = ImageFont.truetype("/System/Library/Fonts/Menlo.ttc", 18, index=0)

GLYPHS = "·✢✳✶✻✽✻✶✳✢"
VERBS = [
    "Penzanno", "Arravuglianno", "Facenno 'o ccafè", "Scannaglianno",
    "'Nciucianno", "Contrapuntianno", "Fravecanno", "Jastemmanno",
    "San Gennaro, pensace tu", "Aspettanno 'o tiempo bbuono",
]
PROMPT = "> sistema 'o bug ca nun me fa durmì"
FRAME_MS = 110
FRAMES_PER_VERB = 14

def base(typed):
    im = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(im)
    # barra della finestra
    d.rounded_rectangle((0, 0, W - 1, H - 1), radius=12, outline=BORDER, width=2)
    for i, c in enumerate([(255, 95, 86), (255, 189, 46), (39, 201, 63)]):
        d.ellipse((20 + i * 24, 16, 34 + i * 24, 30), fill=c)
    d.text((W // 2, 23), "~/progetto — terminale", font=small, fill=DIM, anchor="mm")
    d.line((0, 46, W, 46), fill=BORDER, width=1)
    d.text((32, 78), PROMPT[:typed], font=font, fill=FG)
    return im, d

frames, durations = [], []

# 1) digitazione del prompt
for n in range(0, len(PROMPT) + 1, 2):
    im, d = base(n)
    d.text((32 + font.getlength(PROMPT[:n]), 78), "▌", font=font, fill=DIM)
    frames.append(im); durations.append(45)
frames[-1:] = [frames[-1]]; durations[-1] = 600

# 2) spinner che cicla i verbi
t = 0
for verb in VERBS:
    for k in range(FRAMES_PER_VERB):
        im, d = base(len(PROMPT))
        g = GLYPHS[t % len(GLYPHS)]
        y = 150
        d.text((32, y), g, font=font, fill=ACCENT)
        label = verb + "…"
        d.text((64, y), label, font=font, fill=ACCENT)
        secs = 1 + (t * FRAME_MS) // 1000
        d.text((64 + font.getlength(label) + 14, y + 3), f"({secs}s)", font=small, fill=DIM)
        d.text((32, H - 48), "spinnerVerbs · claude-verbs-napoletano", font=small, fill=DIM)
        frames.append(im); durations.append(FRAME_MS)
        t += 1

pal = [f.convert("P", palette=Image.ADAPTIVE, colors=32) for f in frames]
pal[0].save(OUT, save_all=True, append_images=pal[1:], duration=durations, loop=0, optimize=True, disposal=1)
print(OUT, len(frames), "frame")
