---
name: formia
description: Desenhar qualquer forma geométrica, personagem, objeto ou cena com precisão de construção — ilustração, imagem gerada por IA, animação por código (Rust, SVG, Canvas, shader) ou vídeo. Use sempre que o pedido envolver desenhar, ilustrar, gerar imagem, criar cena, personagem, objeto, cenário ou animação, e também ao analisar ou corrigir erros visuais de um desenho, frame ou vídeo (perspectiva, proporção, escala, sombra, tangência, anatomia, posicionamento). Obriga a IA a declarar a especificação geométrica em números antes de desenhar e a rodar QA visual antes de entregar.
---

# Formia — desenho geométrico preciso para IA

Princípio central: **não desenhe por intuição; construa por
especificação.** Adjetivo ("lindo", "detalhado", "perfeito") não
desenha nada. Medida desenha. Quem declara câmera, horizonte, luz,
caixas e âncoras antes de desenhar erra pouco; quem desenha e corrige
depois erra sempre nos mesmos lugares: mão, pé, contato com o chão,
escala, tangência, sombra e perspectiva.

Referências: `references/manual-completo.md` (geometria de cada
primitiva, anatomia, perspectiva, luz, materiais, catálogo de erros)
e `references/iluminacao-reflexo-e-camera.md` (queda de luz, bloom,
feixe volumétrico, reflexo em chão/espelho/vidro, oclusão em faixas,
silhueta com volume, câmera em movimento — lições validadas em
produção real). Leia a seção relevante antes de trabalhar num tema
específico; este arquivo é o núcleo operacional.

## Pipeline obrigatório (nesta ordem, sem pular etapa)

1. **Intenção** em uma frase + foco nº 1 da cena.
2. **Câmera declarada**: altura, posição do horizonte, lente
   equivalente (24/35/50/85 mm), direção do olhar, ponto de fuga.
3. **Grade**: terços, margem segura de 5%, caixa reservada para texto.
4. **Camadas de profundidade** (fundo/médio/frente), cada uma com
   escala, véu atmosférico, espessura de contorno e nitidez.
5. **Formas grandes como primitivas** (caixa, cilindro, esfera, cone,
   cápsula). Cada elemento com: caixa delimitadora, âncora no chão,
   camada, primitiva, material e ordem de oclusão.
6. **Construção**: eixos, articulações, planos, seções transversais.
7. **Volume**: três valores por material (luz, meio-tom, sombra) +
   oclusão de contato + sombra projetada calculada.
8. **Materiais e detalhe** — só depois que a forma grande está certa.
   Detalhe não conserta geometria.
9. **Atmosfera final**: véu, rim light, grão, vinheta.
10. **QA geométrico** (abaixo). Erro encontrado volta à etapa dele;
    nunca enfeite por cima do erro.

80% da qualidade está nas etapas 2–7.

## Especificação antes do desenho

Antes de gerar imagem ou código, preencha a especificação da cena
(modelo em `templates/especificacao-cena.json`, validador em
`scripts/validar_especificacao.py`). Campo vazio é decisão que você
vai chutar errado, e o validador recusa. Exceção de propósito se
declara no elemento, nunca se presume: `"suspenso": true` (não toca o
chão; dispensa `ancora_chao`), `"sangra": true` (sai do quadro ou da
margem), `"sob_texto": true` (corpo ou fundo atrás do texto, nunca
rosto nem ação) e `"grupo": "nome"` (peças repetidas, como tijolos, que
podem se tocar entre si).
Mostre a especificação ao usuário quando ele pedir precisão, relatório
ou correção; em pedido rápido, declare-a em silêncio e desenhe
obedecendo-a.

## Regras que não se quebram

**Espaço**
- Um horizonte, uma luz principal, um vento por cena. Tudo obedece.
- Escala se mede contra um humano de 1,70 m ou uma porta de 2,10 m.
  Sem humano na cena, declare um objeto-régua e derive o resto dele.
- Profundidade muda tamanho, contraste, saturação, contorno e
  nitidez ao mesmo tempo. Véu atmosférico por camada: frente 0%,
  médio 12–18%, fundo 28–40%, muito longe 55%+ da cor do céu —
  aplicado a tudo da camada, sem exceção.
- Elipse de chão usa a razão de achatamento da sua profundidade:
  perto do horizonte 0,05–0,15; primeiro plano 0,25–0,40.
- Vertical continua vertical. Oclusão conta a profundidade: quem
  está na frente cobre quem está atrás, inclusive reflexo e sombra.

**Forma**
- Toda forma complexa é combinação de cinco primitivas. Cilindro tem
  elipse no topo e na base e faixa em arco, nunca reta. Caixa fecha o
  vértice das três faces. Esfera tem terminador curvo na direção da
  luz e brilho deslocado para o lado da fonte, nunca no centro. Cone
  tem base elíptica e lados tangentes a ela. Membro, galho e cabo são
  tubos que afunilam, com volume na junta.
- Silhueta boa alterna curva longa e trecho quase reto; só arcos
  iguais lê como bolha. Simetria só onde o objeto é simétrico de
  verdade; quebre com 2–5% de assimetria no que é vivo ou natural.
- **Tangência proibida**: contornos que apenas se tocam leem ambíguo.
  Sobreponha com oclusão clara (≥12 px) ou afaste ≥24 px.
- **Flutuar proibido**: todo elemento tem âncora e sombra de contato.

**Personagem**
- Proporção declarada em cabeças e obedecida a cena inteira:
  realista 7,5 · semi-realista 5,5–6 · estilizado 4–4,5 · chibi
  2,7–3,2. Trocar de proporção no meio é trocar de personagem.
- Esqueleto antes da pele: linha de gesto → caixa torácica e pelve em
  oposição → crânio + mandíbula → membros articulados → mãos e pés →
  roupa → rosto → cabelo como massa com planos.
- Articulação dobra só para o lado anatomicamente certo (cotovelo e
  joelho 0–145° num sentido só; pescoço ~70° por lado).
- Peso corporal: quadril deslocado para a perna de apoio, ombros
  contra-inclinados, centro de massa dentro da base dos pés.
- Mão: palma como caixa achatada, polegar nascendo da base do punho,
  exatamente 5 dedos de comprimentos diferentes. Mão segurando
  objeto abraça o volume dele, com oclusão dos dois lados.
- Pé é cunha em perspectiva com calcanhar, arco, sola e biqueira.
  Elipse só para vista de cima declarada.
- Rosto por planos; linha dos olhos a ~50% da cabeça (realista) ou
  55–60% (estilizado); vão entre os olhos ≈ 1 largura de olho;
  íris coberta em parte pela pálpebra; orelha entre linha dos olhos e
  do nariz. Expressão é modular: sobrancelha + pálpebra + boca, e se
  lê primeiro na sobrancelha e na postura.
- Olhar tem alvo: pupila no canto + cabeça virada 10–15° + queixo.
  Pupila centrada olhando para nada lê como boneco.
- Roupa é volume sobre o corpo, com dobras onde o corpo dobra.
  Cabelo é massa com planos e mechas de pontas em alturas diferentes,
  nunca capacete com faixa de brilho.

**Objeto e cenário**
- Para cada objeto responda antes: de que primitivas é feito? qual o
  tamanho real contra a referência? onde toca o mundo? qual a função
  de cada parte? de que material é cada parte? Parte sem função ou
  função sem parte é objeto falso.
- Montanha tem duas faces e aresta, picos assimétricos. Nuvem é massa
  volumétrica com topo iluminado e base em sombra dissolvida. Água é
  espelho quebrado: reflexo alinhado na vertical da fonte,
  espalhamento crescente para a câmera, espuma só no contato.
  Vegetação afunila e obedece ao vento. Arquitetura tem porta e
  janela em escala humana, beiral com espessura e base definida.
- Declare hora e clima com a câmera: sol baixo = luz quente e sombra
  longa; meio-dia = luz branca de cima e sombra curta; nublado = luz
  difusa sem sombra dura; noite = fonte pontual com queda.

**Luz, cor e material**
- Três valores por material conforme o ângulo com a fonte;
  terminador suave em forma redonda, duro em forma facetada.
- Oclusão de contato em todo encontro de superfícies — é o que mais
  cola o objeto no mundo.
- Sombra projetada para o lado oposto da luz; comprimento =
  altura / tan(elevação), estilizado para 0,6–1,2× a altura em cena
  ilustrada; borda abre e alfa cai com a distância; cai sobre o chão
  em perspectiva, não é cópia achatada do objeto.
- Rim light só na silhueta voltada à fonte, com degradê. Largura
  constante ao redor de tudo é contorno disfarçado.
- Paleta fechada com função por cor: dominante ~60%, secundária
  ~25%, contraste ~10%, acento ~5%. Valor antes de cor: a cena se lê
  em preto e branco; o fundo nunca tem o maior contraste da tela,
  exceto a fonte de luz visível (sol, janela, porta) e seu bloom.
- Luz quente pede sombra fria; sombra nunca é preto puro nem cinza
  neutro. Saturação cai com a distância e na sombra.
- Material se reconhece por reflexo (fosco/brilhante), modo de dobrar
  ou quebrar e textura em escala e direção coerentes com a forma.

**Luz e reflexo na prática (validado em produção)**
- Luz tem queda: degradê radial a partir da fonte sobre parede e
  chão, gradiente frio oposto longe dela, núcleo branco-quente
  dentro da abertura e bloom em um halo de alfa ≤0,40. Fonte de cor
  uniforme lê como papel colado.
- Feixe volumétrico em 3 camadas (larga/fraca → estreita/forte) com
  poeira derivando dentro; piscina de luz no chão é degradê radial,
  nunca elipse de alfa uniforme (elipse dura lê como tapete).
- Reflexo da fonte no chão: faixas horizontais só em alfa baixo
  (~0,20→0,02), alargando e sumindo em direção à câmera, com leve
  tremulação. Faixa sólida vira escada desenhada.
- Reflexo de personagem/objeto: silhueta invertida, achatada a
  ~0,52 da altura a partir da sola, alfa ~0,24, quebrada por faixas
  da cor do chão. Reflexo sempre mais escuro e frio que o original.
- Espelho/vidro: brilho diagonal translúcido por cima do reflexo e
  moldura com bevel (clara no topo, cor da luz no lado da fonte).
- Oclusão de contato em faixas em todo encontro de planos
  (parede/chão, teto/parede): degradê escuro de 90–120px. É o efeito
  mais barato e mais forte de realismo em interior.
- Silhueta escura tem três valores: base quase preta (nunca preto
  puro), plano frio no lado oposto à luz, luz quente pousando no
  ombro/cabeça e rim só na borda voltada à fonte.
- Câmera nunca parada: push-in de 3–4% por cena, texto fora do zoom.
  Ângulo do dedo apontando é mão→alvo, diferente do ângulo
  ombro→alvo do braço; medir os dois.

**Composição**
- Um foco nº 1, um nº 2, o resto apoia. Diagonais de leitura (olhar,
  braço, caminho, sombra) guiam do foco 1 ao 2. Horizontal dura
  atravessando a cena para o olho — use com intenção ou quebre.
- Espaço negativo é forma. Quem olha para a direita precisa de mais
  espaço à direita. Sobreposição em cascata cria profundidade.
- Texto tem caixa reservada onde nenhum elemento da cena entra, salvo
  corpo ou fundo declarado com `"sob_texto": true`;
  margem-mestra única com ajuste ótico.

## Por tipo de saída

**Modelo de imagem**: responda a construção declarada, não a
adjetivo. Monte o prompt nas seções [ESTILO] [CÂMERA] [LUZ E CLIMA]
[CENA POR CAMADAS] [PERSONAGEM] [OBJETOS] [COMPOSIÇÃO] [NEGATIVO],
com posições, tamanhos relativos e proibições nomeadas (flutuar,
tangência, dedo a mais, segunda luz, sombra para o lado errado,
escala impossível, texto inventado). Modelo pronto:
`templates/prompt-modelo-imagem.md`.

**Código (Rust/SVG/Canvas/shader)**: ordem de desenho = ordem de
profundidade; cada forma é caminho construído dos pontos declarados;
constantes nomeadas (`HORIZONTE_Y`, `ESCALA_FUNDO`, `ANGULO_LUZ`),
nenhum número mágico solto; contorno por profundidade (frente 7–8 px,
médio 4–5 px, fundo 0–2 px, cor tinta, nunca preto puro); alfa
composto em camada separada e aplicado uma vez; degradê seguindo a
forma, não a tela; recorte para textura dentro da silhueta.

**Animação e vídeo**: quadros-chave com ângulos declarados; easing
(entrada com overshoot, saída acelerando, ciclo vivo em seno de duas
frequências); arcos curvos; antecipação → ação → overshoot →
assentamento; pés ancorados enquanto o corpo se move; mesmo
personagem, estilo e qualidade do primeiro ao último quadro;
piscada esconde troca de expressão; olhos movem antes da cabeça,
cabeça antes do corpo. Sincronia com voz por tempos medidos de
palavra: evento visual de 0 a 40 ms depois do ataque da sílaba, nunca
antes; reação facial 120–250 ms depois da palavra que a provoca;
texto do tópico acende palavra a palavra com a voz, sem legenda
separada duplicando o mesmo texto.

## QA geométrico antes de entregar

Rode nesta ordem; qualquer "não" volta à etapa correspondente.

- [ ] Um horizonte só, na altura declarada? Escala e elipses
      coerentes com a profundidade de cada camada?
- [ ] Nada flutuando; todo contato com sombra de contato? Nenhuma
      tangência; toda sobreposição é oclusão clara?
- [ ] Silhueta se lê em preto sobre branco? Cada objeto é
      reconhecível pela primitiva e pela função das partes?
- [ ] Personagem: proporção do estilo, articulações para o lado
      certo, 5 dedos, pé com sola, peso corporal, olhar com alvo?
- [ ] Uma luz; sombra projetada oposta, no comprimento da elevação?
      Três valores por material; rim só onde a luz bate?
- [ ] Cena se lê em preto e branco; fundo sem o maior contraste,
      salvo a fonte de luz visível;
      véu aplicado a tudo de cada camada?
- [ ] Foco nº 1 óbvio em 1 segundo? Espelho horizontal não revela
      desequilíbrio? A 360 px de largura, rosto, gesto e texto
      continuam legíveis?
- [ ] Congelando em qualquer instante: nada descolado, flutuando ou
      tangenciando?

Ao corrigir um desenho existente, nomeie cada erro pelo nome da
regra ("tangência entre mão e copo", "sombra para o lado da luz",
"farol menor que o personagem na mesma profundidade") e corrija na
etapa dele. Erro com nome se corrige; "ficou estranho" não.

## Catálogo rápido de erros

| Sintoma | Causa | Conserto |
|---|---|---|
| Objeto flutua | sem âncora/sombra de contato | declarar âncora, oclusão de contato |
| Mão derretida | dedos como tubos iguais | palma-caixa, polegar na base, contar 5 |
| Personagem boneco | simetria, sem peso, pupila centrada | quadril deslocado, olhar com alvo |
| Cena "colagem" | cada objeto numa perspectiva | câmera única declarada |
| Fundo briga com a frente | contraste sem véu atmosférico | véu por camada, sem exceção |
| Sombra estranha | direção/comprimento sem conta | oposta à luz, comprimento pela elevação |
| Forma "bolha" | só arcos iguais, sem plano | alternar curva tensa e quebra, duas faces |
| Escala impossível | tamanho sem referência | medir contra humano/porta |
| Luz de flash | brilho no centro de tudo | brilho na direção da fonte declarada |
| Texto ilegível | elemento cruzando a caixa | caixa reservada como zona de exclusão |
| Porta é retângulo amarelo | fonte sem núcleo nem bloom | núcleo branco-quente + halo radial |
| Luz parece tapete | elipse de alfa uniforme | degradê radial sem borda |
| Reflexo parece escada | faixa sólida/opaca | só alfa baixo, alargando e sumindo |
| Personagem é buraco preto | silhueta sem valores | plano frio + luz no ombro + rim |
| Quarto parece maquete | planos sem encontro | faixas de oclusão parede/chão/teto |
| Feixe é triângulo de papel | polígono único | 3 camadas + poeira dentro |
| Cena parece slide | câmera parada | push-in de 3–4% por cena |
