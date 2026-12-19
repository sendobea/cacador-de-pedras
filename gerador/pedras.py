# -*- coding: utf-8 -*-
"""As 30 pedras do quadro, na ordem do quadro."""

MIN, RMG, RSD, RMT = "Mineral", "Rocha magmática", "Rocha sedimentar", "Rocha metamórfica"

# nome, grupo, (rotulo dureza, menor, maior), desenho, cor1, cor2, [curiosidades]
PEDRAS = [
    ("Ágata", MIN, ("7", 7, 7), "aneis", "#B5651F", "#E8C79A|#8A3A12|#D9A86E|#6E2E0E", [
        "A ágata é quartzo que cresceu dentro de uma bolha vazia deixada pela lava. Como o espaço era fechado, ela foi se formando de fora para dentro, em camadas.",
        "Cada faixa é uma passagem de água: a água entrou carregando mineral dissolvido, deixou uma camada fina e secou. Quando voltou, começou a camada seguinte.",
        "Por isso o desenho de cada ágata conta quantas vezes a água passou por ali, e não existem duas iguais.",
        "A maior parte da ágata vendida no mundo sai do Rio Grande do Sul. Quando as cores são muito berrantes, é porque a pedra foi tingida depois de sair da mina."]),

    ("Prásio", MIN, ("7", 7, 7), "massa", "#9ED6B0", "#6FAE85", [
        "O prásio é quartzo verde, mas a cor não vem do quartzo: são agulhinhas de outro mineral que ficaram presas dentro dele enquanto ele crescia.",
        "Se você olhar a pedra contra a luz, dá para perceber essas agulhinhas espalhadas por dentro dela.",
        "O nome veio do grego prason, que quer dizer alho-poró, porque o verde dos dois é parecido.",
        "Como todo quartzo, ele é duro o bastante para riscar um vidro."]),

    ("Calcita mel", MIN, ("3", 3, 3), "romboedro", "#F2DC8A", "#D4B856", [
        "A calcita é o mineral que forma as conchas, a casca de ovo e as estalactites das cavernas. Tudo isso é feito da mesma substância.",
        "Uma gota de vinagre nela ferve, porque o ácido dissolve a calcita na hora. O calcário e o mármore do seu quadro fazem o mesmo, já que são feitos desse mesmo mineral.",
        "Uma lasca transparente de calcita divide a luz em dois caminhos, e por isso você enxerga a mesma letra duas vezes através dela.",
        "É um mineral mole: a ponta de um prego risca a superfície sem nenhum esforço."]),

    ("Calcita laranja", MIN, ("3", 3, 3), "romboedro", "#E9926A", "#C4653C", [
        "Esta é exatamente a mesma calcita do outro pedaço do seu quadro. O que mudou foi um pouquinho de ferro que entrou na receita e deixou a pedra laranja.",
        "Repare no formato dos pedaços: a calcita sempre se parte em blocos de cantos tortos, nunca em cubos certinhos.",
        "Debaixo de luz negra, muitas calcitas acendem em vermelho ou rosa, mesmo as que parecem comuns na luz do dia.",
        "Quando uma camada de calcita é aquecida e apertada dentro da Terra, ela se transforma em mármore."]),

    ("Jaspe zebra", MIN, ("7", 7, 7), "bandas", "#D8CFC0", "#5B4F42|#F0EADF|#8C8073", [
        "O jaspe é quartzo que cresceu misturado com barro e ferro, e é essa mistura que deixa a pedra opaca, sem nenhuma luz atravessando.",
        "As listras claras e escuras são camadas que se depositaram uma sobre a outra e endureceram juntas, cada uma com um pouco mais ou menos de ferro.",
        "Como cada lugar tinha uma lama diferente, não existem dois jaspes zebra com o mesmo desenho.",
        "Ele aceita um polimento muito liso, e é por isso que costuma virar pulseira, pingente e bolinha de enfeite."]),

    ("Ametista", MIN, ("7", 7, 7), "drusa", "#A98BC9", "#7A5FA0", [
        "A ametista é quartzo roxo. A cor aparece quando um pouquinho de ferro preso no cristal fica exposto, durante milhões de anos, à radiação natural da rocha em volta.",
        "Ela cresce apontando para dentro de bolhas ocas que a lava deixou no chão. Essas bolhas forradas de cristais se chamam geodos.",
        "No Rio Grande do Sul existem geodos tão grandes que uma pessoa cabe em pé lá dentro, e o estado é um dos maiores produtores do planeta.",
        "Se a ametista for aquecida, o roxo some e ela fica amarela. Nesse ponto ela muda de nome e passa a se chamar citrino."]),

    ("Quartzo rosa", MIN, ("7", 7, 7), "massa", "#EFD2D4", "#D3A6AB", [
        "Ao contrário dos outros quartzos, o rosa quase nunca forma cristais com ponta. Ele costuma aparecer em blocos maciços, como este.",
        "A cor vem de fibras finíssimas de outro mineral, espalhadas por dentro da pedra como uma poeira.",
        "A cor não aguenta sol forte: o rosa vai clareando se a pedra ficar muito tempo perto da janela.",
        "Apesar de tão diferente na aparência, ele é o mesmo mineral do cristal transparente e da areia da praia."]),

    ("Sodalita", MIN, ("5,5", 5, 6), "veios", "#3A4A7A", "#E4E6EC", [
        "A sodalita é azul-escura e tem riscos brancos atravessando. Esses riscos são calcita, que se formou dentro das rachaduras da pedra.",
        "O nome dela vem do sódio, que é um dos ingredientes da sua receita.",
        "Muita gente confunde sodalita com lápis-lazúli, mas dá para separar as duas na hora: o lápis-lazúli tem pontinhos dourados de pirita, e a sodalita não tem nenhum.",
        "Debaixo de luz negra, os riscos brancos costumam acender num laranja bem forte."]),

    ("Quartzo incolor", MIN, ("7", 7, 7), "cristal", "#EDEFF2", "#C9D1DA", [
        "Quando tem espaço para crescer livre, o quartzo sempre forma a mesma coisa: uma coluna de seis lados terminada em ponta. Ninguém corta, ele nasce assim.",
        "Aperte um cristal de quartzo e ele solta um pulsinho de eletricidade. O contrário também vale: passando eletricidade nele, ele vibra sempre no mesmo ritmo, e é esse ritmo que o relógio digital usa para contar os segundos.",
        "Ele risca vidro com facilidade, e quase nada no quadro consegue riscá-lo de volta.",
        "A areia da praia é quartzo que passou milhões de anos sendo quebrado e arredondado pelo mar."]),

    ("Bronzita", MIN, ("5,5", 5, 6), "massa", "#6B6A4A", "#46452F", [
        "Vire a bronzita devagar na luz e um brilho de bronze vai escorregando pela superfície, como se a pedra estivesse acesa por dentro.",
        "Esse brilho vem de lâminas microscópicas que se formaram dentro do cristal, todas viradas para o mesmo lado. Elas funcionam como milhares de espelhinhos juntos.",
        "Ela faz parte da mesma família de minerais que forma o basalto.",
        "Ela costuma aparecer em rochas que vieram de muito fundo, perto do manto da Terra."]),

    ("Mica", MIN, ("2,5", 2, 3), "folhas", "#6A4B3A", "#4A3024", [
        "A mica descasca em folhas tão finas que dá para enxergar através delas.",
        "Se você dobrar uma dessas folhas e soltar, ela volta sozinha para a posição de antes. Pouquíssimos minerais são elásticos desse jeito.",
        "Antes de o vidro ficar barato, essas folhas serviam de janelinha para fornos e lampiões, porque aguentam o calor sem quebrar.",
        "É a mica que faz o granito soltar aqueles brilhos quando o sol bate nele."]),

    ("Jaspe amarelo", MIN, ("7", 7, 7), "massa", "#C9961E", "#9A7014", [
        "O amarelo do jaspe vem do ferro, o mesmo que deixa alaranjado um portão enferrujado.",
        "Ele é completamente opaco: nem na borda mais fina a luz consegue atravessar.",
        "Mesmo cheio de impureza por dentro, continua tão duro quanto o cristal transparente, porque os dois são quartzo na base.",
        "No Egito e na Mesopotâmia, há mais de quatro mil anos, o jaspe já era polido e usado como amuleto."]),

    ("Microclínio", MIN, ("6", 6, 6), "bloco", "#A8D4CB", "#7CAFA6", [
        "O microclínio é um feldspato, e os feldspatos são o tipo de mineral mais comum da casca da Terra.",
        "Quando ele aparece nesse tom de verde-água, ganha um segundo nome e passa a ser chamado de amazonita.",
        "Ele quebra formando degraus planos e brilhantes, porque se parte sempre nas mesmas direções.",
        "Com o tempo, a chuva desmancha o feldspato e o transforma em argila. É dessa argila que saem pratos, vasos e azulejos."]),

    ("Selenita", MIN, ("2", 2, 2), "agulhas", "#F4C9A0", "#D9A273", [
        "A selenita é tão mole que a sua unha risca a superfície sem precisar de força nenhuma.",
        "Ela é a mesma gipsita de onde sai o gesso, tanto o das paredes quanto o que imobiliza um braço quebrado.",
        "O nome é uma homenagem a Selene, a deusa grega da Lua, por causa do brilho branco e leitoso da pedra.",
        "Não vale molhar: a selenita se dissolve devagar na água e vai perdendo o brilho."]),

    ("Jadeíta", MIN, ("6,5", 6, 7), "massa", "#8FA882", "#687F5E", [
        "Existem duas pedras diferentes que podem ser chamadas de jade. Uma é a jadeíta, esta aqui, e a outra é a nefrita.",
        "Ela não está entre as mais duras, mas é uma das mais difíceis de quebrar, porque por dentro é formada por fibras trançadas umas nas outras.",
        "Foi justamente essa resistência que levou os povos antigos a fazer ferramentas de jadeíta antes de conhecerem o metal.",
        "Na China o jade vale mais que o ouro há milhares de anos, mas o jade antigo de lá era a nefrita. A jadeíta só chegou da Birmânia há uns duzentos e poucos anos."]),

    ("Cianita", MIN, ("4,5 e 7", 4, 7), "lamina", "#6E8FC9", "#4A68A2", [
        "A cianita tem duas durezas ao mesmo tempo, coisa que quase nenhum mineral faz: no sentido do comprimento ela é mole, mas de lado fica bem mais dura.",
        "Isso acontece porque os átomos dela estão organizados em fileiras, e separar duas fileiras é mais fácil do que atravessar uma.",
        "Foi por causa dessa esquisitice que o nome antigo dela era distênio, que significa duas forças.",
        "O azul vem do ferro e do titânio que se misturaram ao cristal enquanto ele crescia."]),

    ("Talco", MIN, ("1", 1, 1), "massa", "#E3DEC8", "#C2BB9F", [
        "O talco é o mineral mais mole que existe, e justamente por isso ele ocupa o número 1 da escala de dureza.",
        "Ele é mole porque suas camadas de átomos quase não se seguram umas nas outras: ao menor toque, elas escorregam.",
        "É essa escorregada que você sente no dedo, aquela sensação de sabonete molhado.",
        "Moído bem fino, ele vira o pó de talco. O mesmo pó também entra na fabricação de papel, tinta e borracha."]),

    ("Hematita", MIN, ("6", 6, 6), "massa", "#5C5651", "#3A3531", [
        "A hematita é cinza por fora, mas o pó dela é vermelho-sangue. O nome vem daí: haima quer dizer sangue em grego.",
        "Ela é a principal fonte de ferro do planeta, então portões, panelas, pregos e carros começam todos numa mina de hematita.",
        "As pinturas vermelhas feitas nas cavernas há quarenta mil anos foram feitas com pó de hematita misturado a gordura ou água.",
        "Marte é vermelho pelo mesmo motivo: o chão de lá está coberto de poeira dessa pedra."]),

    # ------------------------------------------------ rochas
    ("Obsidiana", RMG, ("5,5", 5, 6), "lasca", "#201E22", "#121114", [
        "A obsidiana é vidro de vulcão. A lava esfriou tão depressa que os átomos não tiveram tempo de se organizar, e nenhum cristal chegou a se formar.",
        "Como não existe cristal nenhum por dentro dela, ela quebra em lascas curvas com um fio afiadíssimo, mais fino que o de um bisturi de aço.",
        "Foi por isso que tantos povos antigos escolheram a obsidiana para fazer facas, pontas de flecha e espelhos.",
        "Se você levantar uma borda bem fina contra a luz, a pedra deixa de ser preta e fica marrom translúcida."]),

    ("Basalto", RMG, ("6", 6, 6), "graos", "#403D3B", "#2B2927|#514C49|#5E5855", [
        "O basalto nasce da lava que chega à superfície e esfria em poucas horas. Nesse tempo tão curto, os cristais só conseguem ficar microscópicos.",
        "Ele é a rocha mais comum do planeta, porque todo o fundo dos oceanos é feito dele.",
        "No sul do Brasil, camadas antigas de basalto formaram os degraus por onde as Cataratas do Iguaçu despencam.",
        "Quando o basalto se desmancha com o tempo, ele vira a terra roxa, uma das mais férteis que existem."]),

    ("Granito", RMG, ("6 a 7", 6, 7), "graos", "#E3D9CB", "#F2E6D5|#8A8276|#D9A8A0|#2F2C2A", [
        "O granito também nasceu de magma, mas endureceu lá no fundo da Terra e levou muito mais tempo para esfriar. A receita dele não é a do basalto: tem bem mais quartzo.",
        "Como teve tempo de sobra, os cristais cresceram grandes, e é por isso que dá para ver cada grão a olho nu.",
        "São três minerais morando juntos: o quartzo, que é claro e vítreo, o feldspato, que é rosado ou branco, e a mica, que é escura e brilhante.",
        "É a pedra da pia da cozinha, do balcão da padaria e de boa parte das calçadas."]),

    ("Calcário", RSD, ("3", 3, 3), "camadas", "#EFE9DA", "#DFD7C3|#F6F2E8", [
        "O calcário é feito de conchas e esqueletos de bichos do mar que foram se acumulando no fundo e sendo prensados durante milhões de anos.",
        "A água da chuva é levemente ácida e vai dissolvendo essa rocha devagar. É assim que se formam as cavernas, com suas estalactites.",
        "Como ele é feito de calcita, também ferve quando leva vinagre.",
        "Queimado num forno bem quente, ele vira cal. Moído junto com argila e queimado de novo, vira cimento. Quase todo prédio do mundo começa numa pedreira como essa."]),

    ("Dolomito com hematita", RSD, ("3,5", 3, 4), "graos", "#6E655C", "#3A332C|#CFC6B6|#4E463E", [
        "Este é o mesmo dolomito do outro quadradinho, só que com manchas escuras de hematita espalhadas no meio dele.",
        "As manchas são ferro que estava dissolvido na água e foi se depositando nos espacinhos entre os grãos da rocha.",
        "O resultado é uma pedra com duas personalidades: a parte clara é mole e a parte escura é dura.",
        "É mais ou menos assim que nasce um minério, quando um metal vai se juntando num lugar só até valer a pena extrair."]),

    ("Dolomito", RSD, ("3,5", 3, 4), "camadas", "#E6E2D8", "#D2CCBE|#F2EFE7", [
        "O dolomito se parece muito com o calcário, mas tem magnésio na receita além do cálcio.",
        "Dá para separar os dois com vinagre: o calcário ferve na hora, e o dolomito reage bem mais devagar.",
        "As montanhas Dolomitas, na Itália, são feitas dessa rocha. As duas levam o nome de Dolomieu, o geólogo francês que descreveu a pedra.",
        "Como aguenta um calor altíssimo sem derreter, ele é usado para forrar as fornalhas onde se fabrica o aço."]),

    ("Ardósia", RMT, ("3,5", 3, 4), "placas", "#4A5560", "#39434D", [
        "A ardósia se parte em placas finas e lisas, sempre na mesma direção, como se alguém tivesse fatiado a pedra.",
        "Isso acontece porque ela nasceu de lama de fundo de lago, e o aperto da Terra alinhou todos os minerais achatados para o mesmo lado.",
        "Era dessa pedra que se faziam a lousa preta da escola e os quadrinhos de escrever com giz.",
        "Hoje ela vira telhado, piso e o tampo das mesas de sinuca profissionais, que precisam ser perfeitamente planas."]),

    ("Gnaisse", RMT, ("6 a 7", 6, 7), "bandas", "#E0D7C6", "#9C9388|#F2ECE0|#6E675F", [
        "O gnaisse se reconhece pelas faixas claras e escuras, que parecem ter escorrido dentro da pedra.",
        "Essas faixas apareceram porque o calor e a pressão separaram os minerais claros dos escuros, cada grupo indo para o seu lado.",
        "Ele chegou bem perto de derreter: um pouco mais de calor e teria virado magma de novo.",
        "O Pão de Açúcar e o Morro da Urca são blocos gigantes de gnaisse, e antes de serem apertados lá no fundo eles eram granito."]),

    ("Mármore", RMT, ("3", 3, 3), "veios", "#F2EFE8", "#B5AC9E", [
        "O mármore é calcário que foi aquecido e apertado dentro da Terra até os grãos crescerem e ficarem com cara de açúcar cristal.",
        "Mesmo depois disso ele continua mole o suficiente para ser esculpido com ferramenta de mão, e foi por isso que virou a pedra das estátuas.",
        "Os veios coloridos que cortam o mármore são a sujeira que já existia no calcário original, esticada pelo aperto.",
        "Como ainda é feito de calcita, ele também ferve quando leva vinagre."]),

    ("Serpentinito", RMT, ("3 a 5", 3, 5), "graos", "#4F6B4A", "#7FA070|#36512F|#9BB88C", [
        "Antes de ser serpentinito, esta rocha era cheia de olivina, um mineral verde que vem do manto da Terra, a camada que fica logo abaixo da casca do planeta.",
        "Quando essa rocha subiu e encontrou água no caminho, a água foi entrando nos cristais e trocando a estrutura deles por dentro. É essa troca que cria o serpentinito.",
        "O nome veio do desenho da superfície, que lembra a pele de uma cobra.",
        "Ela é levemente escorregadia ao toque, como se tivesse uma camada fina de sabão por cima."]),

    ("Quartzito", RMT, ("7", 7, 7), "graos", "#E0C078", "#EFD79E|#C2A157|#F5E7C4", [
        "O quartzito já foi arenito, que nada mais é do que areia colada. O aperto da Terra soldou os grãos uns nos outros até virarem um bloco só.",
        "A solda ficou tão boa que, quando a rocha quebra, a rachadura atravessa os grãos em vez de contorná-los.",
        "Por ser muito duro e praticamente não se gastar, ele vira piso, bancada e pedra de calçada.",
        "A Serra do Cipó e boa parte da Chapada Diamantina são feitas de quartzito."]),

    ("Esteatito", RMT, ("1", 1, 1), "massa", "#8A9088", "#6A7068", [
        "O esteatito é talco em bloco maciço, o que faz dele, junto com o próprio talco, a pedra mais mole da sua coleção.",
        "É tão mole que dá para riscar com a unha e esculpir com uma faca comum de cozinha.",
        "Por causa disso ele ficou conhecido como pedra-sabão, e é dele que são feitas as panelas mineiras e as esculturas do Aleijadinho.",
        "Ao mesmo tempo, ele aguenta fogo direto sem rachar, e é essa combinação que explica a panela."]),
]
