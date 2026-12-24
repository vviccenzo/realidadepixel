"""Onda 7: mesmo formato das anteriores (pasta, tema, título, pergunta, hashtags, fatos). Ids 401+ são temas novos desta onda, fora do acervo."""
W = 'https://en.wikipedia.org/wiki/'; P = 'https://pmc.ncbi.nlm.nih.gov/articles/'
ONDA = [
('simpsons', 402, 'Os Simpsons', 'lixo nuclear brilha verde?', '#ossimpsons #energia #ciencia', [
  ('O brilho verde era de tinta com rádio, usada em relógio antigo; não é o rádio que brilha verde, é a tinta', [('MIT', 'https://oge.mit.edu/glowing-green-goo'), ('Mental Floss', 'https://www.mentalfloss.com/article/541196/where-did-myth-radiation-glows-green-come')], ''),
  ('Um peixe de três olhos foi pescado em 2011 no lago de uma usina na Argentina; a causa nunca foi confirmada', [('Infobae', 'https://www.infobae.com/2011/10/26/613506-el-pez-tres-ojos-los-simpson-era-argentino/'), ('Grist', 'https://grist.org/article/2011-10-28-great-we-have-three-eyed-fish-now/')], '')]),
('espada', 16, 'One Piece', 'uma espada corta aço?', '#onepiece #zoro #fisica', [
  ('Uma katana cortou chapa fina, de 0,4 mm; aço grosso estraga o fio', [('True Katana', 'https://truekatana.com/knowledge-base/541/can-a-japanese-katana-cut-through-steel')], ''),
  ("Jato de água com areia corta mais de 30 cm de aço, com um fio fino a quase quatro vezes a velocidade do som", [('Flow', 'https://www.flowwaterjet.com/Learn/How-Waterjet-Works'), ('The Fabricator', 'https://www.thefabricator.com/thefabricator/article/waterjetcutting/pressure-matters-in-abrasive-waterjet-cutting')], '')]),
('pacman', 401, 'Pac-Man', 'uma gosma resolve labirinto?', '#pacman #games #natureza', [
  ('Um ser de uma célula só, sem cérebro, achou o caminho mais curto de um labirinto', [('Nature', 'https://www.nature.com/articles/35035159')], ''),
  ('Em 2010 ele fez uma rede parecida com a de trens de Tóquio', [('PubMed', 'https://pubmed.ncbi.nlm.nih.gov/20093467/'), ('Scientific American', 'https://www.scientificamerican.com/blog/observations/slime-mold-validates-efficiency-of-tokyo-rail-network/')], '')]),
('kirby', 412, 'Kirby', 'dá pra engolir algo maior que você?', '#kirby #games #natureza', [
  ('O engolidor-negro tem uns 25 cm e engole peixe com o dobro do comprimento e dez vezes o peso', [('Woods Hole', 'https://www.whoi.edu/ocean-learning-hub/ocean-facts/black-swallower'), ('Wikipedia', W + 'Black_swallower')], ''),
  ('Em 2007 acharam um de 19 cm com um peixe de 86 cm dentro; a comida apodreceu antes de digerir', [('Wikipedia', W + 'Black_swallower')], '')]),
('mumia', 408, 'A Múmia', 'dá pra ouvir a voz de um morto?', '#amumia #egito #historia', [
  ('A garganta de Nesyamun, de 3 mil anos, foi medida em tomografia, impressa em 3D e fez um som em 2020', [('PMC6978302', P + 'PMC6978302'), ('Science News', 'https://www.sciencenews.org/article/3d-printed-vocal-tract-ancient-mummy-voice-speak-beyond-grave')], '')]),
('gojo', 423, 'Jujutsu Kaisen', 'você encosta mesmo nas coisas?', '#jujutsukaisen #gojo #fisica', [
  ('As nuvens de elétrons não dividem o mesmo lugar, e o empurrão entre elas é o que você sente ao tocar', [('Science Focus', 'https://www.sciencefocus.com/qanda/touch-illusion-sense'), ('WTAMU', 'https://wtamu.edu/~cbaird/sq/2013/04/16/do-atoms-ever-actually-touch-each-other/')], ''),
  ('Metade, mais um quarto, mais um oitavo e assim sem parar soma exatamente 1', [], 'conta')]),
('riso', 409, 'Coringa', 'dá pra rir sem conseguir parar?', '#coringa #mente #historia', [
  ('Em 1962, na Tanganica, três alunas começaram, 95 de 159 tiveram crises, e a escola fechou', [('Wikipedia', W + 'Tanganyika_laughter_epidemic')], ''),
  ('Ao ouvir riso, o cérebro já prepara os músculos do rosto', [('Nature News', 'https://www.nature.com/news/2006/061211/full/news061211-7.html')], '')]),
('tetris', 367, 'Tetris', 'por que o jogo entra no seu sonho?', '#tetris #games #cerebro', [
  ('Aos 13 anos, Willis Gibson foi o primeiro a travar o jogo, no nível 157, em dezembro de 2023', [('NPR', 'https://npr.org/2024/01/03/1222737191/beat-tetris-willis-gibson-oklahoma-kill-screen')], ''),
  ('De cinco pessoas com amnésia, três viram os blocos ao adormecer sem lembrar do jogo (2000)', [('Harvard', 'https://news.harvard.edu/gazette/story/2000/10/just-sleep-on-it-and-empty-the-brains-in-box')], ''),
  ('De 71 pacientes de acidente, quem jogou até seis horas depois teve menos lembranças ruins na semana', [('Oxford', 'https://www.ox.ac.uk/news/2017-03-28-tetris-used-prevent-post-traumatic-stress-symptoms')], '')]),
('moana', 411, 'Moana', 'dá pra cruzar o oceano sem mapa?', '#moana #disney #navegacao', [
  ('Em 1976 a canoa Hokulea foi do Havaí ao Taiti, uns 4.000 km, em 34 dias e sem instrumento', [('Wikipedia', W + 'Hokulea'), ('National Geographic', 'https://www.nationalgeographic.com/history/article/woman-navigated-3000-mile-pacific-voyage-without-maps-technology')], '')]),
('voar', 25, 'Superman', 'dá pra voar sem asa?', '#superman #dc #fisica', [
  ('Em 2018 um avião sem peça móvel voou 60 m empurrado por vento elétrico, com 40.000 volts', [('MIT', 'https://news.mit.edu/2018/first-ionic-wind-plane-no-moving-parts-1121')], '')]),
('magali', 413, 'Turma da Mônica', 'cabe uma melancia inteira na barriga?', '#turmadamonica #magali #corpohumano', [
  ('Vazio, o estômago tem meio litro; cheio, de 1 a 2; o de competidor chega a uns 4', [('Live Science', 'https://www.livescience.com/health/how-much-can-your-stomach-expand-after-a-big-meal')], ''),
  ('Num teste de 2007, uma pessoa comum parou em 7 cachorros-quentes e o competidor comeu 36 em dez minutos', [('Penn Medicine', 'https://pennmedicine.org/news/news-blog/2014/july/eating-competitively-penn-gast'), ('Popular Science', 'https://www.popsci.com/science/article/2012-02/fyi-do-competitive-eaters-have-unusual-stomachs/')], ''),
  ('Melancia é 92% água', [('Cleveland Clinic', 'https://health.clevelandclinic.org/benefits-of-watermelon')], '')]),
('ness', 416, 'Lago Ness', 'o DNA da água acha o monstro?', '#lagoness #misterio #dna', [
  ('De 250 amostras de água saiu DNA de enguia em quase todas e nada de réptil (2019); o tamanho da enguia não dá pra saber', [('Univ. de Otago', 'https://www.otago.ac.nz/news/newsroom/first-edna-study-of-loch-ness-points-to-something-fishy')], ''),
  ('A foto famosa de 1934 era um submarino de brinquedo com uma cabeça moldada', [('PBS NOVA', 'https://www.pbs.org/wgbh/nova/lochness/legend3.html')], ''),
  ('O lago ficou debaixo de geleira na última era do gelo, e o plesiossauro sumiu há 66 milhões de anos', [('CBC', 'https://www.cbc.ca/lite/story/1.6542710')], '')]),
('areia', 406, 'Homem-Areia', 'dá pra ter um corpo de areia?', '#homemaranha #marvel #fisica', [
  ('Com 1% de água, um castelo de areia chega a 5 m; a água faz pontes entre os grãos', [('Scientific Reports', 'https://www.nature.com/articles/srep00549'), ('Univ. de Amsterdã', 'https://www.uva.nl/en/content/news/news/2012/08/how-do-you-make-the-perfect-sandcastle.html')], '')]),
('pinguim', 419, 'Pinguins de Madagascar', 'dá pra dormir de 4 em 4 segundos?', '#madagascar #pinguim #sono', [
  ('O pinguim-de-barbicha cochila mais de 10 mil vezes por dia, uns 4 segundos cada, e soma 11 horas (2023)', [('Scientific American', 'https://www.scientificamerican.com/article/penguins-take-more-than-10-000-mini-naps-every-day/'), ('Max Planck', 'https://www.mpg.de/21169426/1127-orni-penguins-nesting-in-a-dangerous-environment-obtain-large-quantities-of-sleep-via-seconds-long-microsleeps-154562-x')], '')]),
('anaconda', 417, 'Anaconda', 'uma sucuri engole gente?', '#anaconda #cobra #natureza', [
  ('O recorde da sucuri é de 227 kg e 8,43 m', [('Museu de História Natural', 'https://www.nhm.ac.uk/discover/what-is-the-biggest-snake-in-the-world.html')], ''),
  ('Nenhum caso de sucuri comendo gente foi confirmado', [('Discover Wildlife', 'https://www.discoverwildlife.com/reptiles/green-anaconda')], ''),
  ('O aperto para o sangue em segundos, visto com jiboia e rato (2015)', [('J. of Experimental Biology', 'https://cob.silverchair.com/jeb/article-pdf/218/14/2279/1912498/jeb121384.pdf')], ''),
  ('A titanoboa tinha uns 13 m e mais de uma tonelada', [('Florida Museum', 'https://www.floridamuseum.ufl.edu/100years/titanoboa/')], '')]),
('corre-agua', 407, 'Os Incríveis', 'dá pra correr em cima da água?', '#osincriveis #pixar #fisica', [
  ('O basilisco corre na água batendo o pé, empurrando e tirando antes de o buraco de ar fechar', [('Nature', 'https://www.nature.com/articles/380340a0'), ('J. of Experimental Biology', 'https://cob.silverchair.com/jeb/article/206/23/4363/13957/Three-dimensional-hindlimb-kinematics-of-water')], ''),
  ('Uma pessoa teria que correr a uns 105 km/h', [('Discover Wildlife', 'https://www.discoverwildlife.com/animal-facts/basilisk-lizard-running-on-water')], '')]),
('mandragora', 421, 'Harry Potter', 'uma planta pode gritar?', '#harrypotter #plantas #natureza', [
  ('Tomateiro com sede estala umas 35 vezes por hora; regado, menos de uma', [('bioRxiv', 'https://www.biorxiv.org/content/10.1101/507590.full.pdf'), ('Univ. de Tel Aviv', 'https://english.tau.ac.il/node/3334')], ''),
  ('O som é agudo demais pra gente, e lembra plástico-bolha', [('Smithsonian', 'https://www.smithsonianmag.com/smart-news/plants-make-noises-when-stressed-study-finds-180981920/')], ''),
  ('A mandrágora existe, e a raiz é venenosa', [('Serviço Florestal dos EUA', 'https://www.fs.usda.gov/wildflowers/ethnobotany/Mind_and_Spirit/mandrake.shtml'), ('Royal College of Physicians', 'https://history.rcplondon.ac.uk/blog/charlatanical-knavery')], '')]),
('fantasma', 418, 'Os Caça-Fantasmas', 'um som pode criar um fantasma?', '#cacafantasmas #misterio #som', [
  ('Em 1998 um engenheiro ligou o vulto do laboratório a um ventilador de 19 hertz; ele mesmo disse que faltava prova', [('Wikipedia', W + 'Vic_Tandy')], ''),
  ('Em 1921, a casa assombrada de um relato médico tinha a fornalha vazando monóxido de carbono', [('IFLScience', 'https://www.iflscience.com/100yearold-haunted-house-mystery-solved-by-professor-and-ophthalmologist-59607')], '')]),
('flintstones', 403, 'Os Flintstones', 'gente e dinossauro viveram juntos?', '#osflintstones #dinossauro #historia', [
  ('Quando o último dinossauro grande sumiu faltavam uns 65 milhões de anos pra primeira pessoa', [('USGS', 'https://pubs.usgs.gov/gip/dinosaurs/together.html')], ''),
  ('O tiranossauro viveu mais perto de você do que do estegossauro', [('USGS', 'https://pubs.usgs.gov/gip/dinosaurs/together.html')], 'conta')]),
('shrek', 404, 'Shrek', 'dá pra fazer vela com cera de ouvido?', '#shrek #baleia #natureza', [
  ('Um tampão de cera de baleia-azul tinha 25 cm e guardava a vida dela em camadas', [('Nature News', 'https://www.nature.com/news/whale-earwax-a-time-capsule-for-stress-and-toxins-1.13750'), ('Live Science', 'https://www.livescience.com/39727-blue-whale-earwax-chemical-archive.html')], '')]),
('alice', 410, 'Alice no País das Maravilhas', 'existe a síndrome de Alice?', '#alice #disney #cerebro', [
  ('A síndrome ganhou nome em 1955: a pessoa vê a mão ou os objetos maiores ou menores, e costuma passar sozinha', [('MIT Press', 'https://thereader.mitpress.mit.edu/the-curious-case-of-alice-in-wonderland-syndrome'), ('Scientific American', 'https://www.scientificamerican.com/article/how-rare-alice-in-wonderland-syndrome-warps-reality/')], ''),
  ('Se a enxaqueca do autor inspirou o livro ainda se discute', [('PMC5223006', P + 'PMC5223006')], '')]),
('toystory', 405, 'Toy Story', 'quanto tempo dura um brinquedo?', '#toystory #pixar #plastico', [
  ('Uma pecinha de montar dura de 100 a 1.300 anos no mar, por conta feita com 50 peças achadas na praia', [('Univ. de Plymouth', 'https://www.plymouth.ac.uk/news/study-suggests-lego-bricks-could-survive-in-ocean-for-up-to-1300-years')], '')]),
('sereia', 414, 'A Pequena Sereia', 'sereia existe?', '#apequenasereia #disney #mar', [
  ('Nunca acharam prova de sereia', [('NOAA', 'https://oceanservice.noaa.gov/facts/mermaids.html')], ''),
  ('Em janeiro de 1493 Colombo anotou três; eram peixes-boi', [('Smithsonian', 'https://ocean.si.edu/ocean-life/marine-mammals/mermaids-manatees-myth-and-reality')], ''),
  ('O povo Bajau passa até cinco horas por dia mergulhando e tem o baço uns 50% maior', [('UC Berkeley', 'https://news.berkeley.edu/2018/04/19/enlarged-spleen-key-to-diving-endurance-of-sea-nomads/'), ('NPR', 'https://www.npr.org/sections/goatsandsoda/2018/04/24/604059598/the-secret-to-deep-diving-may-lie-in-the-spleen')], '')]),
('yeti', 415, 'Abominável', 'o que o DNA do yeti mostrou?', '#abominavel #yeti #misterio', [
  ('De nove amostras testadas em 2017, oito eram de urso e uma de cachorro', [('Univ. de Buffalo', 'https://www.buffalo.edu/news/releases/2017/11/037.html'), ('National Geographic', 'https://www.nationalgeographic.com/science/article/yeti-legends-real-animals-dna-bears-himalaya-science')], ''),
  ('A pegada comprida é uma pata em cima da outra, e o sol aumenta', [('National Geographic', 'https://www.nationalgeographic.com/animals/article/yeti-abominable-snowman-bear-daniel-taylor')], '')]),
('rio-azul', 420, 'Rio', 'a ararinha-azul é mesmo azul?', '#rio #ararinhaazul #brasil', [
  ('Nenhuma ave faz tinta azul: a cor vem da estrutura da pena, que contra a luz fica marrom', [('Smithsonian', 'https://insider.si.edu/2016/04/blue-bird-not-blue/'), ('Cornell', 'https://academy.allaboutbirds.org/how-birds-make-colorful-feathers/')], ''),
  ('Vinte ararinhas foram soltas em 2022 em Curaçá, na Bahia, e já nasceram filhotes na natureza', [('Smithsonian', 'https://www.smithsonianmag.com/science-nature/brazil-beautiful-blue-bird-star-animated-hit-rio-real-life-bringing-species-back-from-brink-180989841')], '')]),
('borboleta', 422, 'Efeito Borboleta', 'uma borboleta causa um tornado?', '#efeitoborboleta #caos #ciencia', [
  ('Em 1961 Lorenz digitou 0,506 no lugar de 0,506127, e a previsão mudou toda', [('MIT Technology Review', 'https://www.technologyreview.com/2011/02/22/196987/when-the-butterfly-effect-took-flight/')], ''),
  ('O limite da previsão do tempo é de umas duas semanas', [('Wikipedia', W + 'Edward_Norton_Lorenz')], '')]),
]
