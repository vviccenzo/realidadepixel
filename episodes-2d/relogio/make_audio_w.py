import som2, shutil, musica2
SIL = [(56.1, 56.48), (81.45, 81.8)]
EV = [(0.0, 'holo', 0.3), (0.4, 'scan', 0.3), (3.1, 'whoosh', 0),
      (7.4, 'seal', 0), (7.75, 'holo', -0.3), (8.05, 'zap', 0), (8.6, 'whoosh', 0), (10.1, 'fail', -0.3), (10.6, 'cough', -0.4),
      (11.3, 'zap', 0.5), (12.3, 'zap', 0.5), (13.3, 'zap', 0.5), (16.4, 'bounce', -0.4),
      (19.75, 'holo', -0.3), (19.95, 'zap', 0), (21.5, 'fail', -0.3), (22.2, 'whoosh', 0.6), (25.4, 'step', -0.3), (26.0, 'step', -0.1), (26.6, 'step', 0.1), (27.2, 'step', 0.2), (28.6, 'fail', 0),
      (33.0, 'holo', -0.3), (33.2, 'zap', 0), (34.7, 'fail', -0.3), (36.5, 'scan', 0), (41.1, 'step', 0.2), (44.7, 'catch', 0), (45.3, 'holo', 0),
      (46.8, 'seal', 0), (47.0, 'holo', 0), (47.25, 'zap', 0), (48.0, 'avalanche', 0), (50.0, 'step', 0), (53.6, 'stamp', 0.3), (55.5, 'stamp', 0.3), (56.6, 'avalanche', 0),
      (60.4, 'scan', 0.3), (64.8, 'catch', 0), (69.2, 'fail', -0.3), (71.4, 'fail', 0),
      (74.3, 'stamp', 0), (75.8, 'stamp', 0), (77.2, 'stamp', 0), (79.4, 'stamp', 0), (81.2, 'catch', 0.2), (81.85, 'stamp', 0),
      (83.2, 'holo', 0), (83.35, 'zap', 0), (86.6, 'laugh', 0.4), (89.9, 'whoosh', 0)]
SEGS = [(0, 7.4, 'hook'), (7.4, 46.8, 'ch1'), (46.8, 72.35, 'ch3'), (72.35, 83.0, 'verdict'), (83.0, 92, 'hook')]
som2.MUSIC = False
som2.build(90.8, SEGS, SIL, EV, final_t=90.3); shutil.move('som2.wav', 'sfx.wav')
musica2.build(90.8, SEGS, SIL, (79.6, 81.4), 90.0, 'musica.wav'); print('ok')
