# Geometria, Posicionamento e Realismo — Auditoria da V3 e Gabarito da Cena Perfeita

Terceiro relatório da cena do pôr do sol em Rust. Desta vez o foco não é
sincronia nem defeito grosseiro: é **geometria de construção, desenho de
cada objeto, forma, ângulo, perspectiva e o caminho para um realismo
ilustrado convincente** — sem perder a identidade vetorial do Pop
Editorial. Cada objeto é medido como está na v3, diagnosticado e
reespecificado com medidas exatas para a v4.

Data: 2026-12-25. Arquivo auditado: `video-complexo-rust-v3.mp4`
(1920×1080, 30 fps, 9,5 s). Código: `src/bin/complexo3.rs`.
Frames examinados: 0,20 / 1,45 / 3,50 / 4,60 / 6,40 / 7,86 / 9,40 s,
com crops do personagem, do farol, do sol/nuvens e do chão.

---

## 1. Veredito: onde a v3 está e o que “mais realismo” significa aqui

A v3 resolveu intenção e espaço: o braço mira o sol, o farol tem chão,
a grama nasce da colina, o sol desce até o horizonte. O que resta é a
diferença entre **forma desenhada** e **forma construída**:

- O personagem é montado de primitivas coladas: cabeça-círculo,
  tronco-trapézio, braço-tubo, perna-cilindro, sapato-elipse.
- O farol é um ícone frontal: triângulo sobre retângulos listrados,
  sem volume de cilindro.
- A nuvem é um aglomerado de círculos com fundo reto.
- A montanha é uma duna lisa; o mar, uma faixa com linhas; a grama,
  um pente de traços verticais.
- A luz é declarada (sol à direita), mas quase nenhum objeto tem os
  três valores — luz, meio-tom e sombra — que fazem o olho acreditar
  em volume. O “rim” do tronco virou uma listra amarela de costura.

**Realismo, aqui, não é fotorrealismo.** É o nível que este relatório
chama de **realismo ilustrado (semi-realista vetorial)**: mesma
silhueta e paleta, mas cada objeto construído com geometria correta —
cilindro vira cilindro, cabeça ganha crânio e mandíbula, chão vira
plano em perspectiva, luz produz sombra coerente em tudo. É o salto
entre “desenho bonitinho” e “cena que parece um lugar de verdade”,
mantendo o estilo.

| Dimensão | V3 | O que segura |
|---|---|---|
| Posicionamento/composição | 8,0 | Massa de nuvem desequilibra o canto direito |
| Geometria de construção | 5,5 | Primitivas coladas, sem construção anatômica |
| Perspectiva | 6,0 | Câmera não declarada; objetos frontais ortográficos |
| Volume e luz | 6,0 | Um valor por objeto; sombra quase invisível |
| Desenho dos objetos | 6,5 | Farol-ícone, nuvem-bolha, montanha-duna |
| Personagem | 7,0 | Identidade boa, anatomia de boneco |
| Materiais/textura | 5,0 | Preenchimento chapado em tudo |
| Atmosfera/profundidade | 7,5 | Véu e céu funcionando; foco igual em tudo |
| **Geral** | **6,8** | **Bonito e intencional; ainda não é “real”** |

---

## 2. A câmera que a v3 já tem (sem ter declarado)

Medindo a v3: horizonte/linha do mar em y≈700, sola do personagem em
y≈955, olhos em y≈562, altura total ≈493 px. A distância sola→horizonte
é 255 px, ou seja, **a câmera está a 52% da altura do personagem —
altura da cintura, olhando levemente para cima**. Isso não foi uma
decisão, foi um acidente das coordenadas, e ele cobra preço:

- Sapato desenhado como elipse vista de cima contradiz câmera baixa:
  de baixo, vê-se menos o topo do sapato e mais a lateral/sola.
- Farol frontal sem elipse de base contradiz qualquer câmera: cilindro
  visto de qualquer altura mostra a base como elipse.
- Queixo, parte de baixo do cachecol e galeria do farol deveriam
  aparecer levemente — não aparecem porque tudo é frontal.

**Decisão para a v4 (declarar e obedecer):** câmera na altura do peito
do personagem, horizonte em **y=668**, lente equivalente a ~35 mm
(campo aberto sem distorção), personagem visto em 3/4 leve, chão como
plano que foge para o horizonte. Com horizonte em 668 e sola em 955, a
câmera fica a 58% da altura dele — olhar do espectador quase na altura
dos olhos dele, que é o enquadramento certo para uma cena de
contemplação. Todas as elipses de chão (base do farol, sombra, poça de
luz, reflexo) usam a mesma razão de achatamento: **altura da elipse =
0,26 × largura** perto do primeiro plano, tendendo a 0,10 perto do
horizonte.

Regras de perspectiva que passam a valer:

1. **Um horizonte, um ponto de fuga central** (x≈1180, y=668, atrás do
   sol à direita — a fuga puxa o olhar para onde a história acontece).
2. Linhas de chão (borda da colina, margem do mar, fileiras de grama)
   convergem suavemente para esse ponto; nenhuma horizontal perfeita
   abaixo do horizonte, exceto a linha do mar distante.
3. Objeto cilíndrico (farol, tronco, braço, perna) sempre mostra
   curvatura: faixa horizontal vira arco, topo e base viram elipse.
4. Escala por profundidade: objeto na linha do horizonte tem ~0,32× o
   tamanho que teria na sola do personagem; na base do farol (y=850),
   ~0,62×; no personagem, 1,0×.
5. Nitidez por profundidade: primeiro plano contorno 7–8 px e cor
   cheia; plano médio contorno 4–5 px e véu atmosférico 15%; fundo
   sem contorno, véu 30–40% e borda suavizada (blur 1,5–3 px).

---

## 3. Posicionamento — o que está certo, o que ajustar

### 3.1 O que funciona
- Triângulo de leitura texto (superior esquerdo) → personagem
  (centro-esquerdo, x=735) → sol (direita, x=1370). O braço apontando
  fecha a diagonal personagem→sol.
- Farol em x=250 como contrapeso vertical do lado esquerdo.
- Cabeça do personagem contra a montanha escura: contraste de valor
  correto atrás do rosto.
- Sol tangenciando a crista da montanha perto do fim: o momento
  “tocando o horizonte” está bem cronometrado.

### 3.2 Desequilíbrios
- **Massa de nuvem no canto superior direito** compete com o sol e
  pesa mais que o bloco de texto. As 5 nuvens nascem todas na metade
  direita (para fugir da caixa do texto) e viraram um bloco único de
  bolhas. Correção: 3 massas de nuvem com tamanhos bem diferentes
  (grande 640 px atrás/acima do sol com alfa baixo, média 420 px no
  centro-direita, pequena 260 px perto da borda), alturas diferentes
  (y=70 / 150 / 230) e nenhuma com a base na mesma linha.
- **Horizontal dura atravessando a cena** em y≈624: cachecol + braço
  apontando formam uma régua reta do x=480 ao x=1030. Quebrar com o
  cachecol caindo 18° (já previsto) e o cotovelo do braço 26 px abaixo
  da linha ombro→mão.
- **Tangências perigosas**: topo da cabeça quase tangencia a crista da
  montanha clara; ponta do cachecol aponta para o farol e quase o toca
  visualmente; faixa fina de nuvem cruza o disco do sol como um anel de
  Saturno (ver §5.2). Regra: ou sobrepõe com decisão (oclusão clara) ou
  afasta pelo menos 28 px. Tangência é o erro que o olho registra como
  “algo estranho” sem saber nomear.
- **Vazio inferior direito**: colina escura sem detalhe de x=1300–1920.
  É onde o reflexo do sol e a espuma deveriam trabalhar; hoje o reflexo
  é um punhado de traços-coeda. Correção no §5.5.

### 3.3 Mapa de posicionamento da v4 (coordenadas finais)

| Elemento | Centro/base | Tamanho | Profundidade |
|---|---|---|---|
| Caixa de texto | x=112–1010, y=84–430 | — | interface |
| Nuvem grande | centro (1420, 150) | 640×190 | fundo, alfa 0,16 |
| Nuvem média | centro (1150, 265) | 420×140 | fundo, alfa 0,22 |
| Nuvem pequena | centro (1760, 320) | 270×95 | fundo, alfa 0,26 |
| Sol | centro (1380, 540→668) | raio 235, escala Y 0,94 | fundo |
| Montanha longe | crista y≈500–640 | — | véu 35% |
| Montanha média | crista y≈575–700 | — | véu 20% |
| Montanha perto | crista y≈650–768 | — | véu 8% |
| Horizonte/mar | linha y=668 | — | — |
| Farol | centro x=268, base y=852, telhado y=452 | 400 px | médio, véu 15% |
| Rocha do farol | centro (268, 858) | 300×64, facetada | médio |
| Personagem | centro x=748, sola y=955, topo y≈462 | 493 px | frente |
| Sombra projetada | da sola até (438, 978) | ~330 px | chão |
| Reflexo do sol | coluna x=1380, y=675–1020 | largura 90→360 | mar |
| Colina | crista (0,884)→(748,840)→(1320,908)→(1920,990) | — | frente |
| Grama | faixa da crista até 150 px abaixo | tufo 24–72 px por profundidade | frente |

---

## 4. Personagem — geometria, anatomia e construção

### 4.1 Medidas atuais e o problema
Altura 493 px: cabeça-círculo de 180 px de diâmetro (**36,5%** da
altura), tronco de ~166 px, pernas de ~150 px, sapato de 96×38 px.
É proporção de boneco chibi: cabeça enorme, perna curta, pé gigante.
Isso tem charme e é a identidade atual — mas é o teto do realismo.
Há dois caminhos, e a escolha é do Jean:

- **Caminho A — manter o chibi, construir direito.** Cabeça continua
  grande, mas ganha crânio, mandíbula, pescoço, articulações e volume.
  Realismo ilustrado dentro do estilo. Recomendado: preserva a
  identidade que já funciona no celular.
- **Caminho B — proporções semi-realistas.** Cabeça de 150 px (30%),
  pernas mais longas, pé menor. Mais “real”, mas o personagem vira
  outro — e perde leitura em tela pequena.

Este relatório especifica o **Caminho A** com medidas; o B é só trocar
a tabela de proporções.

### 4.2 Construção anatômica (Caminho A, altura total 493 px)
- **Cabeça**: não é círculo. Crânio é elipse de 176×188 px, mandíbula
  afunila para um queixo arredondado de 84 px de largura; bochechas
  com leve volume. Linha dos olhos a 52% da altura da cabeça (hoje os
  olhos estão altos demais, reforçando o boneco).
- **Pescoço**: 34 px de largura, 22 px visíveis entre queixo e gola,
  com sombra de oclusão sob o queixo (alfa 0,28). Sem pescoço, a cabeça
  é uma bola pousada no tronco — é o que acontece hoje.
- **Ombros**: linha de ombro de 168 px, inclinada 2,5° (lado do braço
  levantado 8 px mais alto). Ombro é esfera/cápsula, não canto do
  trapézio: o braço nasce de um volume redondo de 52 px.
- **Tronco**: caixa torácica que afunila para a cintura (largura 168 no
  peito → 142 na cintura → 150 no quadril), barra da roupa sobre o
  quadril. Três valores: luz quente na borda direita (rim de 8–12 px
  com degradê, não listra), meio-tom turquesa, sombra fria à esquerda
  ocupando 30% da largura.
- **Braço em dois segmentos**: braço superior 104 px, antebraço 96 px,
  mão 44 px. Espessura afunila: 44 px no ombro → 34 no cotovelo → 28
  no pulso. Cotovelo sempre presente, mesmo apontando (dobra 12–18°).
  Mão com palma, polegar e indicador; dedos restantes agrupados em
  forma única com 2 sulcos.
- **Perna em dois segmentos**: coxa 92 px, canela 88 px, espessura
  48→34→28 px, joelho marcado por leve volume e dobra da calça.
  Perna de apoio reta; perna livre com joelho dobrado 10° e pé
  adiantado 18 px.
- **Pé/sapato**: forma de cunha em perspectiva, não elipse. Comprimento
  94 px, altura do calcanhar 30 px, biqueira arredondada apontando
  12° para fora, sola visível como faixa de 9 px mais escura embaixo,
  cadarço ou costura simples. Elipse de sapato só serve para vista de
  cima — e a câmera está na altura do peito.
- **Roupa**: gola, punho e barra com espessura; 2–3 dobras de tecido
  onde o corpo dobra (axila do braço levantado, cintura, joelho);
  dobra é linha curva curta com sombra suave ao lado, não risco.
- **Cachecol**: fita com espessura e torção — a face de cima mais clara,
  a de baixo mais escura, a ponta gira mostrando as duas faces; nó com
  volume na frente; franja de 4 tiras na ponta. Vento da direita:
  queda de 18° e onda com amplitude crescente até a ponta.

### 4.3 Rosto — geometria
- Olhos: largura 30 px, distância entre centros 66 px, íris de 15 px
  com pupila de 7 px e brilho de 2,5 px no quadrante superior direito
  (lado da luz). Pálpebra superior com linha de 4 px; olho do lado
  distante (esquerdo, no 3/4) 12% mais estreito.
- Sobrancelhas: forma de cunha afunilando para fora, não arco uniforme;
  a do lado do sol 4 px mais alta quando ele olha para lá.
- Nariz: traço mínimo em L de 12 px só visível no 3/4, sombra suave
  embaixo. Orelha: forma de C de 26 px do lado visível, com sombra
  interna.
- Boca: largura 38 px no sorriso, canto do lado do olhar 3 px mais
  alto (sorriso assimétrico é humano); no espanto, oval de 28×36 px
  com língua e sombra interna.
- Cabelo: massa com planos — topo iluminado, lateral em sombra, mechas
  da testa com pontas em alturas diferentes, costeletas, nuca sobre a
  gola. Brilho como forma larga suave, nunca linha.

### 4.4 Ângulos do corpo (valores-alvo)
| Articulação | Repouso | Apontando (3,4–4,6 s) | Fecho aberto (6,3 s+) |
|---|---|---|---|
| Cabeça (virada p/ direita) | 0° | 12° | 7° |
| Queixo | 0° | erguido 3° | abaixado 2° |
| Ombro direito | braço a 78° do tronco | −13° da horizontal | 38° abaixo da horizontal |
| Cotovelo direito | dobra 22° | dobra 14° | dobra 18° |
| Pulso/indicador | — | alinhado ao centro do sol (−8° da mão ao alvo) | palma para cima |
| Quadril | deslocado 10 px p/ esquerda | idem | idem |
| Joelho esquerdo (apoio) | 2° | 2° | 2° |
| Joelho direito (livre) | 10° | 10° | 8° |
| Pés | abertos 12° cada | idem | idem |

Conferência do apontar na v3: ombro (800,675) → mão (1024,624) =
−12,8°; mão → centro do sol em 3,5 s (1370,575) = −8,1°. O dedo,
desenhado a −13°, prolongado passa ~30 px acima do centro do disco.
Na v4 o indicador deve seguir o ângulo mão→alvo (−8°), não o ângulo
do braço. Detalhe pequeno, mas é o tipo de coisa que separa “apontando
para lá” de “apontando para aquilo”.

---

## 5. Objetos e formas — diagnóstico e redesenho

### 5.1 Nuvens
**Hoje**: aglomerado de círculos com arcos internos visíveis, base reta
com linha de corte, todas do mesmo tamanho e na mesma altura, cor
cinza-lavanda uniforme. Lê “nuvem de emoji” e pesa no canto direito.
**Perfeita**: massa volumétrica com topo fofo irregular e base mais
plana **dissolvida em alfa**; três valores — topo iluminado pelo sol
(`#FFD9C0` alfa 0,5), corpo (`#B9A8C9` alfa 0,32), base em sombra
violeta (`#6E5F8F` alfa 0,28) com a borda inferior rosada onde a luz
bate por baixo; borda com blur de 8–14 px; escala em perspectiva
(nuvem perto maior e mais baixa, longe menor e mais alta); deriva para
a esquerda no vento declarado, com a forma mudando devagar (dois
sprites em crossfade lento ou escala não-uniforme de ±3%).

### 5.2 Sol e faixa de nuvem
**Hoje**: semicírculo amarelo chapado; uma elipse fina e reta cruza o
disco como anel de Saturno/prato — é a “faixa de nuvem” desenhada como
elipse perfeita, e ela denuncia o truque.
**Perfeito**: disco com degradê radial próprio (centro `#FFEFC0`,
borda `#FFB347`, base `#FF7B33`), achatamento vertical 0,94 perto do
horizonte, halo em degradê radial sem borda; faixas de nuvem na frente
do disco são **formas irregulares alongadas** com topo ondulado e base
dissolvida, alfa 0,35, cor quente por baixo — nunca elipse geométrica.
Quando o disco toca o mar, um caminho de luz (reflexo) nasce alinhado
sob ele e o brilho do horizonte aumenta ao redor do ponto de contato.

### 5.3 Montanhas
**Hoje**: três dunas lisas de cristas paralelas; a camada longe é uma
fita lavanda que lê como névoa ou neve; nenhuma face, nenhuma aresta.
**Perfeitas**: silhueta com picos assimétricos (subida longa, queda
curta), 2–3 dominantes por camada com 1,6–2,2× a altura dos vizinhos;
cada montanha com **duas faces** — face voltada ao sol 12–18% mais
clara e quente, face oposta mais fria e escura — separadas por uma
aresta que desce do pico; véu atmosférico por camada (35/20/8%);
crista com luz quente fina só onde o sol bate. Montanha não precisa de
detalhe interno; precisa de aresta e de dois valores.

### 5.4 Farol e rocha
**Hoje**: ícone frontal — triângulo sobre retângulos, listras retas
horizontais que não abraçam o cilindro, lâmpada-círculo sem galeria,
sem porta nem janela, rocha como panqueca elíptica escura, feixe quase
invisível que não pousa em lugar nenhum.
**Perfeito** (400 px, centro x=268, base y=852):
- Torre **cônica**: largura 84 px na base → 58 px no topo, lados com
  leve curva; listras como **arcos** (curvatura seguindo o cilindro,
  flecha de 7 px no centro), 5 faixas alternadas creme/coral
  dessaturado; lado direito iluminado quente, esquerdo em sombra fria,
  com degradê ao redor da circunferência — é isso que faz cilindro.
- Galeria: plataforma elíptica (96×22 px) sob a lâmpada, com
  balaustrada de 9 montantes finos; lâmpada cilíndrica de vidro
  (52×58 px) com núcleo luminoso e reflexo vertical; telhado cônico
  (não triângulo) com beiral elíptico e para-raios fino.
- Porta em arco na base (30×52 px) virada levemente para a direita,
  2 janelinhas subindo em espiral, cada uma com luz quente dentro.
- Rocha facetada: polígono de 9–11 vértices com 3 planos de valor,
  espuma quebrada ao redor da linha d’água, sombra projetada na água
  para a esquerda.
- Feixe: cone de luz com degradê ao longo e nas bordas, ângulo baixo
  pousando no mar com poça elíptica de luz (340×34 px, razão da
  perspectiva), ocluído pela colina quando varre para a esquerda.
  No pôr do sol ele é fraco (alfa máx. 0,14) — presença, não holofote.

### 5.5 Mar e reflexo
**Hoje**: faixa azul com 5 linhas onduladas igualmente espaçadas e
traços-coeda de reflexo espalhados; sem margem, sem direção de onda.
**Perfeito**: superfície com perspectiva — linhas de onda com
espaçamento crescente para a câmera (24/34/48/68/94 px), amplitude
crescendo junto; **caminho de luz do sol** como coluna de brilhos
horizontais sob o disco, largura crescendo de 90 px no horizonte a
360 px perto da câmera, traços mais longos e espaçados perto, curtos e
densos longe, cor do sol com alfa variando; espuma só onde a água
encontra rocha e margem, em trechos quebrados; cor esfriando para a
câmera e esquentando perto do reflexo. Mar não é textura: é espelho
quebrado com direção.

### 5.6 Colina, grama, flores, vagalumes
**Hoje**: colina verde-escura lisa; grama como pente de traços
verticais iguais; flor como ponto colorido flutuando; vagalume como
ponto com halo sobre tudo.
**Perfeita**: colina com modelagem — topo pegando luz quente (faixa
suave ao longo da crista), encosta em sombra fria, manchas de variação
de verde em alfa baixo, caminho de terra clara do personagem até a
borda direita guiando o olho; grama em **tufos com lâminas afuniladas
e curvas**, cada lâmina nascendo larga (5 px) e terminando em ponta,
inclinada no vento, altura e espaçamento por perspectiva (perto:
54–72 px e espaçado; longe: 22–34 px e denso), dois tons com ponta
quente onde bate luz; flor com caule curvo, 5 pétalas mínimas e centro
— ou, em distância, ponto com caule visível, nunca ponto flutuando;
vagalume só na faixa da grama, atrás e ao redor do personagem, brilho
com núcleo de 2 px e halo de 12 px, piscada irregular de dois ritmos.

### 5.7 Pássaros e estrelas
**Hoje**: gaivotas de dois arcos idênticos cruzando o céu em fila;
estrelas uniformes.
**Perfeitos**: pássaro com corpo mínimo inclinado, asa com duas
articulações batendo assimétrico, bando de 5 em formação solta com
atrasos e tamanhos por distância (52→30 px), rota contra o vento sem
cruzar texto nem centro do sol; estrelas com tamanhos e brilhos
variados, alfa crescendo conforme o sol desce (já feito na v3 — manter),
nenhuma sobre o disco nem sobre nuvem.

### 5.8 Texto como objeto geométrico
- Bloco com margem-mestra x=112 e ajuste ótico por letra inicial.
- Entrelinha de 116 px para fonte de 104 px (1,12) — ok; acentos
  (til do NÃO, agudo do É) precisam de 18 px livres acima da caixa-alta,
  conferidos no desenho, não presumidos.
- Sombra do texto obedecendo à luz: deslocada para a esquerda e para
  baixo (−5,+6), marinho alfa 0,38, suave — já corrigido na v3, manter.
- Palavra apagada a 38% sobre céu movimentado: garantir contraste
  mínimo medido no frame (razão ≥ 2,2:1 contra o fundo local) ou
  escurecer localmente atrás do bloco com degradê sem borda.

---

## 6. Luz, sombra e materiais — o sistema que falta

Hoje cada objeto tem **um** valor de cor. Realismo ilustrado pede, para
cada material, no mínimo três: **luz, meio-tom e sombra**, mais dois
efeitos de contato. O sistema da cena:

- **Luz-chave**: sol baixo à direita, quente (`#FFC53D`→`#FF8C69`),
  ângulo de elevação visual ~14°. Tudo que olha para a direita e para
  cima recebe essa luz.
- **Preenchimento**: céu azul-violeta vindo da esquerda e de cima,
  frio e fraco — é ele que impede a sombra de virar preto.
- **Rebote**: verde da colina de baixo para cima no queixo, na parte
  inferior do cachecol e na barra da roupa, alfa 0,12.
- **Rim light**: borda fina e quente só nas silhuetas voltadas ao sol
  (ombro, cabelo, crista da montanha, topo da nuvem), com degradê —
  nunca listra de largura constante.
- **Oclusão de contato**: sombra curta e escura onde as coisas se
  tocam — sola no chão, queixo sobre pescoço, cachecol sobre tronco,
  braço sobre tronco, farol sobre rocha, tufo de grama na base.
  É o efeito que mais “cola” objeto no mundo por pixel investido.
- **Sombra projetada**: direção oposta ao sol, para a esquerda e
  levemente para a câmera (12° abaixo da horizontal na tela),
  comprimento estilizado de ~0,68× a altura do objeto, borda suave
  que abre com a distância, alfa 0,30 perto e 0 na ponta. Personagem:
  da sola (748,955) até (438,978). Farol: sombra na água para a
  esquerda da rocha. Sem sombra projetada visível, o sol baixo não
  convence — hoje ela existe no código e some no frame.
- **Materiais**: pele fosca com gradiente suave; tecido com dobra e
  sombra de dobra; cabelo com massa e brilho largo; pedra facetada
  fosca; água especular (brilho concentrado no caminho do sol);
  vidro da lâmpada com reflexo vertical; grama translúcida contra a
  luz (ponta quente). Textura entra como variação sutil de valor
  (alfa 0,04–0,08), nunca como ruído sobre tudo.

---

## 7. Erros restantes da v3, numerados para a v4

| # | Erro | Severidade | Correção (seção) |
|---|---|---|---|
| G01 | Cabeça-círculo sem crânio, mandíbula nem pescoço | Crítico | §4.2 |
| G02 | Sapato-elipse visto de cima com câmera na altura do peito | Crítico | §2, §4.2 |
| G03 | Farol-ícone: listra reta, sem galeria, porta ou volume | Crítico | §5.4 |
| G04 | Nuvem-bolha de fundo reto, massa única no canto direito | Crítico | §3.2, §5.1 |
| G05 | Sombra projetada invisível; contato fraco | Crítico | §6 |
| G06 | Um valor por objeto; rim virou listra amarela | Maior | §6 |
| G07 | Braço-tubo sem cotovelo; mão-bola com dedo colado | Maior | §4.2 |
| G08 | Tronco-trapézio sem ombro, cintura nem dobra | Maior | §4.2 |
| G09 | Montanha-duna sem face nem aresta; camada longe = névoa | Maior | §5.3 |
| G10 | Faixa de nuvem-elipse cruzando o sol como anel | Maior | §5.2 |
| G11 | Mar-faixa com linhas de pauta e reflexo-coeda | Maior | §5.5 |
| G12 | Grama-pente vertical igual em toda profundidade | Maior | §5.6 |
| G13 | Flor-ponto flutuando; vagalume sobre o corpo | Menor | §5.6 |
| G14 | Pássaro-gaivota idêntico em fila | Menor | §5.7 |
| G15 | Dedo a −13° quando o alvo pede −8° | Menor | §4.4 |
| G16 | Horizontal dura cachecol+braço em y≈624 | Menor | §3.2 |
| G17 | Tangências: cabeça×crista, cachecol×farol | Menor | §3.2 |
| G18 | Câmera não declarada; elipses sem razão comum | Maior | §2 |
| G19 | Cabelo-capacete com brilho-linha | Maior | §4.3 |
| G20 | Rosto vazio: sem orelha, nariz, queixo | Menor | §4.3 |

---

## 8. Roadmap de realismo (ordem de execução)

**R1 — Construção e perspectiva** (maior salto por esforço)
Declarar câmera/horizonte/razão de elipse; reconstruir personagem com
pescoço, articulações e sapato-cunha; farol cônico com listra em arco,
galeria e rocha facetada; montanha com duas faces e aresta.

**R2 — Volume e luz**
Três valores por material; oclusão de contato em todos os encontros;
sombra projetada visível do personagem e do farol; rim com degradê;
feixe pousando no mar com poça de luz.

**R3 — Natureza convincente**
Nuvem volumétrica com base dissolvida e três massas desequilibradas de
propósito; mar com caminho de luz e ondas em perspectiva; grama em
tufos afunilados por profundidade; flor com caule; pássaro com corpo.

**R4 — Atmosfera e acabamento**
Véu atmosférico por camada com fórmula única; nitidez/contorno por
profundidade; textura sutil por material; grão só no cenário; céu que
escurece com a descida do sol; conferência final nos testes abaixo.

## 9. Testes de perfeição (QA geométrico)

1. **Teste da silhueta**: cena toda em preto sobre branco — personagem,
   farol, sol e gesto precisam se ler só pela forma. Se a silhueta é
   boneco/ícone, nenhum detalhe interno salva.
2. **Teste do cinza**: frame sem cor — texto, rosto e gesto se separam
   do fundo só pelo valor; nenhum objeto de fundo com o maior contraste.
3. **Teste do espelho**: inverter horizontalmente — desequilíbrio de
   massa (nuvem), tangência e gesto errado aparecem na hora.
4. **Teste da régua**: conferir no código os ângulos da tabela §4.4 e o
   ângulo mão→alvo; sombra na direção oposta ao sol; elipses de chão
   todas com a mesma razão por profundidade.
5. **Teste do celular**: frame a 360 px — rosto, gesto e texto legíveis;
   se o detalhe novo some no celular, ele é enfeite e pode sair.
6. **Teste do congelar**: pausar em qualquer segundo — nenhum membro
   descolado, nenhum objeto flutuando, nenhuma tangência, contato com
   sombra em tudo que toca o chão.
7. **Teste do lugar**: a pergunta final — “alguém poderia estar ali?”
   Se a resposta é “é um cartaz bonito”, voltar ao R1.

## 10. Conclusão

A v3 acertou a **intenção** da cena; a v4 precisa acertar a
**construção**. O caminho do realismo aqui não é adicionar detalhe —
é trocar primitiva por geometria: círculo por crânio, tubo por braço
articulado, retângulo listrado por cilindro, bolha por nuvem com
volume, duna por montanha com faces, faixa por mar em perspectiva, e
um valor de cor por um sistema de luz com sombra que aparece. Com o
Caminho A (chibi construído direito), a cena mantém a identidade que
funciona no celular e ganha o que falta para parecer um lugar de
verdade: peso, volume, chão e luz coerentes do primeiro ao último
quadro.
