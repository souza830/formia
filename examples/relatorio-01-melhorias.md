# Relatório de Melhorias e Regras — Vídeo Complexo em Rust

Análise técnica do vídeo `video-complexo-rust.mp4` (cena do pôr do sol
desenhada em Rust com tiny-skia + ab_glyph), com defeitos encontrados,
correções exatas e o conjunto de regras a seguir nos próximos vídeos.

Data da análise: 2026-12-25. Código analisado:
`~/workspace/rust-anim-teste/src/bin/complexo.rs` (553 linhas).

---

## 1. Objeto analisado e método

| Item | Valor |
|---|---|
| Arquivo | `video-complexo-rust.mp4` |
| Duração / resolução / fps | 9,500 s · 1920×1080 · 30 fps (285 quadros) |
| Vídeo | H.264, CRF 18, ~2,20 Mb/s, 2.692.777 bytes |
| Áudio | AAC, voz cena 1 (entra 0,35 s) + voz cena 5 (entra 5,20 s) + fundo a 0,30 |
| Nível de áudio | média −22,2 dB, pico −2,6 dB |
| Render | 40,45 s para 285 quadros = **142 ms/quadro**, 1 núcleo, ~4,3× o tempo do vídeo |
| Método | frames extraídos em 0,3 / 1,3 / 2,6 / 3,4 / 4,8 / 5,6 / 6,5 / 7,0 / 8,6 / 9,3 s + crops do personagem e do sol + leitura do código-fonte |

## 2. Veredito geral

Sim, dá pra deixar **bem mais bonito** — a base está certa (camadas,
parallax, texto sincronizado, personagem com identidade), mas a cena
ainda lê como “formas bonitas empilhadas”, não como um lugar com luz
coerente. Os três maiores ganhos estão em: **(1) luz e atmosfera**
(halo do sol, nuvens, feixe do farol), **(2) atuação do personagem**
(pés deslizando, olhar, expressão segurada demais) e **(3) formas
naturais** (montanhas serrilhadas, nuvens-elipse, mar em faixa).

| Dimensão | Nota | Resumo |
|---|---|---|
| Composição | 7,0 | Terços funcionam; texto colide com o farol |
| Cor e luz | 7,5 | Paleta boa; luz não é coerente entre elementos |
| Cenário | 6,0 | Camadas boas, formas primitivas (nuvem, montanha, mar) |
| Personagem | 6,5 | Identidade ok; atuação e anatomia precisam de trabalho |
| Tipografia e sincronia | 8,0 | Texto real acendendo com a voz; contraste e timing a ajustar |
| Movimento | 6,0 | Tudo se mexe, mas quase tudo em velocidade constante |
| Áudio | 7,0 | Limpo, porém baixo e com buraco de silêncio |
| Performance de render | 5,0 | 142 ms/quadro sem cache nem paralelismo |
| **Geral** | **6,8** | Protótipo forte, ainda não é peça final |

## 3. O que já funciona (não mexer)

1. **Identidade do personagem** constante e reconhecível, mesma do
   Pop Editorial: topete marinho, pele `#F2C29B`, turquesa, sapato coral.
2. **Texto é a legenda**: palavra apagada a 30% acende quando a voz fala,
   sem legenda duplicada. “PASSANDO?” apagado em 2,6 s e aceso em 3,4 s;
   “É O LUGAR.” apagado até a voz chegar nele.
3. **Retrato em tempo real**: anel coral pulsa no sol na palavra “tempo”.
4. **Piscada escondendo troca de expressão** em 3,4 s — funciona no frame.
5. **Profundidade por camadas**: céu → estrelas → sol → nuvens →
   montanhas ×3 → mar → farol → colina → personagem → vagalumes → texto.
6. **Paleta do entardecer** coerente com o schema: marinho, violeta,
   coral, amarelo, turquesa.
7. **Pipeline**: Rust desenha, pipe cru pro FFmpeg, voz e fundo mixados
   no mesmo comando. Sem PNG intermediário, sem navegador.

## 4. Defeitos encontrados, causa e correção exata

Prioridade: **P0** = quebra a beleza/credibilidade, corrigir primeiro.
**P1** = polimento visível. **P2** = refinamento.

### 4.1 Atmosfera e luz

**D1 · Halo do sol são 3 anéis duros concêntricos (P0)**
Evidência: crop do sol — faixas circulares com borda visível ao redor do
disco, efeito “alvo”. Causa: 3 círculos com alfa 0,10/0,14/0,20 e raios
1,85×/1,5×/1,22×. Correção: um único círculo grande com **gradiente
radial** (`RadialGradient` do tiny-skia) de `#FFC53D` alfa 0,38 no centro
a alfa 0 na borda, raio 2,3× o disco. Nunca empilhar alfa em degraus.

**D2 · Nuvens são elipses cinzentas sobrepostas, efeito “disco voador” (P0)**
Evidência: todos os frames; pior sobre o sol. Causa: 3 elipses por nuvem
com alfa próprio — onde sobrepõem, escurece e marca a borda de cada uma;
cor creme sobre céu violeta lê cinza. Correção:
- Desenhar a nuvem numa **camada separada** (pixmap temporário) como
  união de 5–7 círculos de tamanhos variados, e compor a camada uma vez
  com alfa 0,16–0,28. Sobreposição interna some.
- Cor quente: base `#FFD9C0`, parte de baixo com faixa coral alfa 0,18
  (luz do pôr do sol batendo embaixo da nuvem).
- Menos nuvens (4–5), maiores, nenhuma cruzando o disco do sol entre
  1,0–2,2 s (momento do anel/palavra-chave).
- Borda suave: desenhar a camada em metade da resolução e ampliar, ou
  aplicar blur de caixa 2 passadas no sprite antes de compor.

**D3 · Feixe do farol é uma cunha dura que atravessa texto e personagem (P0)**
Evidência: frames 2,6–9,3 s; a cunha translúcida corta a cena com
bordas retas visíveis e passa sobre o personagem. Causa: polígono único
alfa 0,09 sem degradê. Correção:
- Degradê linear ao longo do feixe: alfa 0,20 na lâmpada → 0,0 na ponta.
- Duas cunhas: externa larga alfa baixo + interna estreita alfa maior,
  simulando borda suave.
- Limitar o ângulo para o feixe varrer o mar, nunca o bloco de texto
  (ângulo entre −0,05 e +0,38 rad em vez de ±0,5).
- Desenhar o feixe **atrás** do personagem e do texto (ordem z), só
  na frente de montanha/mar.

**D4 · Vinheta falsa são duas faixas retangulares (P1)**
Evidência: borda horizontal visível no topo e embaixo. Causa: 2 retângulos
de 70 px com alfa fixo. Correção: gradiente linear vertical alfa
0,28 → 0 nos primeiros 220 px e 0 → 0,32 nos últimos 240 px, ou
gradiente radial centrado em (960, 470). Faixa com borda reta é proibida.

**D5 · Banding nos degradês do céu (P1)**
Causa: H.264 CRF 18 a 2,2 Mb/s em degradê suave + sem grão. Correção:
grão fino por cima de tudo (ruído alfa 0,05–0,08, muda a cada quadro ou
a cada 2 quadros), CRF 16 e, se o destino aceitar, encode 10-bit
(`-pix_fmt yuv420p10le`). Grão também cola as camadas vetoriais.

**D6 · Luz não tem direção única (P0)**
O sol está à direita, mas: montanhas não têm lado iluminado, o farol é
iluminado por igual, a colina é verde chapado, só o personagem tem luz
quente à direita. Correção — regra de luz única (§6.4): tudo que está na
cena recebe luz quente do lado do sol e sombra fria do lado oposto,
incluindo borda de montanha (stroke alfa 0,35 coral/amarelo só nas
encostas voltadas ao sol), lado direito do farol e topo da colina.

### 4.2 Cenário e formas

**D7 · Montanhas são serra de triângulos uniformes — e “piscam” no parallax (P0)**
Evidência: picos todos com largura parecida e ângulo parecido; no código,
o ruído de cada pico usa índice `(desloc/86) as u32`, que muda de forma
discreta — o pico **troca de altura de repente** durante o deslocamento.
Correção:
- Gerar **uma vez** os pontos de cada camada (larguras de pico variando
  180–520 px, alturas com 2–3 picos dominantes e vales suaves).
- Ligar os pontos com curvas suaves (Catmull-Rom → Bézier), não retas.
- Parallax só translada a camada pronta (desenhar 2400 px de largura e
  recortar), nunca regenera a forma por quadro.
- Perspectiva atmosférica de verdade: camada longe mais clara e
  azulada (`#7A6FB0`), média `#4A3F78`, perto `#26335E`. Hoje as três
  estão próximas demais em valor.

**D8 · Sol nasce cortado e chapado atrás da serra (P1)**
O disco é um semicírculo amarelo sem textura, cortado por picos retos.
Correção: subir o centro para ~46% da altura no início e descer até
~54%; adicionar borda inferior mais quente (degradê já existe, aumentar
o contraste `#FFE8A3 → #FF7B33`); 2–3 faixas de nuvem finas **na frente**
do disco, alfa 0,25, para dar escala.

**D9 · Mar é uma faixa plana com linhas esparsas (P1)**
Correção: 3 planos de onda com amplitudes diferentes (longe 4 px,
perto 12 px), espuma só nas cristas perto da colina (trechos curtos
brancos alfa 0,5), reflexo do sol como **coluna** alinhada sob o disco
(x do sol ± espalhamento crescente para baixo), não brilhos aleatórios
pela faixa toda. Reflexo do farol: 3–4 traços verticais curtos sob ele.

**D10 · Colina verde chapada, grama-espeto, flor-pirulito (P1)**
Correção: degradê já existe — aumentar o contraste e adicionar manchas
de luz quente no topo (elipses alfa 0,10 amarelo); grama em **tufos**
(3–5 lâminas saindo do mesmo ponto, alturas 26–58 px, 2 tons de verde);
flores menores (4 px) e em grupos, não uma por haste em fileira;
caminho de pedras claras do personagem até a borda, guiando o olho.

**D11 · Vagalumes e estrelas em quantidade uniforme (P2)**
26 vagalumes espalhados por igual leem como sujeira sobre o mar.
Correção: concentrar perto da colina e do personagem (raio de interesse),
tamanhos 2–4 px, brilho com curva suave (seno ao quadrado já está certo),
no máximo 16. Estrelas: manter, mas nenhuma sobre o disco do sol.

### 4.3 Personagem — anatomia e atuação

**D12 · Entrada deslizando: pés parados, corpo andando (P0)**
Evidência: 0,2–1,6 s o personagem translada 130 px com pernas imóveis —
“patina” sobre a colina. Correção: ou ele já começa no lugar (só
respira e olha), ou anda de verdade: ciclo de pernas ±18° com pivô no
quadril, quique vertical 8 px a 2 passos/s, braços em contra-fase,
desaceleração nos últimos 0,4 s. Deslizar sem ciclo é proibido.

**D13 · Olhar não aponta para o sol (P0)**
Pupilas centradas olhando pra câmera enquanto o braço aponta pra direita.
Correção: pupila deslocada +5 px em x e −3 px em y (olhando o sol),
cabeça inclinada 4° para o lado do sol a partir de 2,2 s, sobrancelha
do lado do sol 3 px mais alta. Regra: **olho chega primeiro** — olhar
muda 0,15 s antes da cabeça, cabeça 0,1 s antes do braço.

**D14 · Expressão de espanto segurada por 6 segundos (P1)**
De 3,4 s até o fim é a mesma cara. Correção: arco de expressão —
neutro feliz → espanto (3,4–5,0) → sorriso de compreensão (5,2, na
segunda frase) → sereno de olhos semicerrados no fecho (8,3+).
Toda troca escondida numa piscada ou num movimento de cabeça.

**D15 · Braço apontando é uma mangueira reta e rígida (P1)**
Correção: cotovelo com leve dobra, antecipação (braço recua 10° antes
de subir), overshoot de 6° e assentamento em 0,35 s, mão com dedo
indicador sugerido (círculo menor na ponta). Movimento sem antecipação
e sem assentamento lê robô.

**D16 · Tronco em trapézio lê “vestido”; cachecol é fita fina (P1)**
Correção: tronco com ombro marcado e cintura leve (largura topo 150,
base 176, não 152→196); cachecol com volume — desenhar como forma
preenchida com espessura variando 34→16 px e ponta bifurcada, onda com
2 frequências somadas, não segmentos de linha com junta visível.
Cabelo: quebrar a linha do capacete com 2–3 mechas na testa e nuca.

**D17 · Sombra do personagem desconectada (P2)**
Elipse escura deslocada dos pés e pequena demais para o sol baixo.
Correção: sombra longa projetada para a esquerda (sol à direita),
comprimento ~1,6× a altura dos pés à cintura, alfa 0,30 perto dos pés
sumindo na ponta (degradê), sempre colada nas solas.

**D18 · Escala relativa confusa (P2)**
Personagem com ~440 px de altura ao lado de farol de ~300 px lê gigante.
Ou o farol cresce (altura 430–480 px, base atrás da colina) ou ele vira
elemento distante menor e mais azulado. Um dos dois — meio-termo confunde.

### 4.4 Tipografia e sincronia

**D19 · “É O LUGAR.” aparece apagado 2,9 s antes de ser falado (P0)**
Ele surge a 30% em 5,0 s e só acende em 7,94 s — entrega o fecho cedo e
fica fantasma na tela. Correção: palavra futura só aparece **dentro da
frase atual**. Frase nova entra no máximo 0,4 s antes da primeira palavra
falada dela, com entrada própria (sobe 24 px + fade). Dentro da frase,
a regra 30% → acende continua valendo.

**D20 · Palavra apagada a 30% sobre céu movimentado perde leitura (P1)**
“NÃO ESTIVESSE” apagado sobre montanha/nuvem quase some. Correção:
piso de 38% + sombra escura suave atrás do bloco inteiro (retângulo
degradê alfa 0,18 atrás do texto, sem borda), ou escurecer localmente o
céu atrás do texto. Teste obrigatório: ler o frame em tamanho de celular.

**D21 · Rótulo semi de 44 px é pequeno demais (P1)**
“O AGORA NÃO É ESPERA” em 44 px semibold some no celular. Mínimo para
rótulo em 1080p: **52 px** semibold ou 48 px mono com tracking 0,08em.
Se não cabe, encurta o rótulo — não diminui a fonte.

**D22 · Texto colide com o farol (P1)**
“PASSANDO?” e “É” passam sobre o topo do farol. Correção: bloco de texto
com caixa reservada (x 110–980, y 90–470) onde nenhum prop entra;
farol desce para base y ≥ 760 ou muda para x ≤ 150 com topo abaixo de
y 480. Prop nunca cruza a caixa do texto.

**D23 · Buraco de silêncio de 1,1 s entre as frases (P1)**
Voz 1 termina ~4,06 s, voz 2 entra 5,20 s; no meio só fundo baixo e a
primeira frase apagando. Correção: encurtar para 0,55–0,75 s de respiro
(voz 2 em ~4,75 s) e preencher com evento visual (estrela cadente ou
feixe do farol cruzando), nunca com tela esperando.

### 4.5 Movimento

**D24 · Quase tudo se move em velocidade constante (P0)**
Nuvens, pássaros, sol descendo, parallax: linear. Correção: aplicar as
curvas do §6.6 — entrada `back.out`, saída `power2.in`, ciclo vivo
`seno`, deslocamento longo com aceleração/desaceleração nas pontas.
Câmera: o “zoom” atual só aumenta o raio do sol — não é câmera.
Correção: zoom real de cena 1,00 → 1,045 em 9,5 s aplicado a todas as
camadas com fatores diferentes (longe 0,3×, perto 1,0×), ou nenhum zoom.

**D25 · Grama e vagalumes em seno sincronizado demais (P2)**
Fases pseudoaleatórias existem, mas amplitude/frequência iguais leem
metrônomo. Variar frequência ±40% por elemento e amplitude por distância.

### 4.6 Áudio

**D26 · Volume baixo e sem ducking (P1)**
Média −22,2 dB, pico −2,6 dB: no celular fica baixo. Correção:
normalizar para **−14 LUFS** integrado, pico máximo −1,5 dB; fundo com
ducking de −6 dB durante a voz (sidechain ou automação por trecho);
respiro entre frases conforme D23. Efeitos pontuais (água, vento leve,
estalo na palavra-chave) sincronizados ao retrato, volume −18 dB abaixo
da voz.

### 4.7 Performance e código

**D27 · 142 ms/quadro: redesenha tudo, aloca tudo, um núcleo (P1)**
Causas medidas no código:
- Glifos de texto **re-rasterizados a cada quadro** (ab_glyph outline +
  blend pixel a pixel), mesmo com o texto parado.
- ~280 caminhos novos por quadro (130 estrelas, 90 gramas, 26 vagalumes,
  nuvens, ondas) + paints e gradientes recriados.
- `Pixmap` novo alocado por quadro (8,3 MB × 285).
Correções, em ordem de ganho:
1. **Cache de glifo**: rasterizar cada (caractere, tamanho) uma vez numa
   máscara alfa e reusar com blend — texto vira quase grátis.
2. **Camadas estáticas pré-renderizadas**: céu+estrelas base, montanhas,
   colina sem grama — desenhar 1× e copiar (`draw_pixmap`), animar só o
   que se move.
3. **Paralelizar quadros com rayon**: renderizar em blocos de 30 quadros
   nos 4 núcleos e escrever no pipe em ordem (ou renderizar segmentos e
   concatenar). Ganho esperado 3–3,5×.
4. Reusar o mesmo `Pixmap` (limpar e redesenhar) e pré-computar
   posições pseudoaleatórias fora do laço.
Meta: **≤ 35 ms/quadro** em 1080p (render de 9,5 s em ~10 s) sem mudar
um pixel do resultado.

## 5. Roadmap de melhoria (ordem de execução)

| Etapa | Itens | Ganho esperado |
|---|---|---|
| 1. Luz e atmosfera | D1 halo radial, D2 nuvens em camada, D3 feixe com degradê, D4 vinheta, D6 luz única | Maior salto de beleza; cena vira “lugar” |
| 2. Formas naturais | D7 montanhas suaves fixas, D8 sol, D9 mar/reflexo, D10 colina/grama | Some o aspecto primitivo |
| 3. Atuação | D12 entrada, D13 olhar, D14 arco de expressão, D15 braço, D16 tronco/cachecol | Personagem vivo, não boneco |
| 4. Texto e tempo | D19 fecho, D20 contraste, D21 rótulo, D22 caixa de texto, D23 respiro, D26 áudio | Leitura e ritmo profissionais |
| 5. Movimento e acabamento | D24 curvas/câmera, D5 grão/encode, D11/D17/D18/D25 | Polimento final |
| 6. Performance | D27 cache de glifo, camadas, rayon | Iterar rápido nas próximas cenas |

Critério de aceite por etapa: contact sheet nos mesmos 10 tempos,
comparada lado a lado com a atual; nenhum item P0 aberto; leitura do
texto aprovada em frame reduzido a 360 px de largura (simulação celular).

## 6. Regras a seguir ao fazer um vídeo (style bible)

### 6.1 Composição e grade
- Canvas 1920×1080 (ou 1080×1920 vertical). Margem segura: 96 px nas
  laterais, 64 px topo/baixo; nada importante fora dela.
- **Caixa do texto reservada** antes de desenhar o cenário; nenhum prop,
  feixe ou partícula cruza a caixa.
- Um ponto focal por cena. Hierarquia: texto > personagem > prop-retrato
  > cenário. Se dois elementos brigam, um deles diminui ou sai.
- Personagem nunca no centro exato: terço esquerdo ou direito, olhando
  para dentro do quadro (espaço na frente do olhar ≥ atrás).
- Linha do horizonte fora do meio: 38% ou 62% da altura.
- Teste do celular: frame a 360 px de largura — texto legível, cara do
  personagem legível, ideia da cena legível. Se não, simplifica.

### 6.2 Cor e valor
- Paleta fechada do schema (papel, tinta marinho, turquesa, coral,
  amarelo, violeta, lima). Cor nova só com função nomeada.
- Uma cor dominante por cena (~25% da área), fundo ~60%, contraste ~10%,
  acento ~5%. Coral = problema/atenção; lima = virada positiva;
  amarelo = luz/dinheiro; turquesa = ideia/sistema.
- Valor antes de cor: converter o frame para cinza mentalmente — texto,
  personagem e fundo precisam se separar só pelo claro/escuro.
- Perspectiva atmosférica: longe = mais claro, mais azul, menos contraste
  e contorno mais fino ou nenhum; perto = mais escuro/saturado, contorno
  cheio.
- Nunca branco puro nem preto puro em área grande; papel `#FFF3D6` e
  tinta `#14213D` são os extremos.

### 6.3 Contorno e forma
- Contorno é sistema, não enfeite: personagem/props próximos 7–9 px
  marinho; camada média 4–5 px ou cor da própria forma escurecida;
  camada longe sem contorno.
- Espessura pode variar com intenção (linha do rosto assimétrica do
  estudo: fina de um lado, ~3× do outro), mas varia **sempre do mesmo
  jeito** no personagem inteiro.
- Forma natural = curva suave com variação: montanha, nuvem, onda e
  colina nunca são polígono de retas uniformes nem elipse solta.
- Sobreposição com alfa: compor em camada separada e aplicar o alfa uma
  vez. Alfa empilhado em degrau é proibido (halo, nuvem, feixe, vinheta).

### 6.4 Luz e sombra
- **Uma fonte de luz por cena**, direção declarada antes de desenhar
  (ex.: sol à direita, altura baixa). Todo elemento obedece: lado da luz
  quente e claro, lado oposto frio e escuro, sombra projetada para o
  lado contrário, colada no contato.
- Sombra de contato sempre presente sob personagem e props; sem ela o
  objeto flutua.
- Brilho/glow só com degradê radial suave; anel duro só como efeito
  gráfico intencional (retrato de palavra-chave), nunca como luz.
- Grão fino por cima de tudo no final (alfa 0,05–0,08) para colar as
  camadas e matar banding.

### 6.5 Personagem — identidade, anatomia, atuação
- Identidade travada: silhueta, cabelo, pele, roupa e cores idênticos da
  primeira à última cena. Só pose, expressão e posição mudam.
- Proporções fixas do schema (cabeça ~29% da altura, tronco, pernas,
  sapato chunky). Membro sempre com pivô no ombro/quadril.
- Expressão modular: olho, sobrancelha e boca são peças combináveis;
  folha de rostos aprovada antes de animar (neutro, feliz, espanto,
  bravo, sereno, culpado).
- **Olho chega primeiro**: olhar muda 0,15 s antes da cabeça, cabeça
  0,1 s antes do corpo/braço. Pupila sempre apontando para o objeto de
  interesse da cena.
- Piscada a cada 2,5–4,5 s; troca de expressão escondida na piscada ou
  em movimento de cabeça. Nenhuma expressão segurada por mais de ~2,5 s
  sem micro-mudança.
- Exagero para celular: gesto e expressão 20–30% maiores que o “natural”.
- Entrada andando exige ciclo de pernas; sem ciclo, personagem já começa
  no lugar. Deslizar é proibido.
- Respiração/idle sempre: tronco escala 1,00–1,035 ou corpo sobe/desce
  4–10 px em ciclo de 1,1–2,3 s. Personagem congelado é defeito.

### 6.6 Movimento
- Curvas padrão: entrada `back.out(1.7)`; saída `power2.in`; ênfase
  `power3.out`; impacto `power4.in`; queda `bounce.out`; ciclo vivo seno.
  Movimento linear só para progresso e parallax muito lento.
- Toda ação tem **antecipação → ação → overshoot → assentamento**.
  Braço que aponta recua antes, passa do ponto, assenta em ~0,35 s.
- Micro-mudança visual a cada 1–2,5 s (palavra acendendo, retrato,
  piscada, partícula); cena nova ou virada a cada 4–6 s.
- Câmera ou está parada de verdade ou se move com intenção (zoom
  1,00→1,045 lento, pan com parallax por camada). Zoom só num elemento
  não é câmera.
- Parallax: camada longe move 0,2–0,35×, média 0,55×, perto 1,0×.
  Forma da camada é fixa; só translada.

### 6.7 Texto, sincronia e retrato
- **O tópico é a legenda.** Nunca duplicar a frase em legenda separada.
  Palavra futura a 38–45% de opacidade (piso de leitura), acende em
  0,13 s com pulso de escala 1,06–1,08 quando a voz fala, fica acesa.
- Frase nova só aparece ≤ 0,4 s antes da primeira palavra dela.
  Apoio não falado é comentário curto, entra por fade, nunca repete a frase.
- Tamanhos mínimos em 1080p: hook 110–130 px, frase-chave 88–100 px,
  fecho 150–210 px, rótulo 52 px semibold ou 48 px mono, apoio 36 px.
  Máximo ~7 palavras grandes por cena.
- Itálico = energia (hook/frase-chave); mono = dado frio, sempre reto;
  semibold = organização; normal = explicação. Marcador amarelo =
  palavra de virada; sublinhado coral = palavra-problema.
- **Um retrato por palavra de conteúdo**: desenho literal do conceito
  disparado no tempo exato da palavra (anel no sol em “tempo”, carimbo
  em “dívida”, porta abrindo em “habitá-lo”). Retrato sem palavra é
  enfeite; palavra-chave sem retrato é oportunidade perdida.
- Tempos de palavra medidos da voz real (duração + pausas), nunca
  chutados; ajuste fino palavra por palavra quando soar fora.

### 6.8 Áudio
- Voz primeiro, animação depois: roteiro → voz → tempos de palavra →
  cena. Nunca animar e “encaixar” a voz depois.
- Fundo a −12 dB abaixo da voz com ducking de −6 dB durante a fala.
  Integrado −14 LUFS, pico ≤ −1,5 dB.
- Respiro entre frases 0,55–0,75 s, preenchido com evento visual ou
  som ambiente, nunca com espera vazia.
- Efeito sonoro só sincronizado a retrato/ação, −18 dB abaixo da voz.

### 6.9 Render e encode
- Desenhar em Rust (tiny-skia) e mandar quadro cru por pipe pro FFmpeg;
  sem PNG intermediário. Cena descrita em dados (texto, tempos, retratos)
  sempre que possível, desenho procedural por trás.
- Cache de glifo, camadas estáticas pré-renderizadas, paralelismo por
  bloco de quadros. Meta ≤ 35 ms/quadro em 1080p.
- Encode final: H.264 CRF 16, `yuv420p` (ou 10-bit se o destino
  aceitar), grão aplicado antes do encode. Rascunho em metade da
  resolução para revisar defeito rápido.
- Um arquivo por cena/plano no render final: errou o plano 4, refaz só
  o plano 4.

### 6.10 QA — portões antes de entregar
1. **Foto antes do vídeo**: quadro parado aprovado (linha, cores, luz,
   sombra, enquadramento) antes de animar a cena.
2. **Pergunta certa**: “o que está diferente do schema/referência?”,
   nunca “ficou bom?”.
3. **Diretor chato**: 2 rodadas de crítica de quem não fez a cena
   (agente separado ou revisão fria no dia seguinte), olhando defeito
   de atuação, leitura no celular e objeto parecendo outra coisa.
4. **Contact sheet** nos tempos das palavras-chave: palavra acesa =
   palavra falada, retrato visível, nenhum membro descolado, texto fora
   da caixa de colisão.
5. **Teste do celular**: frame a 360 px — texto, cara e ideia legíveis.
6. **Números conferidos**: `ffprobe` (duração/resolução/fps) e nível de
   áudio (−14 LUFS, pico ≤ −1,5 dB) antes de dizer “pronto”.

### 6.11 Anti-padrões (proibido)
- Legenda duplicando o tópico · personagem deslizando sem ciclo ·
  expressão segurada > 2,5 s · pupila olhando pra câmera sem motivo ·
  alfa empilhado em degrau · nuvem-elipse · montanha-serra regenerada
  por quadro · feixe/vinheta com borda reta · prop cruzando a caixa do
  texto · fecho aparecendo antes da voz · movimento linear em ação ·
  zoom só num elemento · cor nova sem função · branco/preto puro em
  área grande · render final sem contact sheet · “ficou bom?” como QA.

## 7. Evidência por frame

| Tempo | O que se vê | Itens |
|---|---|---|
| 0,3 s | Frase apagada sobre farol/montanha; personagem entrando deslizando | D12, D20, D22 |
| 1,3 s | “TEMPO” aceso, anel coral no sol; halo em anéis duros; nuvens-elipse | D1, D2 |
| 2,6 s | “PASSANDO?” ainda apagado (correto); feixe do farol cruzando a cena | D3 |
| 3,4 s | Piscada + troca para espanto; “PASSANDO?” aceso | funciona; D14 depois |
| 4,8 s | Frase 1 apagando, silêncio, “É O LUGAR.” já fantasma | D19, D23 |
| 5,6–7,0 s | Rótulo pequeno; espanto segurado; estrela cadente 6,5 s | D14, D21 |
| 8,6–9,3 s | Fecho aceso, composição final; sombra desconectada, escala farol/personagem | D17, D18 |

## 8. Conclusão

A cena prova o pipeline e já tem identidade, sincronia e camadas. O que
separa ela de “bonita de verdade” não é mais elemento — é **coerência**:
uma luz só, formas suaves, personagem atuando com olhar e arco de
expressão, e texto que só aparece quando a voz chama. Executando as
etapas 1–4 do roadmap, a mesma cena sobe de 6,8 para a faixa de 8,5+
sem trocar o conceito. As regras da seção 6 valem para qualquer vídeo
seguinte, em Rust ou HyperFrames: o motor muda, o critério não.
