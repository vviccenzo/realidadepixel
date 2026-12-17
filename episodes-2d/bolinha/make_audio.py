import som2, shutil, musica2
D = 68.19
SIL = [(58.05, 58.45), (59.95, 60.35)]
EV = [(0.0, 'catch', 0.3), (0.05, 'holo', 0.3), (0.3, 'zap', 0.3), (3.4, 'whoosh', 0), (4.8, 'step', -0.3),
      (7.57, 'seal', 0), (11.0, 'scan', -0.2), (12.5, 'whoosh', -0.2), (14.0, 'whoosh', 0), (15.5, 'whoosh', 0.2), (17.0, 'catch', 0.4),
      (19.2, 'squeak', -0.3), (21.2, 'fail', -0.3), (22.0, 'bounce', -0.3),
      (24.45, 'whoosh', 0), (28.0, 'scan', 0.1), (30.2, 'catch', 0.1), (31.0, 'step', 0.2), (31.6, 'step', 0.3), (32.2, 'step', 0.4),
      (33.3, 'squeak', -0.3), (35.6, 'fail', -0.3),
      (38.19, 'seal', 0), (38.7, 'holo', -0.2), (38.8, 'zap', 0), (39.4, 'avalanche', 0), (41.0, 'shatter', 0), (41.8, 'fail', -0.2),
      (43.0, 'step', 0.2), (45.2, 'avalanche', 0.2), (48.0, 'toss', -0.3), (48.8, 'bounce', -0.3), (50.5, 'fail', -0.3),
      (51.76, 'whoosh', 0), (53.7, 'stamp', 0), (56.1, 'stamp', 0), (58.45, 'stamp', 0), (60.35, 'catch', 0),
      (61.45, 'toss', 0), (62.4, 'bounce', 0), (64.6, 'fail', 0), (66.1, 'laugh', 0.3), (67.9, 'whoosh', 0)]
SEGS = [(0, S1 := 7.57, 'hook'), (S1, 38.19, 'ch1'), (38.19, 51.76, 'ch3'), (51.76, 61.45, 'verdict'), (61.45, 70, 'hook')]
som2.MUSIC = False
som2.build(D, SEGS, SIL, EV, final_t=67.9); shutil.move('som2.wav', 'sfx.wav')
musica2.build(D, SEGS, SIL, (56.0, 58.0), 67.6, 'musica.wav'); print('ok')
