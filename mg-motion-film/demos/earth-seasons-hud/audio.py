"""Earth-seasons HUD soundtrack: darksynth bed (120 bpm, D phrygian, bar 0 = LOCK 19.0 s) + HUD SFX locked to the cue sheet in index.html."""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', 'lib', 'audio'))
import mgaudio as mg
from mgaudio import recipes, sfx, fm, synth
os.makedirs(os.path.join(HERE, 'out'), exist_ok=True)
LOCK, REJ, SIG, HYPA, HYPB, PAY, DAY, SOUTH, END = 19.0, 7.0, 8.8, 3.6, 8.6, 21.2, 23.6, 26.2, 27.4
m = recipes.darksynth(duration=30.0, bpm=120, key='D', drop=LOCK, build=SIG, outro=END)
f = m.form
m.group('music').automate('gain', [(0, -4), (3.2, -4), (3.6, -2), (8.0, -2), (8.8, -1), (18.5, -1), (18.85, -9), (18.99, -9), (19.0, 1.5), (26.5, 0), (29.2, -2), (30, -8)])
for nm in [n for n in m.tracks if 'bass' in n or 'sub' in n]:
    m.track(nm).automate('lpf', [(0, 20000), (18.6, 20000), (18.75, 180), (18.98, 180), (19.0, 20000)])
def motif(t0, notes, gain, step=0.07, pan=0.0):
    for i, n in enumerate(notes):
        m.sfx(fm.bell(n, 0.9 if i == len(notes) - 1 else 0.35, 0.8, 'glock').loud(-18), at=t0 + i * step, gain=gain - (0 if i == len(notes) - 1 else 2), pan=pan)
# hook / boot
m.sfx(sfx.crt_on(), at=0.0, gain=-1); m.sfx(sfx.boom(0.9, 42), at=0.02, gain=-7)
m.sfx(sfx.hud_open(), at=0.12, gain=-5); motif(0.14, [74, 77, 81], -8)
for i, (t, pan) in enumerate([(0.30, 0), (0.50, 0), (0.70, 0), (0.90, -.55), (1.10, .55)]):
    m.sfx(sfx.hud_beep(note=74 + [0, 3, 7, 10, 12][i]), at=t, gain=-8, pan=pan)
m.sfx(sfx.hud_scan(1.0, 1), at=0.9, gain=-9); m.sfx(sfx.hud_data(1.2), at=1.4, gain=-12)
m.sfx(sfx.typing(40, 26, 'soft'), at=0.55, gain=-12, pan=-0.5)
for i in range(6): m.sfx(sfx.tick('hi'), at=0.9 + i * 0.27, gain=-14, pan=-0.45)
m.sfx(sfx.data_chirp(6), at=2.2, gain=-13, pan=.5)
# transition to orbit
m.sfx(sfx.glitch(0.16, 'digital'), at=3.2, gain=-8); m.sfx(sfx.whoosh(0.5, 'sci', direction=1), at=3.4, gain=-10)
m.sfx(sfx.hud_ping(note=81), at=HYPA + 0.1, gain=-8)
m.sfx(sfx.typing(20, 28, 'soft'), at=HYPA + 0.3, gain=-13, pan=-0.4)
# hypothesis A: Earth sweeps Jan -> Jul, markers ping
m.sfx(sfx.hud_scan(2.3, 1), at=4.3 + 1.1, gain=-12)
m.sfx(sfx.hud_ping(note=79), at=4.3, gain=-9, pan=.5); m.sfx(sfx.hud_ping(note=84), at=6.3, gain=-9, pan=-.5)
for t in (4.5, 5.2, 5.9, 6.6): m.sfx(sfx.data_chirp(5), at=t, gain=-14, pan=-0.4)
m.sfx(sfx.hud_beep(note=86), at=6.6, gain=-9)
# reject
m.sfx(sfx.impact('glitch', size=0.7), at=REJ, gain=-5); m.sfx(sfx.hud_alert(), at=REJ, gain=-7); m.sfx(sfx.ui('error'), at=REJ + 0.1, gain=-9)
# hypothesis B: signal detected, axis pops
m.sfx(sfx.glitch(0.16, 'digital'), at=HYPB, gain=-9); m.sfx(sfx.hud_alert(), at=SIG, gain=-8)
motif(SIG + 0.02, [62, 65, 69], -9, step=0.08); m.sfx(sfx.impact('glitch', size=0.45), at=SIG, gain=-9)
m.sfx(sfx.hud_ping(note=90), at=SIG + 0.3, gain=-8)
# station passes (Jun 21 / Sep 23 / Dec 22 / Mar 20 / Jun 21)
for i, t in enumerate([9.5, 11.75, 14.0, 16.25, 18.5]):
    m.sfx(sfx.hud_beep(note=74 + [0, 3, 7, 10, 12][i]), at=t, gain=-8, pan=[-.6, 0, .6, 0, -.6][i])
    m.sfx(sfx.tick('hi'), at=t + .05, gain=-12)
m.sfx(sfx.whoosh(8.5, 'sci', direction=1), at=14.0, gain=-18)
for t in range(10, 18, 2): m.sfx(sfx.data_chirp(4), at=t + 0.3, gain=-15, pan=.4)
# acquisition: ratchet toward lock
for k in range(1, 12):
    m.sfx(sfx.tick('hi'), at=15.2 + (LOCK - 0.25 - 15.2) * (k / 12) ** 0.55, gain=-19 + 0.6 * k, pan=0.25 * (-1) ** k)
m.sfx(sfx.hud_ping(note=90), at=15.2, gain=-5)
m.sfx(sfx.lock_on(LOCK - 15.2, note='D6'), at=LOCK, gain=-5)
m.sfx(sfx.riser(LOCK - SIG, 'hybrid'), at=LOCK, gain=-9)
# HERO
m.sfx(sfx.swish(0.14), at=LOCK - 0.12, gain=-6); m.sfx(sfx.hud_beep(note=86), at=LOCK - 0.07, gain=-9)
m.sfx(sfx.impact('cinematic', size=1.1), at=LOCK - 0.02, gain=0, verb=-12); m.sfx(sfx.boom(1.4, 38), at=LOCK, gain=-5)
m.sfx(sfx.text_hit('slam'), at=LOCK + 0.05, gain=-8); m.sfx(sfx.glitch(0.12, 'crunch'), at=LOCK + 1 / 30, gain=-14)
m.sfx(fm.bell(86, 1.4, 0.8, 'tubular').loud(-18), at=LOCK, gain=-13)
for t in (LOCK, LOCK + 0.5, LOCK + 1.0): m.sfx(sfx.hud_alert(), at=t, gain=-5 if t == LOCK else -10)
m.sfx(sfx.typing(22, 34, 'soft'), at=19.15, gain=-12)
# payoff
m.sfx(sfx.glitch(0.1, 'digital'), at=PAY - 0.6, gain=-10); m.sfx(sfx.hud_scan(1.0, -1), at=PAY - 0.5, gain=-11)
for t, n in [(PAY, 74), (PAY + .5, 77), (PAY + 1.4, 86)]: m.sfx(sfx.hud_ping(note=n), at=t, gain=-9)
m.sfx(sfx.hud_data(1.2), at=PAY + 0.3, gain=-13, pan=-.4)
m.sfx(sfx.ui('confirm'), at=PAY + 1.6, gain=-8)
m.sfx(sfx.hud_scan(1.0, 1), at=DAY, gain=-11, pan=.5); m.sfx(sfx.hud_ping(note=81), at=DAY, gain=-9, pan=.5); m.sfx(sfx.hud_ping(note=84), at=DAY + .4, gain=-9, pan=.5)
m.sfx(sfx.data_chirp(6), at=DAY + .7, gain=-13, pan=.5)
m.sfx(sfx.hud_beep(note=79), at=SOUTH, gain=-8); m.sfx(sfx.swish(0.3), at=SOUTH - .05, gain=-12)
# end
m.sfx(sfx.glitch(0.1, 'digital'), at=END - 0.1, gain=-10); m.sfx(sfx.whoosh(0.7, 'sci', direction=-1), at=END, gain=-10)
m.sfx(sfx.impact('soft', size=0.8), at=END + 0.05, gain=-8)
m.sfx(sfx.typing(18, 24, 'soft'), at=END + 0.4, gain=-13)
motif(END + 0.8, [81, 77, 74], -8, step=0.09)
m.sfx(sfx.crt_off(), at=29.62, gain=-6); m.tape_stop(29.4, 0.5)
res = m.export(os.path.join(HERE, 'out/audio.wav'), lufs=-14, tp=-1.5, spectrogram=os.path.join(HERE, 'out/audio_spec.png'))
print({k: res[k] for k in ('duration', 'lufs', 'true_peak', 'stereo_corr', 'warnings') if k in res})
