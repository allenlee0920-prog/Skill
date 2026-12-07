"""EP3 seasons (vertical 25 s) soundtrack: darksynth bed (120 bpm, D phrygian, bar 0 = LOCK 14.6 s) + HUD SFX on the cue sheet in index.html."""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', 'lib', 'audio'))
import mgaudio as mg
from mgaudio import recipes, sfx, fm, synth
os.makedirs(os.path.join(HERE, 'out'), exist_ok=True)
DUR = 25.0
GA, MOVE, REJ, GB, SIG, OS, ACQ, LOCK, PAY, DAY, SOUTH, END, LOOP = 2.2, 2.8, 5.5, 6.4, 6.9, 7.4, 12.6, 14.6, 15.6, 18.6, 20.4, 21.6, 24.55
m = recipes.darksynth(duration=DUR, bpm=120, key='D', drop=LOCK, build=SIG, outro=END)
m.group('music').automate('gain', [(0, -3), (GA, -3), (GA + .4, -2), (SIG, -1), (LOCK - .15, -1), (LOCK - .01, -9), (LOCK, 1.5), (END, 0), (24.4, -1), (25, -6)])
for nm in [n for n in m.tracks if 'bass' in n or 'sub' in n]:
    m.track(nm).automate('lpf', [(0, 20000), (LOCK - .4, 20000), (LOCK - .25, 180), (LOCK - .02, 180), (LOCK, 20000)])
def motif(t0, notes, gain, step=0.07, pan=0.0):
    for i, n in enumerate(notes):
        m.sfx(fm.bell(n, 0.9 if i == len(notes) - 1 else 0.35, 0.8, 'glock').loud(-18), at=t0 + i * step, gain=gain - (0 if i == len(notes) - 1 else 2), pan=pan)
# hook (frame 0 lands hard)
m.sfx(sfx.boom(0.9, 42), at=0.02, gain=-6); m.sfx(sfx.hud_open(), at=0.04, gain=-5); motif(0.1, [74, 77, 81], -8)
m.sfx(sfx.glitch(0.12, 'digital'), at=0.1, gain=-9)
m.sfx(sfx.typing(28, 30, 'soft'), at=0.2, gain=-12, pan=-0.4); m.sfx(sfx.hud_scan(1.2, 1), at=0.6, gain=-10)
m.sfx(sfx.data_chirp(6), at=1.4, gain=-13, pan=.5)
# → hypothesis A
m.sfx(sfx.glitch(0.16, 'digital'), at=GA, gain=-8); m.sfx(sfx.whoosh(0.5, 'sci', direction=1), at=GA + .1, gain=-10)
m.sfx(sfx.hud_ping(note=81), at=GA + .4, gain=-8); m.sfx(sfx.hud_scan(2.2, 1), at=MOVE, gain=-12)
m.sfx(sfx.hud_ping(note=79), at=MOVE, gain=-9, pan=.5); m.sfx(sfx.hud_ping(note=84), at=5.0, gain=-9, pan=-.5)
for t in (3.0, 3.6, 4.2, 4.8): m.sfx(sfx.data_chirp(5), at=t, gain=-14, pan=-0.4)
# reject
m.sfx(sfx.impact('glitch', size=0.7), at=REJ, gain=-5); m.sfx(sfx.hud_alert(), at=REJ, gain=-7); m.sfx(sfx.ui('error'), at=REJ + 0.1, gain=-9)
# → hypothesis B
m.sfx(sfx.glitch(0.16, 'digital'), at=GB, gain=-9); m.sfx(sfx.hud_alert(), at=SIG, gain=-8)
motif(SIG + 0.02, [62, 65, 69], -9, step=0.08); m.sfx(sfx.impact('glitch', size=0.45), at=SIG, gain=-9); m.sfx(sfx.hud_ping(note=90), at=SIG + .3, gain=-8)
# stations: Jun 21 / Sep 23 / Dec 22 / Mar 20 / Jun 21 over OS..14.4
for i, t in enumerate([7.4, 9.15, 10.9, 12.65, 14.4]):
    m.sfx(sfx.hud_beep(note=74 + [0, 3, 7, 10, 12][i]), at=t, gain=-8, pan=[-.6, 0, .6, 0, -.6][i]); m.sfx(sfx.tick('hi'), at=t + .05, gain=-12)
m.sfx(sfx.whoosh(6.0, 'sci', direction=1), at=10.9, gain=-18)
for t in (8.0, 9.6, 11.2): m.sfx(sfx.data_chirp(4), at=t, gain=-15, pan=.4)
# acquisition ratchet → lock
for k in range(1, 9):
    m.sfx(sfx.tick('hi'), at=ACQ + (LOCK - 0.2 - ACQ) * (k / 9) ** 0.55, gain=-19 + 0.8 * k, pan=0.25 * (-1) ** k)
m.sfx(sfx.hud_ping(note=90), at=ACQ, gain=-5); m.sfx(sfx.lock_on(LOCK - ACQ, note='D6'), at=LOCK, gain=-5); m.sfx(sfx.riser(LOCK - SIG, 'hybrid'), at=LOCK, gain=-9)
# HERO
m.sfx(sfx.swish(0.14), at=LOCK - 0.12, gain=-6); m.sfx(sfx.hud_beep(note=86), at=LOCK - 0.07, gain=-9)
m.sfx(sfx.impact('cinematic', size=1.1), at=LOCK - 0.02, gain=0, verb=-12); m.sfx(sfx.boom(1.4, 38), at=LOCK, gain=-5)
m.sfx(sfx.text_hit('slam'), at=LOCK + 0.05, gain=-8); m.sfx(sfx.glitch(0.12, 'crunch'), at=LOCK + 1 / 30, gain=-14)
m.sfx(fm.bell(86, 1.4, 0.8, 'tubular').loud(-18), at=LOCK, gain=-13)
for t in (LOCK, LOCK + 0.4): m.sfx(sfx.hud_alert(), at=t, gain=-5 if t == LOCK else -10)
# payoff
m.sfx(sfx.glitch(0.1, 'digital'), at=PAY - 0.45, gain=-10); m.sfx(sfx.hud_scan(1.0, -1), at=PAY - 0.4, gain=-11)
for t, n in [(PAY, 74), (PAY + .5, 77), (PAY + 1.4, 86)]: m.sfx(sfx.hud_ping(note=n), at=t, gain=-9)
m.sfx(sfx.hud_data(1.2), at=PAY + 0.3, gain=-13, pan=-.4); m.sfx(sfx.ui('confirm'), at=PAY + 2.0, gain=-8)
m.sfx(sfx.hud_scan(1.0, 1), at=DAY, gain=-11, pan=.5); m.sfx(sfx.hud_ping(note=81), at=DAY, gain=-9, pan=.5); m.sfx(sfx.hud_ping(note=84), at=DAY + .4, gain=-9, pan=.5)
m.sfx(sfx.data_chirp(6), at=DAY + .7, gain=-13, pan=.5)
m.sfx(sfx.hud_beep(note=79), at=SOUTH, gain=-8); m.sfx(sfx.swish(0.3), at=SOUTH - .05, gain=-12)
# end card + loop
m.sfx(sfx.glitch(0.1, 'digital'), at=END - 0.1, gain=-10); m.sfx(sfx.whoosh(0.7, 'sci', direction=-1), at=END, gain=-10)
m.sfx(sfx.impact('soft', size=0.8), at=END + 0.05, gain=-8); motif(END + 0.7, [81, 77, 74], -8, step=0.09)
m.sfx(sfx.whoosh(0.6, 'sci', direction=1), at=LOOP + .2, gain=-12)
res = m.export(os.path.join(HERE, 'out/audio.wav'), lufs=-14, tp=-1.5, spectrogram=os.path.join(HERE, 'out/audio_spec.png'))
print({k: res[k] for k in ('duration', 'lufs', 'true_peak', 'stereo_corr', 'warnings') if k in res})
