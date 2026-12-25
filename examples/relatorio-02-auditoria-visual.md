# Auditoria Visual Completa da V2 + Blueprint da Cena Perfeita

Análise detalhada de `video-complexo-rust-v2.mp4`: erros visuais, ângulos,
perspectiva, posicionamento, escala, luz, anatomia, atuação, sincronização,
movimento e acabamento. Ao final, o desenho exato de como a cena deveria
ficar — coordenadas, ângulos, tempos e regras — para servir de gabarito
na v3 e nos próximos vídeos.

Data: 2026-12-25. Código auditado:
`~/workspace/rust-anim-teste/src/bin/complexo2.rs`.

---

## 1. Método e material examinado

| Item | Valor |
|---|---|
| Arquivo | `video-complexo-rust-v2.mp4` |
| Formato | 1920×1080, 30 fps, 9,500 s, 285 quadros |
| Vídeo | H.264, ~3,88 Mb/s, 4.698.440 bytes |
| Áudio | AAC, voz 1 entra em 0,35 s, voz 2 entra em 4,75 s, fundo + loudnorm −14 LUFS |
| Frames examinados | 0,20 / 1,15 / 2,20 / 2,45 / 2,85 / 3,40 / 4,60 / 4,85 / 6,20 / 7,50 / 7,86 / 9,40 s |
| Crops examinados | personagem (8,6 s), farol (8,6 s), bloco de texto (1,3 s) |
| Conferência | coordenadas e tempos lidos do código-fonte, não estimados da imagem |

Escala de severidade usada no relatório:

- **Crítico** — quebra a ilusão ou a leitura da cena; o olho percebe mesmo sem saber nomear.
- **Maior** — defeito claro quando apontado; reduz a qualidade percebida.
- **Menor** — refinamento; só aparece em comparação ou em tela grande.
- **Regra** — não é defeito desta cena apenas; é norma para não repetir.

## 2. Veredito

A v2 corrigiu os defeitos grosseiros da v1 (halo em anéis, nuvem-elipse,
montanha-serra, personagem deslizando, fecho fantasma). O que resta é uma
camada mais profunda: **a cena ainda não tem um espaço único e coerente**.
Cada elemento está desenhado numa lógica própria — personagem frontal de
cartaz, farol frontal de ícone, colina em perfil, mar em faixa horizontal,
sol como semicírculo geométrico — e eles foram empilhados com bom gosto,
mas sem compartilhar câmera, chão, escala nem luz de forma rigorosa.

Em uma frase: **está bonito como ilustração plana; ainda não está
convincente como lugar**. A diferença entre os dois é exatamente o que
este relatório mede: ângulo de olhar que não chega ao sol, braço que
aponta acima do sol, pés que sobem e descem com a respiração, farol
menor que o personagem mas com o mesmo contraste de primeiro plano,
fundo deslizando atrás de um primeiro plano parado, e nuvens com fundo
reto cortando o texto.

Nota por dimensão, comparada à v1:

| Dimensão | V1 | V2 | O que ainda segura a nota |
|---|---|---|---|
| Composição | 7,0 | 7,5 | Farol colado na borda; três focos competindo |
| Perspectiva/espaço | — | 5,5 | Sem câmera única; escalas relativas incoerentes |
| Luz e atmosfera | 7,5 | 8,0 | Feixe atravessa montanha; sombra do personagem invisível |
| Cenário | 6,0 | 7,0 | Nuvem de fundo reto; montanha virou duna; grama no mar |
| Personagem | 6,5 | 7,0 | Anatomia de boneco; olhar e braço não miram o sol |
| Atuação/movimento | 6,0 | 6,5 | Respiração move os pés; braço congelado por 6 s |
| Tipografia | 8,0 | 8,5 | Nuvem atrás do texto; margens óticas inconsistentes |
| Sincronização | 8,0 | 8,0 | Reação 0,36 s atrasada; gesto sem palavra que o chame |
| Áudio | 7,0 | 8,5 | Sem ducking real; respiro ainda longo |
| **Geral** | **6,8** | **7,4** | Falta coerência espacial, não elemento novo |

---

## 3. Erros de posicionamento e composição

### E01 · Farol colado na borda esquerda e sem chão (Crítico)
O centro do farol está em x=175 (9,1% da largura), a torre ocupa
aproximadamente x=137–213 e a base termina em y=792, **flutuando sobre o
mar**, com grama desenhada na frente da base. Não há pedra, ilha, píer
nem sombra de contato. O olho lê “ícone colado”, não “farol na costa”.
Correção no blueprint: centro em x=250, base em y=838 sobre rocha escura
que entra no mar, com espuma e reflexo alinhados sob a rocha.

### E02 · Três focos competindo no mesmo peso (Maior)
Texto (canto superior esquerdo), personagem (x=690) e sol (x=1330) têm
pesos parecidos, e o farol vermelho/branco entra como quarto foco pelo
contraste. A leitura ideal é uma fila: texto → personagem → sol, com o
farol como apoio silencioso. Hoje o farol tem o maior contraste
local da cena (branco puro contra marinho) e rouba o primeiro olhar.
Correção: dessaturar e escurecer o farol em ~18% (ele está longe),
reduzir o branco para `#E8DCC8`, e deixar o coral vivo só no cachecol e
no sapato do personagem — o acento pertence ao protagonista.

### E03 · Personagem no “quase centro” sem decisão (Menor)
Centro do personagem em x=690 = 35,9% da largura. Não é o terço (33,3%,
x=640) nem o centro (50%). Funciona porque o sol equilibra à direita,
mas a margem esquerda até o farol (x≈213→690) fica vazia e a direita
(personagem→sol) cheia. No blueprint ele vai para x=735 com o farol
recuado para x=250: o vão esquerdo vira respiro intencional e o olhar
dele tem espaço para viajar até o sol.

### E04 · Vazio morto entre o fecho e a cabeça (Menor)
Na segunda frase, o rótulo termina em y≈196 e o fecho “É O LUGAR.”
ocupa y≈240–360; a cabeça do personagem começa em y≈470. Sobram ~110 px
de céu vazio entre texto e personagem, enquanto na primeira frase o
bloco desce até y=415 e quase toca a cabeça. As duas frases ocupam
alturas diferentes e a cena “respira” de forma desigual. Correção:
ancorar as duas frases pela mesma linha de base inferior (y=415) —
rótulo em y=250, fecho com baseline em 415 — para o bloco de texto ter
sempre a mesma caixa.

### E05 · Margens óticas do texto inconsistentes (Menor)
Primeira frase começa em x=110, rótulo em x=112, fecho em x=104, barra
de progresso em x=96. Quatro alinhamentos esquerdos diferentes, nenhum
deliberado. Com fonte itálica, o alinhamento deve ser **ótico**: a
haste da primeira letra alinhada, não a caixa do glifo. Regra: uma única
margem-mestra (x=112) e ajuste ótico de −4 a +6 px por linha conforme a
letra inicial (É pede −6, E pede 0, O pede +4).

### E06 · Barra de progresso compete com a cena (Menor)
Barra de 1728×12 px em y=1026, gradiente coral→amarelo→turquesa, é o
elemento mais saturado da parte inferior e corta a colina com uma reta
perfeita. Para vídeo filosófico ela não acrescenta nada e denuncia
“template”. Correção: remover, ou reduzir para 4 px de altura, alfa
0,55, só turquesa, encostada na borda inferior (y=1072). Em Shorts/
Reels ela ainda colidiria com a interface da plataforma.

### E07 · Nuvens cruzando a caixa do texto (Maior)
Nos frames de 1,15 s e 4,85 s há nuvem atrás de “NÃO ESTIVESSE” e do
rótulo, reduzindo o contraste justamente das palavras apagadas. A regra
da caixa reservada foi aplicada aos props, mas não às nuvens nem aos
pássaros — há pássaro sobre o til do “NÃO”. Correção: zona de exclusão
x=80–1020, y=60–460 para nuvem, pássaro, estrela cadente e feixe;
elementos de céu nascem fora dela ou passam atrás com alfa ≤0,10.

---

## 4. Erros de perspectiva, escala e espaço

### E08 · Não existe uma câmera única (Crítico)
A cena mistura quatro projeções: personagem frontal ortográfico (como
cartaz), farol frontal ortográfico (como ícone), colina em perfil
(como corte lateral) e mar em faixa com horizonte reto. Nenhum ponto de
fuga, nenhuma linha de chão convergindo. É o defeito-mãe: quase todos
os outros nascem dele. A correção não é virar 3D — é declarar a câmera
e obedecer: **câmera na altura dos olhos do personagem, horizonte em
y=700 (64,8%), personagem em 3/4 leve virado para a direita, farol em
3/4 leve, colina como plano de chão com borda curva em perspectiva**.
Detalhe completo no blueprint (§12).

### E09 · Escala personagem × farol incoerente (Crítico)
Personagem: topo da cabeça y≈470, sola y≈980 → **510 px de altura**.
Farol: telhado y≈444, base y=792 → **348 px**, com a base 188 px acima
da sola do personagem. Se a base está mais alta na tela, o farol está
mais longe; estando mais longe e mesmo assim com 68% da altura do
personagem, ele seria um farol de ~2,5× a altura de uma pessoa —
um farol de jardim. E o personagem, com a cabeça **abaixo** do telhado
do farol, lê como gigante ao lado dele. Correção: ou o farol cresce
para 430–470 px com base em y=838 (longe, mas alto de verdade), ou vira
silhueta distante pequena e azulada. Meio-termo é o erro.

### E10 · Contraste não obedece à distância (Maior)
O farol, que está longe, tem contorno de 5 px, branco puro e vermelho
saturado — o mesmo tratamento do personagem em primeiro plano.
Perspectiva atmosférica exige: longe = menos contraste, cor puxada para
o azul do céu, contorno mais fino ou nenhum. Hoje só as montanhas
obedecem. Regra: cada camada tem um “véu atmosférico” — camada do
farol/montanha média recebe 22% da cor do céu sobre ela; primeiro plano,
0%.

### E11 · Horizonte múltiplo e confuso (Maior)
Há pelo menos quatro “horizontes” empilhados: crista da montanha clara
(y≈470–585), crista da média (y≈560–665), crista da escura (y≈640–745)
e linha do mar (y≈778), mais a borda da colina. A montanha clara, por
ser lavanda quase branca, lê como **neve ou nuvem baixa**, não como
montanha distante. Correção: escurecer a camada longe para `#5E5490`
(hoje `#7A6FB0`), baixar o contraste entre camadas e fazer a linha do
mar (y=700 no blueprint) ser o único horizonte “oficial”, com as
montanhas nascendo atrás dele.

### E12 · Montanha virou duna (Maior)
Ao suavizar a serra da v1, os picos viraram ondulações de duna: cristas
paralelas, vales rasos, nenhuma face de encosta. Montanha de verdade
tem assimetria: subida longa de um lado, queda curta do outro, e 2–3
picos dominantes por camada. Correção: gerar pontos com larguras
180–520 px (já é assim), mas com **pico deslocado** — o ponto alto fica
a 30% ou 70% da largura do vão, não no meio — e altura dos dominantes
1,6–2,2× a dos vizinhos.

### E13 · Grama plantada no mar (Crítico)
À esquerda, tufos de grama e flores aparecem **sobre a água**, na frente
do farol. Causa: a posição da grama é calculada por fórmula própria
(`gy = 856 + (gx/1500)^1,6 × 150 + ruído`), que não segue a curva real
da colina; onde a colina ainda não chegou, a grama nasce no mar.
Correção: amostrar a própria curva da colina — para cada x, o y do topo
da colina vem da mesma função Bézier que desenha a colina, e a grama
nasce entre esse topo e 90 px abaixo dele. Elemento de chão nunca usa
fórmula independente do chão.

### E14 · Grama sem perspectiva (Menor)
Todos os tufos têm altura parecida (30–60 px) estejam perto ou longe,
e o verde é saturado demais para o entardecer — lê como grama de
meio-dia colada numa cena de pôr do sol. Correção: altura do tufo
proporcional à profundidade (perto da borda inferior 54–72 px, perto da
crista 22–34 px), cor puxada para o azul-verde escuro (`#1E5C3F` /
`#2A7350`) com ponta quente só nos tufos que pegam luz do sol.

### E15 · Mar sem margem (Maior)
A colina corta o mar com uma curva limpa, sem linha de espuma, areia
molhada ou pedra — dois planos de cor se encostando. E as linhas de
onda são 5 retas onduladas igualmente espaçadas (52 px), como pauta de
caderno. Correção: faixa de espuma seguindo a borda da colina (traço
branco alfa 0,35, espessura variando 3–9 px, quebrado em trechos),
ondas com espaçamento crescente em direção ao espectador
(28 / 40 / 56 / 76 px — perspectiva), e brilho do reflexo concentrado
na coluna sob o sol, não espalhado pela faixa inteira.

### E16 · Reflexos desalinhados da fonte (Menor)
O reflexo do sol existe, mas os brilhos também aparecem à esquerda,
longe da coluna sob o disco; o reflexo do farol cai onde a grama
flutuante está. Regra: reflexo mora na vertical da fonte, com
espalhamento horizontal que cresce com a distância da linha d’água
(±40 px no topo do reflexo, ±190 px embaixo), e some onde outro plano
(colina) o cobre — oclusão vale para reflexo também.

---

## 5. Erros de ângulo e direção

### E17 · O braço aponta acima do sol (Crítico)
Conta exata com as coordenadas do código: ombro em (754, 678), mão
assentada em (904, 572). O vetor do braço é (150, −106), ângulo de
**−35,3°**. Prolongando essa linha até o x do centro do sol (1330), ela
passa em y≈271 — perto da **borda superior** do disco (topo em y≈253
naquele instante), não do centro (y≈520). Ou seja: o personagem aponta
para o céu acima do sol, não para o sol. Correção no blueprint: com
ombro em (800, 675) e centro do sol em (1370, 545), o ângulo certo é
**−12,8°** e a mão fica em (1024, 624). Regra geral: gesto de apontar se
calcula do ombro ao alvo; nunca se escolhe “um ângulo bonito” solto.

### E18 · O olhar não chega ao sol (Crítico)
A pupila desloca só +5,5 px em x e −3 px em y, com a cabeça totalmente
frontal. Em tela, lê como “olhando para a câmera, levemente de lado”.
Para olhar um objeto a 640 px de distância e 30 px acima da linha dos
olhos, o desenho precisa de três sinais somados: pupila no canto do
olho (+8 px, −2 px), **cabeça virada 10–14°** para a direita (rosto em
3/4: olho direito 12% mais estreito, bochecha direita menor, cabelo
deslocado) e queixo levemente erguido. Só pupila não resolve — é o erro
clássico de “olho de boneco”.

### E19 · Cachecol contra o vento errado (Maior)
O cachecol voa horizontal para a esquerda, rígido como tábua, enquanto
nuvens derivam para a direita, pássaros voam para a direita e a grama
balança sem direção dominante. Se o vento sopra da direita (empurrando
cachecol para a esquerda), nuvem deveria ir para a esquerda também.
Correção: declarar o vento da cena — **vento vindo do mar, da direita
para a esquerda, força média** — e obedecer em tudo: cachecol ondula
para a esquerda com queda de ~18° na ponta, nuvens derivam devagar
para a esquerda, grama inclina 6–10° para a esquerda no repouso,
pássaros voam para a direita **contra** o vento (é o que pássaro faz)
com batida mais forte. Um vento, quatro consequências coerentes.

### E20 · Feixe do farol atravessa a montanha (Maior)
O feixe sai da lâmpada (183, 510) e varre para a direita em ângulo de
−11° a +17°, passando **através** das montanhas e atrás do personagem,
sem iluminar nada: não há poça de luz no mar, nem brilho onde ele bate.
Luz que atravessa sólido e não pousa em superfície lê como faixa
translúcida, não como feixe. Correção: feixe curto e baixo, mirando o
mar à frente do farol (ângulo +8° a +20°, sempre para baixo), com elipse
de luz no ponto onde toca a água, e oclusão pela colina quando varre
para a esquerda. Se a cena é de pôr do sol, o farol ainda nem deveria
estar aceso forte — feixe fraco, quase decorativo, alfa máximo 0,12.

### E21 · Sombra do personagem invisível e direção duvidosa (Maior)
A sombra longa para a esquerda existe no código (degradê de alfa 0,34 a
0), mas sobre a colina verde-escura ela some; nos frames não se vê
sombra nenhuma e o personagem flutua sobre a grama. Com o sol baixo à
direita, a sombra deveria ser longa, visível e **quente na borda**
(luz ambiente). Correção: sombra em duas partes — contato escuro e
curto sob as solas (alfa 0,45, sempre visível) + projeção longa para a
esquerda com alfa 0,28 e borda suave, desenhada sobre a colina mas
**embaixo** da grama da frente. E ela precisa acompanhar o corpo:
quando ele respira ou se mexe, a sombra de contato não sai do lugar.

### E22 · Sol como semicírculo geométrico perfeito (Maior)
O disco é um círculo cortado por uma linha de montanha, com a metade de
baixo escondida desde o primeiro frame. Não há achatamento atmosférico,
não há brilho mais forte perto da linha do horizonte, e a descida é
linear: 95 px em 9,5 s, velocidade constante. Sol de verdade perto do
horizonte achata (escala vertical 0,92), avermelha e acelera
visualmente. Correção: disco com escala Y de 0,94, degradê mais quente
na base (`#FF7B33` → `#E85D3D` no fim), descida com ease-in leve
(devagar no começo, um pouco mais rápida no fim) e o centro terminando
**na** linha do mar (y=700), não atrás da montanha.

### E23 · Anel do retrato lê como contorno do sol (Menor)
Em 1,15 s o anel coral pulsa ao redor do disco, mas como a metade de
baixo está escondida atrás da montanha, só aparece o arco de cima —
parece que o sol ganhou um contorno vermelho, não que algo pulsou.
Correção: retrato da palavra “tempo” deveria ser um anel completo
**na frente** das montanhas (ele é gráfico, não físico) ou outro sinal:
raios curtos saindo do disco, ou o disco inteiro dando um pulso de
escala 1,00→1,04→1,00. Gráfico de ênfase não sofre oclusão de cenário.

---

## 6. Erros de anatomia e desenho do personagem

### E24 · Respiração move os pés (Crítico)
O `py` do personagem recebe `respira = sin(t×1,6) × 4`, e **tudo** é
desenhado a partir de `py` — cabeça, tronco, pernas e sapatos. Resultado:
o corpo inteiro sobe e desce 8 px, os pés descolam e afundam na grama,
e a sombra (fixa) não acompanha. Respiração certa: pés e quadril fixos,
tronco escala vertical 1,00–1,03 a partir da cintura, ombros sobem
3–5 px, cabeça sobe 2–3 px com atraso. Quem respira é o peito, não o
chão.

### E25 · Boneco frontal simétrico, sem peso (Maior)
Pernas paralelas, pés na mesma linha, braço esquerdo reto ao lado do
corpo, tronco simétrico: o personagem está em “posição de referência”,
como modelo 3D antes da animação. Corpo vivo tem peso: quadril
deslocado 8–12 px para o lado da perna de apoio, ombros inclinados
2–3° no sentido contrário, um pé 14–20 px à frente do outro, joelho da
perna livre levemente dobrado. Sem isso, qualquer expressão facial
parece máscara colada num poste.

### E26 · Braço-tubo sem cotovelo nem mão (Maior)
O braço levantado é um tubo curvo único terminado numa bola. Não há
ombro (a junta some dentro do tronco), cotovelo nem dedo indicador —
justamente no gesto de apontar, onde a mão é a estrela. Correção:
ombro marcado por leve volume, cotovelo com dobra de 12–18° mesmo
apontando, mão com polegar e indicador sugeridos (duas formas simples),
e a manga terminando antes do pulso com punho de pele visível.

### E27 · Cabelo-capacete com faixa ciano (Maior)
O cabelo é uma calota preta lisa com um arco ciano no topo que lê como
**faixa de cabeça ou touca de natação**, não como brilho de cabelo.
Faltam mechas na testa, costeletas, nuca e qualquer quebra de silhueta.
Correção: silhueta com 3–4 pontas de mecha na frente, franja assimétrica
caindo para o lado contrário ao olhar, brilho como forma larga e suave
(alfa 0,25, cor `#3D5A80`), nunca linha fina saturada.

### E28 · Rosto vazio no centro (Menor)
Sem nariz (ok no estilo), mas também sem orelhas, sem linha de queixo e
com a boca pequena e centralizada: o rosto tem um vazio no meio e os
olhos flutuam. Correção mínima: orelha simples do lado visível, nariz
sugerido por traço curto de 10 px só na fase de 3/4, boca 20% maior e
deslocada 4 px para o lado do olhar, bochecha quente dos dois lados
com intensidades diferentes (direita forte, esquerda fraca).

### E29 · Cachecol-coleira e ponta quadrada (Menor)
A gola do cachecol é um anel perfeito ao redor do pescoço (que não
existe) e a ponta que voa termina reta, como fita cortada. Correção:
gola com volume assimétrico (mais alta atrás, nó na frente-direita),
ponta com corte em V ou franja de 3 tiras, e a parte que voa saindo do
nó — não do meio das costas.

### E30 · Tronco-retângulo sem cintura nem ombro (Menor)
Mesmo estreitado na v2, o tronco é um trapézio de lados retos, sem
ombro arredondado, sem dobra de tecido, sem barra. Correção: ombro com
curva de raio ~26 px, cintura leve a 62% da altura do tronco, barra
inferior com leve onda, 2 dobras curtas do lado do braço levantado
(tecido puxado pelo gesto) e luz quente concentrada na borda direita
(rim light de 6–10 px), não degradê uniforme pelo tronco inteiro.

---

## 7. Erros de atuação e movimento

### E31 · Braço congelado no ar por 6,3 segundos (Crítico)
Depois de assentar em 3,2 s, o braço fica apontando, imóvel, até o fim
(só o balanço da respiração, que move o corpo inteiro). Ninguém segura
um apontar por 6 segundos. Correção de atuação: apontar dura o tempo da
descoberta (2,85–4,2 s), depois o braço **desce devagar** durante
“O agora não é espera” e termina aberto, palma para cima, gesto de
“é aqui” no fecho — o gesto conta a frase: aponta o longe → abre para
o perto. Mão parada no ar é o sinal mais forte de animação mecânica.

### E32 · Gesto sem palavra que o chame (Maior)
A antecipação do braço começa em 2,2 s, no meio de “estivesse”
(2,11 s), sem relação com o texto. Gesto bom nasce de uma palavra:
aqui, o apontar deveria nascer em **“passando?”** (3,04 s) — ele aponta
o tempo/sol justamente quando pergunta se o tempo está passando — ou em
“tempo” (1,15 s). Do jeito atual, o movimento compete com a leitura da
palavra-chave em vez de sublinhá-la.

### E33 · Reação de espanto atrasada 0,36 s (Maior)
“Passando?” é falado em 3,04 s; o espanto só aparece depois da piscada
de 3,32–3,48 s, ou seja, a cara muda ~0,4 s depois da palavra que a
provoca. Reação humana a uma ideia leva 0,12–0,25 s. Correção: piscada
em 3,14–3,30 s, espanto visível em 3,30 s. E a piscada em si dura
0,16 s (5 quadros) — está no limite; piscada natural dura 0,10–0,15 s
(3–4 quadros a 30 fps), com fechamento mais rápido que a abertura.

### E34 · Olhos fechados durante a palavra final (Menor)
A fase serena começa em 7,9 s, logo depois de “LUGAR.” (7,86 s), e fica
de olhos fechados até o fim (1,6 s). Fechar os olhos **no** fecho é
bonito; ficar fechado por 1,6 s com o braço no ar lê como “dormiu”.
Correção: olhos semicerrados (abertura de 40%) olhando o sol, piscada
lenta única em 8,6 s, e o braço descendo para o gesto aberto (E31)
preenche o tempo final com intenção.

### E35 · Fundo desliza, primeiro plano parado (Maior)
As montanhas têm parallax (5 / 12 / 24 px/s) mas personagem, farol,
colina e texto estão fixos. Parallax sem movimento de câmera lê como
**esteira**: o mundo anda atrás de um boneco parado. Ou a câmera se move
(e tudo se move junto, cada camada na sua velocidade, incluindo
personagem e colina em 1,0×), ou nada se move e só os elementos vivos
animam. Correção no blueprint: câmera com zoom lento real
(1,00→1,045 em 9,5 s) aplicado a todas as camadas com fatores por
profundidade, e parallax lateral removido.

### E36 · Velocidades constantes em tudo que é natureza (Menor)
Sol desce linear, nuvens derivam linear, pássaros cruzam linear,
vagalumes orbitam em seno perfeito. Natureza tem variação: nuvem
acelera e freia com rajada, pássaro sobe e desce em arco, vagalume
pisca em padrão irregular e muda de direção com curva. Correção:
somar duas frequências em cada ciclo vivo e variar amplitude ±30% por
elemento; nada na natureza é metrônomo.

### E37 · Pássaros como “gaivotas de desenho” sobre o texto (Menor)
Os pássaros são dois arcos simétricos batendo em sincronia, cruzando
inclusive a caixa do texto e o disco do sol. Correção: corpo mínimo
(elipse inclinada) + asas assimétricas, bando em formação solta com
atrasos individuais, rota que evita texto e centro do sol, tamanho
diminuindo com a distância. Pássaro é tempero, não evento.

---

## 8. Erros de sincronização fina

### E38 · Tempos de palavra são estimativa, não medição (Maior)
Os tempos usados (E 0,40 · SE 0,62 · O 0,93 · TEMPO 1,15 · NÃO 1,72 ·
ESTIVESSE 2,11 · PASSANDO 3,04; segunda frase idem deslocada) vieram de
distribuir palavras por peso de letras dentro dos trechos de fala
detectados por silêncio. É uma boa estimativa, mas palavra curta
(“E”, “O”, “É”) pode estar 60–120 ms fora do ataque real da voz — e é
justamente a palavra curta que o olho percebe acendendo cedo ou tarde.
Correção definitiva: alinhamento forçado (WhisperX / MFA) ou ajuste
manual ouvido quadro a quadro nas 12 palavras. Tolerância-alvo:
**acendimento dentro de ±40 ms do ataque da sílaba** (1 quadro a 30 fps
é 33 ms; mirar o quadro do ataque ou o seguinte, nunca o anterior —
acender antes da voz é o erro que mais se percebe).

### E39 · Retrato dura demais e não tem saída (Menor)
O anel de “tempo” vive de 1,15 a 2,20 s (1,05 s), atravessando “não”
(1,72 s). Retrato deve viver o tempo da palavra e sair antes da próxima
palavra de conteúdo: entrada em 0,12 s, vida de 0,45–0,65 s, saída em
0,25 s. E cada palavra de conteúdo pede o seu retrato: “passando?”
merecia um — por exemplo, as nuvens acelerando ou um relógio de areia
mínimo no céu — em vez de só o anel inicial.

### E40 · Estrela cadente compete com a virada (Menor)
Ela cruza de 4,25 a 5,05 s, exatamente sobre a troca de frase e o
início da segunda voz (4,75 s). Evento bonito no momento errado vira
distração da virada. Correção: estrela cadente no respiro **depois** do
fecho (8,9–9,4 s), como pontuação final, ou removida. Virada de frase
pede silêncio visual, não espetáculo.

### E41 · Primeira frase some devagar demais (Menor)
A voz 1 termina ~4,06 s; o texto só começa a apagar em 4,35 s e some
em 4,85 s, enquanto o rótulo já entra em 4,45 s. Por 0,4 s as duas
frases coexistem em fantasmas sobrepostos. Correção: apagar a frase 1
em 4,15–4,45 s (rápido, para cima, como quem vira a página) e só então
entrar o rótulo. Transição de texto é corte com direção, não crossfade
longo.

### E42 · Áudio sem ducking e respiro ainda longo (Menor)
O fundo foi baixado para 0,22 fixo, mas não abaixa durante a voz
(ducking) nem sobe no respiro; e o respiro entre vozes ficou em
~0,69 s de fundo quase sozinho. Correção: automação do fundo
(−6 dB sob a voz, volta no respiro), um som ambiente sutil de mar/vento
preenchendo o respiro a −24 dB, e respiro total de 0,55 s.

---

## 9. Erros de cor, luz e acabamento

### E43 · Branco puro e vermelho puro no farol (Maior)
As faixas do farol usam branco quase puro e coral saturado, os valores
mais extremos da cena, num objeto que deveria ser coadjuvante distante.
Na paleta do schema, extremo claro é papel `#FFF3D6` e nenhum objeto de
fundo pode ter o maior contraste da tela. Correção: faixas em
`#E8DCC8` e `#D96A5F`, véu atmosférico de 22% por cima (E10).

### E44 · Turquesa do tronco briga com o turquesa do mar (Menor)
Tronco `#00A6A6`–`#3ED6C5` sobre mar `#2A6F97`–`#1D4E6B`: mesma família
de cor, separação só por valor. Funciona, mas o personagem “pertence”
ao mar. Correção: esquentar o tronco para o lado verde-azulado com luz
dourada na borda (rim) e esfriar o mar um passo para o azul-marinho;
ou trocar o tronco para violeta do schema e deixar o turquesa só para
a palavra “TEMPO”. Decisão de identidade: manter turquesa, esfriar o mar.

### E45 · Nuvem de fundo reto e borda de bolha (Maior)
Mesmo em sprite, a nuvem tem a base reta (a elipse coral inferior cria
uma linha de corte) e o contorno mostra os arcos dos círculos que a
formam — lê como “nuvem de emoji”. Nuvem de entardecer de verdade:
topo fofo e irregular, base mais plana **mas** com degradê de cor
(rosa embaixo, violeta em cima), borda dissolvida. Correção: sprite com
degradê vertical interno, blur de borda de 6–10 px, base sem linha —
a cor some em alfa antes de a forma terminar.

### E46 · Estrelas visíveis demais para o horário (Menor)
Com o sol ainda alto no disco, já há 130 estrelas cintilando forte no
topo. No entardecer real, estrela aparece quando o sol já desceu.
Correção: alfa das estrelas cresce com o tempo da cena (0,25 no início
→ 0,9 no fim), amarrando o céu à descida do sol — o tempo da cena vira
visível no céu, que é justamente o tema do vídeo.

### E47 · Vagalume sobre o tronco e sobre o mar (Menor)
Alguns vagalumes passam na frente do tronco e sobre a água, lendo como
poeira no sensor. Vagalume mora na grama e na borda da colina, atrás e
ao redor do personagem, nunca sobre o corpo dele. Correção: zona dos
vagalumes restrita à faixa da colina (y entre crista e 120 px abaixo),
com oclusão pelo personagem (desenhar metade atrás, metade na frente,
nenhum sobre o tronco).

### E48 · Grão uniforme sobre tudo, inclusive texto (Menor)
O ruído do FFmpeg (`noise=alls=3`) é aplicado depois de tudo, então o
texto também granula e perde a nitidez que o separa do cenário.
Correção: grão só no cenário (aplicar antes de desenhar texto e
personagem, ou máscara), intensidade menor (alls=2) e tamanho de grão
de 1 px. Grão cola camadas; não deve sujar a tipografia.

---

## 10. O que está certo e não deve regredir

1. Texto como legenda, palavra acendendo com a voz, sem duplicação.
2. Fecho que só aparece quando a voz chama.
3. Identidade do personagem constante e reconhecível.
4. Piscada escondendo troca de expressão; arco de expressão em 4 fases.
5. Halo radial, feixe com degradê, vinheta suave — sem degrau de alfa.
6. Montanha com forma fixa (sem piscar no parallax).
7. Áudio normalizado, fundo abaixo da voz.
8. Pipeline Rust → pipe → FFmpeg, cena descrita no código com tempos
   nomeados.

---

## 11. Regras consolidadas (para esta e as próximas cenas)

### 11.1 Espaço e câmera
- Declarar a câmera antes de desenhar: altura, horizonte (y), direção
  do olhar. Tudo na cena obedece a essa câmera.
- Um horizonte oficial. Camadas de fundo nascem atrás dele.
- Escala relativa se calcula: objeto longe é menor **e** menos
  contrastado **e** mais azulado. As três coisas juntas, sempre.
- Elemento de chão nasce da curva do chão, nunca de fórmula própria.
- Caixa do texto é zona de exclusão para prop, nuvem, pássaro, feixe e
  partícula.

### 11.2 Ângulo e direção
- Gesto de apontar: ângulo calculado do ombro ao alvo, conferido com a
  conta, não no olho.
- Olhar = pupila no canto + cabeça virada 10–14° + queixo. Só pupila
  não olha para nada.
- Um vento por cena, declarado, obedecido por cachecol, nuvem, grama,
  fumaça e roupa. Pássaro pode ir contra, com esforço visível.
- Uma luz por cena: direção, altura e cor declaradas. Sombra de contato
  sempre visível; projeção para o lado contrário da luz; rim light na
  borda voltada para a luz.
- Feixe de luz pousa em superfície ou não existe. Luz não atravessa
  montanha.

### 11.3 Personagem
- Pés e quadril são a âncora: respiração mexe peito e ombro, nunca a sola.
- Peso corporal sempre: quadril deslocado, ombros contra-inclinados,
  um pé à frente. Posição de referência é proibida em cena final.
- Mão que aponta tem dedo; braço tem cotovelo; cabelo tem mecha.
- Gesto nasce de uma palavra e morre quando a frase muda. Nenhum gesto
  segurado por mais de ~2,5 s sem evolução.
- Reação facial 0,12–0,25 s depois da palavra que a provoca, troca
  escondida em piscada de 3–4 quadros.

### 11.4 Movimento e sincronia
- Palavra acende dentro de ±40 ms do ataque da voz, nunca antes.
  Tempos medidos por alinhamento, não estimados por peso de letra.
- Retrato entra com a palavra, vive 0,45–0,65 s, sai antes da próxima
  palavra de conteúdo. Gráfico de ênfase não sofre oclusão do cenário.
- Parallax só com câmera se movendo — e aí tudo se move, cada camada
  na sua velocidade. Fundo deslizando atrás de frente parada é proibido.
- Ciclo vivo = duas frequências somadas + variação por elemento.
  Metrônomo é proibido na natureza.
- Transição de frase é corte com direção (sobe e some), não crossfade
  de fantasmas sobrepostos.

### 11.5 Cor e acabamento
- Nenhum objeto de fundo pode ter o maior contraste da tela. Extremo
  claro é papel, extremo escuro é tinta marinho.
- Véu atmosférico por camada: longe 22–35% da cor do céu, médio
  10–18%, frente 0%.
- Grão só no cenário, nunca sobre texto.
- Céu conta o tempo: estrela, cor e luz mudam com a descida do sol.

---

## 12. Blueprint da cena perfeita (gabarito da v3)

A mesma cena, redesenhada com espaço coerente. Coordenadas em
1920×1080, origem no canto superior esquerdo.

### 12.1 Câmera e espaço
- Câmera na altura dos olhos do personagem, olhando levemente para
  baixo (3°). **Horizonte oficial em y=700** (64,8% da altura).
- Mar de y=700 até a borda da colina; colina é o plano de chão em
  primeiro plano, crista curva passando por (0, 880) → (735, 838) →
  (1300, 905) → (1920, 985), com faixa de espuma na borda onde encontra
  o mar, do lado direito.
- Vento: **do mar para a terra, direita → esquerda, força média**.
- Luz: sol baixo à direita, centro final em (1370, 700), cor quente;
  sombras projetadas para a esquerda e levemente para a câmera.

### 12.2 Mapa de posicionamento

```
y=0    ┌──────────────────────────────────────────────────┐
       │ TEXTO (caixa x112–1010, y84–430)      nuvens     │
       │ E SE O TEMPO                          (fora da   │
       │ NÃO ESTIVESSE                          caixa)    │
       │ PASSANDO?                              ╭─────╮   │
y=430  │                                    ╭───┤ SOL ├───╮│
       │  farol                             │   ╰─────╯   ││
       │  x=250                             montanhas     │
y=560  │  telhado y=448        cabeça       (atrás do    │
       │                       x=735 y≈500   horizonte)   │
y=700  ├─ ─ ─ ─ ─ ─ ─ HORIZONTE / LINHA DO MAR ─ ─ ─ ─ ─ ┤
       │  rocha+base y=838    tronco        reflexo do   │
       │  mar                 pernas         sol em       │
y=838  │        colina (crista)  sola y=955  coluna x≈1370│
       │   grama da crista   sombra → esquerda            │
y=1080 └──────────────────────────────────────────────────┘
```

| Elemento | Posição exata | Tamanho | Observação |
|---|---|---|---|
| Caixa de texto | x=112–1010, y=84–430 | — | Zona de exclusão total |
| Frase 1, linhas | baselines 196 / 312 / 428 | 104 px | Margem-mestra x=112, ajuste ótico por letra |
| Rótulo frase 2 | baseline 252 | 52 px | Mesma caixa, ancorada embaixo |
| Fecho frase 2 | baseline 428 | 168 px | Mesma linha inferior da frase 1 |
| Sol | centro (1370, 545→700) | raio 240, escala Y 0,94 | Termina tocando o horizonte |
| Farol | centro x=250, telhado y=448, base y=838 | 390 px de altura | Sobre rocha; véu atmosférico 22% |
| Personagem | centro x=735, sola y=955, topo da cabeça y≈462 | 493 px | 3/4 leve para a direita |
| Ombro direito | (800, 675) | — | Origem do gesto de apontar |
| Mão apontando | (1024, 624) | — | Ângulo −12,8°, mirando o centro do sol |
| Sombra | da sola para x≈430, y≈972 | ~310 px | Contato escuro + projeção suave |
| Reflexo do sol | coluna x=1370±(40→190), y=705–1010 | — | Ocluído pela colina onde ela cobre |
| Nuvens | 4, y=60–300, fora da caixa de texto | 380–640 px de largura | Derivam para a esquerda, 6–11 px/s |
| Pássaros | rota y=240–380, x cruzando fora do texto | 34–52 px | Contra o vento, formação solta |
| Vagalumes | faixa da colina, y=830–980 | 2–4 px | Nenhum sobre o personagem |
| Barra de progresso | removida | — | Ou 4 px, alfa 0,55, y=1072 |

### 12.3 Personagem no blueprint
- Proporções: cabeça 180 px de diâmetro (36% da altura — estilo atual
  mantido), tronco 190 px, pernas 150 px, sapato 92×34 px.
- Peso: quadril deslocado 10 px para a esquerda (perna de apoio),
  ombros inclinados 2,5° para a direita, pé direito 18 px à frente e
  6 px mais baixo na tela (perspectiva), joelho esquerdo com dobra de 8°.
- Cabeça virada 12° para a direita a partir de 2,2 s (olho direito 12%
  mais estreito), pupilas +8/−2 px, queixo erguido 3°.
- Cabelo com 4 mechas na testa caindo para a esquerda, brilho largo
  alfa 0,25 `#3D5A80`, costeletas curtas.
- Braço direito: ombro (800, 675) → cotovelo (918, 660) → mão
  (1024, 624), dobra de cotovelo de ~14°, indicador estendido na
  direção do centro do sol, manga terminando 26 px antes do pulso.
- Braço esquerdo relaxado com cotovelo dobrado 22°, mão aberta ao lado
  da coxa, balançando 4 px com a respiração.
- Cachecol: nó na frente-direita do pescoço, ponta voando para a
  esquerda com queda de 18°, comprimento 250 px, ponta em V com franja,
  onda de duas frequências, amplitude crescendo da base (2 px) à ponta
  (26 px).
- Respiração: peito escala 1,00–1,03, ombros +4 px, cabeça +2,5 px com
  atraso de 0,12 s; **solas imóveis**, sombra de contato imóvel.

### 12.4 Linha do tempo perfeita (sincronia)

| Tempo | Voz | Texto | Personagem | Cenário |
|---|---|---|---|---|
| 0,00 | — | frase 1 visível apagada (38%) | feliz, olhando a câmera, respirando | sol centro y=545, céu ainda claro |
| 0,40 | “E” | E acende | — | — |
| 1,15 | “tempo” | TEMPO acende (turquesa) | olhar começa a virar para o sol | pulso do sol 1,00→1,04→1,00, anel completo na frente das montanhas, sai até 1,80 |
| 1,72 | “não” | NÃO acende | cabeça completa os 12° | — |
| 2,11 | “estivesse” | ESTIVESSE acende | sobrancelha sobe levemente | nuvens aceleram 1,6× por 0,8 s (o tempo “passando”) |
| 2,90 | (respiro) | — | antecipação do braço (recua 14°) | — |
| 3,04 | “passando?” | PASSANDO? acende (amarelo) | braço aponta o sol, ângulo −12,8° | — |
| 3,14–3,30 | — | — | piscada; espanto aparece em 3,30 | — |
| 4,06 | fim da voz 1 | frase 1 sobe e some até 4,45 | espanto vira compreensão | sol y≈610, céu avermelha, estrelas alfa 0,55 |
| 4,60 | (respiro 0,55 s) | rótulo entra | braço começa a descer | mar/vento ambiente sobe |
| 4,75 | “O agora…” | rótulo acende palavra a palavra | sorriso de compreensão, olhar volta 6° para a câmera | — |
| 6,27 | “espera” | ESPERA acende | braço termina aberto, palma para cima | feixe do farol varre o mar uma vez, poça de luz na água |
| 7,15 | (respiro) | fecho entra subindo, apagado | respiração profunda única (peito 1,045) | sol y≈675 |
| 7,49 | “É” | É acende | queixo abaixa, serenidade | — |
| 7,86 | “lugar.” | LUGAR. acende | olhos semicerrados olhando o sol, sorriso fechado | sol toca o horizonte (centro y=700), reflexo no máximo |
| 8,60 | — | — | piscada lenta única | estrela cadente cruza o canto superior direito |
| 9,50 | fim | tudo aceso | imóvel, respirando | estrelas alfa 0,9, céu de noite chegando |

### 12.5 Câmera e movimento no blueprint
- Zoom lento real: 1,00 → 1,045 em 9,5 s, centro de zoom em (900, 560).
  Fatores por camada: céu/estrelas 0,25×, montanhas 0,45×/0,65×/0,85×,
  mar e farol 0,9×, colina e personagem 1,0×, texto 0× (interface não
  zooma). Sem parallax lateral — a esteira do E35 desaparece.
- Sol desce com ease-in leve: velocidade inicial 12 px/s, final 21 px/s.
- Nuvens derivam para a esquerda (vento), 6–11 px/s com rajada senoidal.
- Grama inclina 8° para a esquerda no repouso, balança ±5° em duas
  frequências; altura do tufo por profundidade (E14).

### 12.6 Cor e luz no blueprint
- Céu: `#14213D` (topo) → `#3D348B` → `#B56576` → `#FF8C69` →
  `#FFC53D` no horizonte; a parada quente sobe conforme o sol desce.
- Montanhas: longe `#5E5490`, média `#453B73`, perto `#26335E`, todas
  com crista quente alfa 0,16 só nas encostas voltadas ao sol.
- Mar: `#24567E` no horizonte → `#12283F` embaixo (mais frio que o
  tronco, E44); reflexo `#FFC53D` alfa 0,16–0,5 na coluna do sol.
- Farol: faixas `#E8DCC8` / `#D96A5F`, véu atmosférico 22%, telhado
  `#1B2A4A`, lâmpada `#FFE8A3` com glow radial pequeno.
- Personagem: pele `#F2C29B` com lado direito `#FFD9A8` e esquerdo
  `#E0A173`; tronco turquesa com rim dourado de 8 px à direita;
  cachecol e sapato coral `#FF5A5F` — o único coral saturado da cena.
- Texto: papel `#FFF3D6`, palavra-chave turquesa/amarelo, sombra
  deslocada para a **esquerda e para baixo** (−5, +6) em marinho
  alfa 0,35 — sombra obedece à luz que vem da direita, não é enfeite
  coral simétrico.

---

## 13. Ordem de correção sugerida (impacto × esforço)

| # | Correção | Itens | Impacto |
|---|---|---|---|
| 1 | Âncora dos pés + respiração só no peito | E24 | Alto — mata o “flutuar” |
| 2 | Olhar e braço mirando o sol com conta | E17, E18, E32 | Alto — a cena ganha intenção |
| 3 | Arco do braço: aponta → desce → abre | E31, E34 | Alto — atuação conta a frase |
| 4 | Farol com chão, escala e véu atmosférico | E01, E09, E10, E43 | Alto — espaço fica crível |
| 5 | Grama nascendo da curva da colina + margem do mar | E13, E15 | Alto — some o erro que qualquer um vê |
| 6 | Câmera com zoom real, fim da esteira | E35 | Médio-alto |
| 7 | Zona de exclusão do texto para nuvem/pássaro | E07, E37 | Médio |
| 8 | Nuvem com degradê e borda dissolvida; vento único | E19, E45 | Médio |
| 9 | Sincronia fina: reação, retrato, transição, estrela | E33, E39, E40, E41 | Médio |
| 10 | Anatomia: peso, cotovelo, mão, cabelo, tronco | E25–E30 | Médio |
| 11 | Sol achatado descendo até o horizonte; céu que escurece | E22, E46 | Médio |
| 12 | Acabamento: sombra visível, grão fora do texto, barra fora | E06, E21, E48 | Baixo-médio |

Critério de aceite da v3: contact sheet nos mesmos 12 tempos deste
relatório, lado a lado com a v2; nenhum item Crítico aberto; conta do
ângulo do braço e do olhar conferida no código; frame a 360 px de
largura com texto, cara e gesto legíveis; e o teste final — pausar em
qualquer segundo e a cena parecer um lugar onde alguém poderia estar,
não um cartaz onde alguém foi colado.
