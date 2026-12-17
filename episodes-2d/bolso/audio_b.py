"""trilha (musica2) + efeitos (som2 sem música) -> mix.wav"""
import som2, musica2, shutil
D = 79.74
SEGS = [(0, 7.51, 'hook'), (7.51, 23.14, 'ch1'), (23.14, 35.86, 'ch2'), (35.86, 47.5, 'ch3'), (47.5, 61.02, 'ch2'), (61.02, 72.25, 'ladder'), (72.25, 80, 'verdict')]
SIL = [(69.2, 69.7), (76.0, 76.4)]
EV = [(0.0, 'holo', 0.3), (0.3, 'zap', 0.3), (1.5, 'bounce', 0.3), (2.7, 'zap', 0.3), (3.6, 'whoosh', 0.3), (4.7, 'scan', -0.2),
      (7.51, 'seal', 0), (9.0, 'stamp', 0.3), (13.6, 'bounce', 0.3), (14.2, 'squeak', 0.3), (16.0, 'stamp', 0.3),
      (19.3, 'holo', -0.2), (19.65, 'zap', 0), (20.3, 'catch', 0.2), (21.0, 'shatter', 0.2), (21.1, 'fail', 0), (21.6, 'step', 0), (22.2, 'step', 0),
      (23.14, 'seal', 0), (25.0, 'avalanche', 0.3), (28.1, 'scan', 0.3), (30.2, 'shatter', 0.3), (30.4, 'squeak', 0.3), (32.0, 'avalanche', -0.2), (32.1, 'fail', -0.2),
      (35.86, 'seal', 0), (36.0, 'holo', 0.3), (38.4, 'whoosh', 0.3), (40.2, 'zap', 0.3), (40.6, 'zap', 0.3), (41.2, 'zap', 0.3), (40.3, 'cough', -0.3), (45.1, 'zap', -0.1), (46.4, 'laugh', 0.4),
      (47.5, 'seal', 0), (50.9, 'scan', 0.3), (52.3, 'whoosh', 0.3), (53.6, 'whoosh', 0.3), (57.8, 'holo', -0.2), (59.9, 'fail', -0.2),
      (61.02, 'seal', 0), (62.6, 'stamp', 0.3), (64.6, 'catch', 0.3), (66.2, 'catch', 0.3), (68.9, 'bounce', 0.3), (69.7, 'stamp', 0),
      (72.6, 'step', 0), (73.4, 'step', 0), (74.2, 'bounce', 0), (75.0, 'step', 0), (76.3, 'fail', 0), (77.4, 'zap', 0.3), (77.6, 'holo', 0.3), (78.3, 'laugh', 0.4)]
if __name__ == '__main__':
    som2.MUSIC = False
    som2.build(D, SEGS, SIL, EV, final_t=79.3); shutil.move('som2.wav', 'sfx.wav')
    musica2.build(D, SEGS, SIL, (68.0, 69.2), 79.3, 'musica.wav'); print('ok')
