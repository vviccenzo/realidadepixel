import som2, shutil, musica2
SIL = [(43.0, 43.35), (70.0, 70.4)]
spin = lambda a, b, d: [(round(a + i * d, 2), 'whoosh', (-0.4 if i % 2 else 0.4)) for i in range(int((b - a) / d))]
EV = ([(0.0, 'whoosh', 0.3)] + spin(0.4, 4.4, 0.5) + [(4.7, 'squeak', 0), (5.6, 'holo', -0.3),
      (7.4, 'seal', 0), (8.2, 'whoosh', 0.2)] + spin(8.6, 14.0, 0.25) + [(9.6, 'scan', 0.3), (14.2, 'squeak', -0.2)] + spin(14.9, 17.4, 0.4) +
      [(17.5, 'fail', -0.2), (19.9, 'bounce', -0.2), (20.0, 'cough', -0.3),
      (20.9, 'holo', 0.3), (21.2, 'scan', 0.3), (23.0, 'squeak', -0.3),
      (26.7, 'seal', 0), (27.2, 'avalanche', 0.3), (28.0, 'whoosh', 0.4), (29.5, 'whoosh', 0.4), (31.0, 'whoosh', 0.4),
      (33.0, 'step', 0), (33.4, 'zap', 0.3)] + spin(33.6, 37.0, 0.3) + [(37.1, 'avalanche', 0), (39.9, 'fail', 0), (40.9, 'bounce', 0.3), (41.6, 'stamp', 0.3),
      (43.3, 'seal', 0), (44.0, 'zap', -0.2)] + spin(44.0, 49.2, 0.35) + [(46.9, 'stamp', -0.3), (49.3, 'scan', 0.3), (51.5, 'fail', 0.3), (53.1, 'bounce', 0.3),
      (55.0, 'holo', 0), (56.8, 'stamp', -0.2), (58.6, 'fail', -0.2), (60.4, 'fail', -0.2), (61.7, 'stamp', 0),
      ] + spin(63.4, 65.8, 0.35) + [(66.0, 'squeak', 0), (67.5, 'laugh', 0.3), (70.6, 'whoosh', 0), (71.2, 'whoosh', 0)])
SEGS = [(0, 7.4, 'hook'), (7.4, 26.7, 'ch1'), (26.7, 43.3, 'ch2'), (43.3, 54.9, 'ch3'), (54.9, 63.4, 'verdict'), (63.4, 72, 'hook')]
som2.MUSIC = False
som2.build(71.6, SEGS, SIL, EV, final_t=71.3); shutil.move('som2.wav', 'sfx.wav')
musica2.build(71.6, SEGS, SIL, (55.0, 63.3), 71.0, 'musica.wav'); print('ok')
