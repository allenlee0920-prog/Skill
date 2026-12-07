"""EP1 compound-interest (vertical 25 s) soundtrack: pop bed (120 bpm, C major, bar 0 = hero 13.7 s) + SFX locked to the cue sheet in index.html."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', 'lib', 'audio'))
import mgaudio as mg
from mgaudio import recipes, sfx, fm
os.makedirs(os.path.join(HERE, 'out'), exist_ok=True)
DUR = 25.0
WIPE1, RUN0, RUN1, HERO, WHY, MORE, END, LOOP = 2.2, 3.4, 13.4, 13.7, 15.6, 19.2, 22.8, 24.55
m = recipes.pop(duration=DUR, bpm=120, key='C', drop=HERO, build=RUN0, outro=END)
m.group('music').automate('gain', [(0, -3), (2.2, -3), (3.4, -1), (13.5, -1), (13.69, -8), (HERO, 1.5), (END, 0), (24.3, -1), (25, -6)])
def hop(t, g=-9): m.sfx(sfx.pop('mouth', pitch=1.0), at=t, gain=g)
# hook: coin lands every second (squash on the beat); frame 0 hits hard
m.sfx(sfx.boing(1.0), at=0.02, gain=-7); m.sfx(sfx.ui('confirm'), at=0.05, gain=-9)
for t in (1.0, 2.0): hop(t)
m.sfx(sfx.swish(0.3), at=0.2, gain=-14)
# wipes
for t in (WIPE1 + .15, RUN1 - .05, WHY - .15, MORE - .15, END - .15): m.sfx(sfx.whoosh(0.5, 'swoosh', direction=1), at=t, gain=-9)
# chart intro
for i, t in enumerate((2.75, 3.05, 3.3)): m.sfx(sfx.blip(note=['C6', 'E6', 'G6'][i]), at=t, gain=-10)
# year ticks (match index.html: yr = 30 * inOut(u), u = ramp(t, RUN0, RUN1))
def inv(y):
    x = y / 30
    u = math.sqrt(x / 2) if x <= .5 else 1 - math.sqrt((1 - x) / 2)
    return RUN0 + u * (RUN1 - RUN0)
notes = ['C5', 'D5', 'E5', 'G5', 'A5', 'C6', 'D6', 'E6', 'G6', 'A6']
for y in range(1, 31):
    t = inv(y)
    if y in (10, 20, 30): continue
    m.sfx(sfx.tick('hi'), at=t, gain=-17 + .15 * y)
    if y % 3 == 0: m.sfx(sfx.blip(note=notes[(y // 3) % 10], dur=.06), at=t, gain=-14)
for i, y in enumerate((10, 20, 30)): m.sfx(sfx.ui('confirm'), at=inv(y) + .02, gain=-8); m.sfx(sfx.pop('mouth', pitch=1.1 + .1 * i), at=inv(y) + .05, gain=-9)
m.sfx(sfx.riser(RUN1 - inv(20), 'hybrid'), at=RUN1, gain=-12)
# HERO: $761
m.sfx(sfx.impact('cinematic', size=1.0), at=HERO, gain=-3, verb=-12); m.sfx(sfx.boom(1.2, 46), at=HERO, gain=-6)
m.sfx(sfx.text_hit('slam'), at=HERO + .1, gain=-6); m.sfx(sfx.sparkle(1.2), at=HERO + .15, gain=-14)
m.sfx(sfx.chime(), at=HERO + .1, gain=-12); m.sfx(sfx.boing(1.2), at=HERO + .12, gain=-9)
m.sfx(sfx.pop('mouth', pitch=1.2), at=HERO + .8, gain=-9); m.sfx(sfx.ui('confirm'), at=HERO + 1.15, gain=-8); m.sfx(sfx.sticker_slap(), at=HERO + 1.1, gain=-12)
for t in (14.7, 15.7): hop(t, -11)
# why
m.sfx(sfx.pop('mouth', pitch=.9), at=WHY + .5 + .1, gain=-9); m.sfx(sfx.boing(1.1), at=WHY + .95 + .1, gain=-8)
m.sfx(sfx.sticker_slap(), at=WHY + 1.7 + .1, gain=-10); m.sfx(sfx.ui('confirm'), at=WHY + 1.8, gain=-9)
# more
m.sfx(sfx.pop('mouth', pitch=.9), at=MORE + .6, gain=-9); m.sfx(sfx.boing(1.1), at=MORE + 1.05, gain=-8)
m.sfx(sfx.sticker_slap(), at=MORE + 1.8, gain=-10); m.sfx(sfx.chime(), at=MORE + 1.85, gain=-12); m.sfx(sfx.sparkle(1.0), at=MORE + 1.9, gain=-15)
# end card
m.sfx(sfx.impact('soft', size=0.8), at=END + .2, gain=-7); m.sfx(sfx.pop('mouth', pitch=1.0), at=END + .25, gain=-8)
m.sfx(sfx.pop('mouth', pitch=1.2), at=END + .45, gain=-8); m.sfx(sfx.chime(), at=END + .5, gain=-12)
for t in (23.0, 24.0): hop(t, -11)
m.sfx(sfx.whoosh(0.5, 'swoosh', direction=1), at=LOOP + .15, gain=-12)
res = m.export(os.path.join(HERE, 'out/audio.wav'), lufs=-14, tp=-2.2, spectrogram=os.path.join(HERE, 'out/audio_spec.png'))
print({k: res[k] for k in ('duration', 'lufs', 'true_peak', 'stereo_corr', 'warnings') if k in res})
