import som2, shutil, musica2, json
import epT as T_
W = T_.W; S = T_.T; D = T_.DURATION
EV = [(0.0, 'whoosh', 0.4), (1.35, 'catch', 0.3), (W('Remo') - 0.6, 'step', -0.4), (W('Remo'), 'step', -0.3), (W('Remo') + 0.5, 'step', -0.2),
      (S['sewer'], 'seal', 0), (S['sewer'] + 1.2, 'squeak', -0.2), (S['sewer'] + 1.6, 'zap', 0), (S['sewer'] + 2.3, 'holo', 0), (S['sewer'] + 3.7, 'fail', -0.2),
      (W('Você', 0, S['sewer']), 'scan', 0.3), (W('Nenhuma'), 'fail', 0), (W('Mutação'), 'bounce', 0.4),
      (S['bones'], 'seal', 0), (S['bones'] + 1.3, 'scan', 0.3), (W('E', 0, S['bones']), 'holo', 0.3), (W('Grudadas'), 'stamp', 0.3), (W('Grudadas') + 0.6, 'cough', -0.3),
      (S['sea'], 'seal', 0), (W('A', 0, S['sea'] + 1.0), 'whoosh', 0.2), (W('mergulhou'), 'scan', 0.4), (W('E', 0, S['sea'] + 3), 'whoosh', -0.2), (W('trezentos'), 'fail', -0.2),
      (W('gosma', 0, S['roofn']) + 0.5, 'stamp', 0), (W('Casco', 0, S['roofn']) + 0.5, 'stamp', 0), (W('Mergulho', 0, S['roofn']) + 0.5, 'stamp', 0),
      (W('Ficar', 0, S['roofn']) + 0.5, 'catch', 0), (W('Tartaruga', 0, S['roofn'] + 6), 'stamp', 0),
      (S['beach'] + 0.5, 'zap', 0), (S['beach'] + 0.7, 'bounce', 0), (W('Tartaruga', 0, S['beach']), 'squeak', 0.2), (W('sobrevive'), 'fail', 0), (D - 0.6, 'whoosh', 0)]
SEGS = [(0, S['sewer'], 'hook'), (S['sewer'], S['sea'], 'ch1'), (S['sea'], S['roofn'], 'ch3'), (S['roofn'], S['beach'], 'verdict'), (S['beach'], D + 1, 'hook')]
SIL = []
som2.MUSIC = False
som2.build(D, SEGS, SIL, EV, final_t=D - 0.4); shutil.move('som2.wav', 'sfx.wav')
musica2.build(D, SEGS, SIL, (S['roofn'] - 1.0, S['roofn']), D - 0.6, 'musica.wav'); print('ok', D)
