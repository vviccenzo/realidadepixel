import som2, musica2, shutil
D = 80.2
SEGS = [(0, 7.71, 'hook'), (7.71, 21.98, 'ch1'), (21.98, 35.0, 'ch2'), (35.0, 49.33, 'ch3'), (49.33, 61.82, 'ch2'), (61.82, 74.15, 'ladder'), (74.15, 90, 'verdict')]
SIL = [(28.95, 29.2), (71.4, 71.75)]
EV = [(0.02, 'stamp', 0.0), (2.4, 'whoosh', 0.2), (3.3, 'zap', 0.4), (3.35, 'bounce', 0.4), (4.8, 'step', -0.3),
      (7.71, 'seal', 0), (8.9, 'holo', 0.3), (14.6, 'scan', 0.3), (14.8, 'stamp', 0.0), (17.8, 'holo', 0.2),
      (22.0, 'whoosh', 0), (26.8, 'stamp', 0.3), (27.4, 'stamp', 0.4), (29.2, 'zap', 0.4), (31.0, 'whoosh', -0.2), (31.4, 'catch', 0.2), (32.2, 'bounce', 0.5), (33.1, 'fail', 0.3),
      (35.0, 'seal', 0), (36.6, 'whoosh', 0), (38.6, 'whoosh', 0), (40.2, 'scan', 0.3), (40.3, 'stamp', 0.3), (44.0, 'whoosh', 0), (46.7, 'avalanche', 0), (46.75, 'fail', 0),
      (49.4, 'squeak', -0.3), (52.5, 'fail', 0.2), (53.6, 'holo', 0.3), (55.0, 'scan', 0.3), (56.8, 'stamp', 0.3), (60.8, 'squeak', -0.3),
      (62.0, 'whoosh', 0), (64.9, 'stamp', 0.3), (67.8, 'stamp', 0.3), (71.0, 'fail', 0.4), (71.8, 'zap', 0), (71.85, 'avalanche', 0),
      (74.8, 'whoosh', 0), (75.8, 'whoosh', 0), (76.8, 'whoosh', 0), (77.6, 'squeak', 0), (79.4, 'zap', 0), (79.5, 'laugh', 0.5)]
if __name__ == '__main__':
    som2.MUSIC = False; som2.BUILD = (70.4, 71.4)
    som2.build(D, SEGS, SIL, EV, final_t=79.45)
    shutil.move('som2.wav', 'sfx.wav')
    musica2.build(D, SEGS, SIL, (70.4, 71.4), 79.45, 'musica.wav')
    print('ok')
