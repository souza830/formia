# Manual de Precisão Geométrica para IA Desenhar Qualquer Cena

Sistema universal para uma IA (modelo de imagem, agente de código, ou
animação procedural em Rust/SVG/Canvas) desenhar **qualquer forma
geométrica, personagem, objeto e cena** com precisão, volume e
realismo ilustrado — sem depender de “intuição” nem de um personagem
específico.

Princípio central: **IA não desenha por inspiração; constrói por
especificação.** Toda cena é declarada antes em números — câmera,
horizonte, caixas, âncoras, ângulos, luz — e só depois desenhada.
Quem mede antes, erra pouco; quem desenha e depois corrige, erra sempre
nos mesmos lugares: mão, pé, contato com o chão, escala, tangência,
sombra e perspectiva.

---

## 1. Pipeline obrigatório (nesta ordem, sem pular etapa)

1. **Intenção em uma frase**: o que a cena comunica e qual é o foco nº 1.
2. **Câmera declarada**: altura, horizonte, lente, direção do olhar.
3. **Grade e composição**: terços, margens, caixa de texto (se houver),
   diagonais de leitura, espaço negativo.
4. **Mapa de profundidades**: fundo / médio / frente, com escala, véu
   atmosférico e nitidez de cada camada.
5. **Formas grandes**: silhuetas dos elementos principais como primitivas
   (caixa, cilindro, esfera, cone, prisma) com caixa delimitadora
   (bounding box) e âncora no chão.
6. **Construção**: eixos, linhas de centro, articulações, planos e
   seções transversais de cada forma.
7. **Volume**: três valores por material (luz, meio-tom, sombra) +
   oclusão de contato + sombra projetada.
8. **Materiais e detalhe**: textura, costura, dobra, reflexo — só depois
   que a forma grande está certa. Detalhe não conserta geometria.
9. **Luz e atmosfera finais**: rim light, véu, grão, vinheta.
10. **QA geométrico** (§14): silhueta, cinza, espelho, régua, contato.
    Se falhar, volta à etapa do erro — não “enfeita por cima”.

Regra de ouro: **80% da qualidade está nas etapas 2–7.** IA que começa
pelo detalhe (olho bonito, textura, brilho) e deixa a construção para
depois produz exatamente os erros clássicos: mão derretida, objeto
flutuando, escala impossível.

---

## 2. Sistema de coordenadas e medidas

### 2.1 Canvas e unidades
- Trabalhar sempre com canvas declarado. Referências deste manual:
  1920×1080 (horizontal), 1080×1920 (vertical), 1080×1080 (quadrado).
- Toda posição é dada em **pixels do canvas** e, quando útil, em
  porcentagem. Origem no canto superior esquerdo, x para a direita,
  y para baixo. Ângulo 0° = horizontal para a direita; positivo gira
  no sentido horário na tela (para baixo). Declarar a convenção uma vez
  e nunca misturar.
- Margem segura: 5% de cada lado (96 px em 1920). Nada importante fora
  dela, exceto fundo que sangra de propósito.

### 2.2 O que todo elemento precisa ter declarado
Para **cada** objeto, personagem ou forma, antes de desenhar:

| Campo | Exemplo | Por quê |
|---|---|---|
| Caixa delimitadora (x, y, largura, altura) | (640, 460, 220, 500) | Tamanho e lugar sem ambiguidade |
| Âncora | sola dos pés em (748, 955) | É o ponto que toca o mundo |
| Profundidade | frente / médio / fundo + escala | Perspectiva e atmosfera |
| Primitiva base | cilindro, caixa, esfera, cone, cápsula | Construção correta da forma |
| Eixo/orientação | inclinado 12° para a direita | Ângulo medido, não chutado |
| Material | tecido fosco, metal, vidro, pele | Luz e textura certas |
| Oclusão | na frente de X, atrás de Y | Ordem de desenho sem erro |

Elemento sem caixa e sem âncora é elemento que vai flutuar, mudar de
tamanho entre quadros ou colidir com outro.

### 2.3 Proporções e razões úteis
- Terços: linhas em 33,3% e 66,7% dos dois eixos. Foco principal perto
  de uma interseção, nunca no centro exato sem motivo.
- Razão áurea (1,618) para dividir massas grandes: céu/chão, fundo/
  personagem, texto/imagem.
- Escala de tamanhos relativos a um humano de referência (1,70 m):
  porta 2,10 m, mesa 0,75 m, cadeira 0,45 m de assento, xícara 0,09 m,
  carro 4,4×1,8×1,45 m, farol 15–40 m, árvore 4–12 m, casa térrea
  3,2 m de pé-direito. **Tudo se mede contra o humano ou contra a porta.**
- Se não há humano na cena, declarar um objeto-régua (porta, cadeira,
  poste) e derivar o resto dele.

---

## 3. Geometria das formas primitivas

Toda forma complexa é combinação de cinco primitivas. Quem domina as
cinco desenha qualquer objeto:

### 3.1 Caixa (paralelepípedo)
- Construir com 3 faces visíveis no máximo (frente, lado, topo ou base
  conforme a câmera). Arestas verticais permanecem verticais em
  perspectiva de 2 pontos; horizontais fogem para os pontos de fuga.
- Erro clássico: caixa com faces de tamanhos incompatíveis ou canto que
  não fecha. Conferir: os 3 eixos se encontram num único vértice.

### 3.2 Cilindro
- Corpo: dois lados paralelos ao eixo + elipses no topo e na base.
- **A elipse é a assinatura da perspectiva**: razão altura/largura da
  elipse = seno do ângulo de visão do plano. Perto do horizonte, elipse
  quase reta (razão 0,05–0,15); bem abaixo dele, 0,25–0,40.
- Faixa, listra ou rótulo ao redor do cilindro vira **arco**, nunca reta.
- Sombra do cilindro: faixa longitudinal escura no lado oposto à luz,
  terminador suave, brilho especular como faixa estreita no lado da luz.

### 3.3 Esfera
- Silhueta é círculo (ou elipse leve se achatada pela gravidade/lente).
- Volume vem só do degradê: ponto de luz deslocado para o lado da fonte,
  terminador curvo, luz refletida (bounce) fraca na parte inferior do
  lado da sombra. Cabeça, fruta, planeta, botão: tudo esfera com
  modificações.
- Erro clássico: brilho no centro (luz de flash frontal) quando a cena
  tem sol lateral. O brilho mora na direção da fonte declarada.

### 3.4 Cone
- Base elíptica, lados tangentes à elipse convergindo ao ápice.
  Telhado cônico, chapéu, montanha simplificada, feixe de luz.
- Feixe de luz é cone translúcido: degradê ao longo do eixo **e** nas
  bordas, pousando numa elipse de luz na superfície atingida.

### 3.5 Cápsula e tubo curvo
- Membros, galhos, cabos, caudas, cachecóis: eixo curvo (Bézier) com
  espessura que **afunila** ao longo do comprimento (base grossa, ponta
  fina). Espessura constante = mangueira; afunilamento = vida.
- Junta entre segmentos: esfera ou volume de transição no ponto de
  dobra (cotovelo, joelho, ombro). Tubo que dobra sem volume na junta
  lê como cano quebrado.

### 3.6 Curvas Bézier e silhueta
- Silhueta boa alterna curva longa e trecho quase reto; curva só de
  arcos iguais lê como bolha. Variar raio: trechos tensos (raio grande)
  e trechos de quebra (raio pequeno) onde há osso, quina ou tensão.
- Tangência proibida: dois contornos que apenas se tocam criam leitura
  ambígua. Ou sobrepõe com oclusão clara (≥12 px de avanço) ou afasta
  ≥24 px. Vale para cabeça×horizonte, mão×objeto, texto×prop, tudo.
- Simetria só onde o objeto é simétrico de verdade; quebrar com 2–5%
  de assimetria em tudo que é vivo ou natural.

---

## 4. Perspectiva e câmera

### 4.1 Declaração obrigatória
Antes de desenhar, escrever: altura da câmera (em relação ao assunto),
posição do horizonte (y em px), lente equivalente (24 mm = aberta e
distorcida; 35 mm = natural ampla; 50 mm = natural; 85 mm = retrato
comprimido), direção do olhar (frente, 3/4, perfil, plongée,
contra-plongée) e ponto de fuga principal.

### 4.2 Regras que não se quebram
1. **Um horizonte por cena.** Tudo que está na altura da câmera cruza o
   horizonte; o que está abaixo dele é visto de cima, acima, de baixo.
2. **Escala por profundidade**: tamanho aparente ∝ 1/distância. Declarar
   a escala de cada camada (ex.: fundo 0,32×, médio 0,62×, frente 1,0×)
   e derivar todos os tamanhos dela.
3. **Elipse coerente**: todos os círculos deitados no chão usam a razão
   de achatamento da sua profundidade (§3.2). Misturar razões é o erro
   que mais denuncia desenho falso.
4. **Vertical continua vertical** (exceto lente muito aberta ou câmera
   inclinada de propósito). Prédio, poste e farol não entortam.
5. **Encurtamento (foreshortening)**: membro apontando para a câmera
   encurta e engrossa; mão perto da lente fica maior que a cabeça se
   estiver perto de verdade. Não desenhar membro em direção à câmera
   com o comprimento de perfil.
6. **Oclusão conta a história da profundidade**: quem está na frente
   cobre quem está atrás, sempre, inclusive reflexo, sombra e feixe
   de luz. Gráfico de ênfase (seta, anel, texto) é a única exceção
   declarada.

### 4.3 Profundidade atmosférica (aérea)
Com a distância: contraste cai, saturação cai, cor puxa para a cor do
céu/névoa, contorno afina e some, detalhe some, borda suaviza.
Fórmula prática: cor_final = mistura(cor_objeto, cor_do_céu, véu),
com véu = 0% (frente), 12–18% (médio), 28–40% (fundo), 55%+ (muito
longe). Aplicar a **tudo** da camada, sem exceção — um objeto saturado
no fundo destrói a profundidade inteira.

---

## 5. Personagens — construção universal

### 5.1 Proporções por estilo (declarar uma e obedecer)
| Estilo | Altura em cabeças | Cabeça | Uso |
|---|---|---|---|
| Realista adulto | 7,5 | 13% | ilustração séria, conceito |
| Semi-realista | 5,5–6 | 17% | animação, jogo, editorial |
| Estilizado | 4–4,5 | 23% | mascote, explainer |
| Chibi/boneco | 2,7–3,2 | 32–37% | celular, infantil, fofo |

Dentro do estilo escolhido, as razões internas são fixas: ombros,
cintura, quadril, comprimento de braço (ponta do dedo no meio da coxa),
perna, pé. Mudar de proporção no meio da cena = trocar de personagem.

### 5.2 Esqueleto antes da pele
Desenhar nesta ordem: linha de gesto (curva da ação) → caixa torácica e
pelve como volumes inclinados em oposição → cabeça como crânio +
mandíbula → membros como cápsulas articuladas com junta marcada →
mãos e pés como formas próprias → roupa sobre o corpo → rosto →
cabelo como massa com planos.
- Articulações têm limites reais: cotovelo dobra para um lado só
  (0–145°), joelho idem, pescoço gira ~70° para cada lado, ombro é a
  junta mais livre. Membro dobrando ao contrário é o erro nº 1 de IA.
- Peso corporal: quadril deslocado para a perna de apoio, ombros
  contra-inclinados, um pé à frente. Personagem simétrico parado é
  manequim, não pessoa.
- Equilíbrio: a vertical do centro de massa cai dentro da base dos pés,
  ou a pose está caindo de propósito (corrida, salto, tropeço).

### 5.3 Mãos e pés (onde a IA mais erra)
- Mão: palma como caixa achatada, polegar nascendo da base do punho
  (não do meio da palma), 4 dedos com 3 falanges cada, comprimentos
  diferentes (médio maior), dedos agrupados em gestos simples com
  sulcos — nunca 5 tubos iguais. Contar os dedos no QA: são 5, sempre.
- Pé: cunha em perspectiva com calcanhar, arco e dedos; sapato com
  sola, biqueira e abertura. Elipse só para vista de cima declarada.
- Mão segurando objeto: dedos abraçam o volume do objeto, polegar do
  outro lado, objeto oclui parte dos dedos e é ocluído por outros.
  Objeto colado na palma sem dedo ao redor = erro.

### 5.4 Rosto
- Construção por planos: testa, maçãs, mandíbula; linha dos olhos a
  ~50% da altura da cabeça (realista) ou 55–60% (estilizado).
- Olhos: vão entre os olhos ≈ 1 largura de olho
  (≈ 2 larguras entre centros); íris parcialmente
  coberta pela pálpebra superior; brilho na direção da luz declarada.
- Nariz como prisma mínimo com sombra embaixo; boca com cantos em
  alturas levemente diferentes; orelha entre a linha dos olhos e a do
  nariz, do lado visível.
- Expressão é sistema modular: sobrancelha + pálpebra + boca combinam;
  emoção se lê primeiro na sobrancelha e na postura, depois na boca.
- Olhar tem alvo: pupila no canto + cabeça virada 10–15° + queixo.
  Personagem olhando “para nada” com pupila centrada lê como boneco.

### 5.5 Roupa e cabelo
- Roupa é volume sobre o corpo, com espessura, gola, punho, barra e
  dobras onde o corpo dobra (axila, cintura, cotovelo, joelho, virilha).
  Dobra nasce do ponto de tensão e some com a distância dele.
- Cabelo é massa com planos (topo iluminado, lateral em sombra),
  mechas com pontas em alturas diferentes, linha de nascimento
  irregular. Capacete liso com faixa de brilho = touca, não cabelo.
- Tecido ao vento obedece ao vento declarado da cena (§8), com onda de
  amplitude crescente da base fixa até a ponta livre.

---

## 6. Objetos — construção universal

Para qualquer objeto, responder antes de desenhar:
1. **De que primitivas ele é feito?** (xícara = cilindro + torus da
   alça; cadeira = caixas + cilindros; carro = duas caixas
   arredondadas + 4 cilindros; árvore = cone/cápsula do tronco +
   esferas achatadas da copa; casa = caixa + prisma do telhado.)
2. **Qual o tamanho real** contra o humano/porta de referência (§2.3)?
3. **Onde ele toca o mundo?** Base, sombra de contato, oclusão.
4. **Qual a função de cada parte?** Porta abre, roda gira no eixo,
   alça se segura, janela tem caixilho e vidro com reflexo. Parte sem
   função ou função sem parte = objeto falso.
5. **Material de cada parte** (§9): madeira tem veio na direção do
   comprimento; metal tem brilho estreito e duro; vidro tem reflexo e
   transparência com distorção leve; tecido tem dobra; pedra tem faceta.

Erros clássicos de objeto: roda elíptica sem motivo (perspectiva
errada), janela flutuando fora da parede, porta sem maçaneta nem
batente, cadeira com pernas de comprimentos diferentes, livro sem
lombada, garrafa com gargalo descentralizado, simetria perfeita em
objeto natural. Todos se evitam com a primitiva + função + contato.

---

## 7. Cenário e natureza

- **Terreno**: plano de chão com perspectiva (§4), cristas com picos
  assimétricos, encostas com duas faces (luz/sombra), caminho que
  estreita ao fugir para o horizonte.
- **Água**: espelho quebrado — reflexo alinhado na vertical da fonte,
  espalhamento crescente para a câmera, onda com espaçamento em
  perspectiva, espuma só onde encontra margem/rocha.
- **Céu**: degradê com a cor quente perto do horizonte e da fonte de
  luz; nuvem como massa volumétrica com topo iluminado, base em sombra
  dissolvida, escala em perspectiva; estrela só quando o céu escurece.
- **Vegetação**: tronco afunilando com galhos que afunilam mais; copa
  como 3–5 massas com luz no topo; grama em tufos de lâminas afuniladas
  e curvas, altura e densidade por profundidade, inclinada no vento.
- **Arquitetura**: pé-direito, porta e janela em escala humana,
  telhado com beiral e espessura, parede com base e topo definidos,
  sombra projetada coerente com a luz. Prédio sem porta em escala é
  maquete.
- **Clima e hora**: sol baixo = luz quente, sombra longa, céu em
  degradê; meio-dia = luz branca de cima, sombra curta; noite = fonte
  pontual com queda de intensidade; nublado = luz difusa sem sombra
  dura. Declarar hora e clima junto com a câmera.

---

## 8. Luz, sombra e vento — um sistema só

Declarar antes de desenhar: **uma luz principal** (direção, altura,
cor, dureza), **um preenchimento** (céu/ambiente), **um vento**
(direção e força) e **uma hora do dia**. Tudo na cena obedece aos
quatro, sem exceção silenciosa.

- Cada material recebe luz / meio-tom / sombra conforme o ângulo da
  sua superfície com a fonte. Terminador (fronteira luz-sombra) é
  suave em forma redonda, duro em forma facetada.
- **Oclusão de contato**: sombra curta e escura em todo encontro de
  superfícies. É o efeito que mais cola objeto no mundo.
- **Sombra projetada**: direção oposta à luz; comprimento =
  altura / tan(elevação do sol), estilizado para 0,6–1,2× a altura em
  cena ilustrada; borda abre e alfa cai com a distância; sombra cai
  sobre o chão em perspectiva (não é cópia achatada do objeto).
- **Rim light**: borda fina e quente só na silhueta voltada à fonte,
  com degradê. Largura constante ao redor de tudo = contorno disfarçado.
- **Reflexo especular**: ponto/faixa de brilho cuja posição depende da
  câmera e da fonte; metal e vidro têm brilho estreito e intenso,
  pele e tecido quase nenhum.
- Vento: cachecol, cabelo, roupa, grama, nuvem, fumaça, bandeira e
  onda da água respondem à mesma direção; pássaro e barco podem ir
  contra, mostrando esforço.

---

## 9. Cor e material

- Paleta fechada e declarada com função por cor: dominante ~60%,
  secundária ~25%, contraste ~10%, acento ~5%. Cor nova só com função
  nomeada.
- Valor antes de cor: a cena precisa se ler em preto e branco. Foco
  principal com o maior contraste local; fundo nunca tem o extremo
  mais claro nem o mais escuro da tela. Exceção: a fonte de luz
  visível (sol, janela, porta) pode ser o ponto mais claro.
- Temperatura: luz quente pede sombra fria e vice-versa. Sombra nunca
  é preto puro nem cinza neutro — é a cor do ambiente sem a luz direta.
- Saturação cai com a distância (§4.3) e na sombra; sobe na luz direta
  e no foco.
- Material se reconhece por: como reflete (fosco/brilhante), como
  dobra ou quebra, textura em escala certa (veio, trama, poro) com
  direção coerente com a forma. Textura em escala errada encolhe ou
  agiganta o objeto na leitura.

---

## 10. Composição

- Um foco nº 1, um nº 2, o resto apoia. Hierarquia por tamanho,
  contraste, cor, nitidez e olhar dos personagens apontando.
- Diagonais de leitura: olhar, braço, caminho, sombra e margem guiam o
  olho do foco 1 ao foco 2. Horizontal dura atravessando a cena para o
  olho; usar com intenção ou quebrar.
- Espaço negativo é forma: céu vazio em volta do assunto vale tanto
  quanto o assunto. Personagem olhando para a direita precisa de mais
  espaço à direita (espaço do olhar ≥ espaço atrás).
- Sobreposição cria profundidade: três planos se cobrindo em cascata
  leem mais fundo que dez elementos lado a lado sem se tocar.
- Moldura dentro da moldura (porta, janela, galho) só se ajudar o foco;
  elemento cortado pela borda precisa parecer cortado de propósito.
- Texto, quando existe, tem caixa reservada onde nenhum elemento da
  cena entra; margem-mestra única com ajuste ótico por letra.

---

## 11. Especificação de cena (formato que a IA deve preencher antes)

Preencher este esquema — em JSON, YAML ou texto estruturado — **antes**
de gerar qualquer imagem ou código de desenho. Campo vazio = decisão
que a IA vai chutar errado. Exceção de propósito se
declara no elemento, nunca se presume: `"suspenso": true` (não toca o
chão; dispensa `ancora_chao`), `"sangra": true` (sai do quadro ou da
margem), `"sob_texto": true` (corpo ou fundo atrás do texto, nunca
rosto nem ação) e `"grupo": "nome"` (peças repetidas, como tijolos, que
podem se tocar entre si).

```json
{
  "intencao": "frase única: o que a cena comunica",
  "canvas": {"largura": 1920, "altura": 1080, "margem_segura": 96},
  "camera": {
    "altura": "peito do personagem",
    "horizonte_y": 668,
    "lente_mm": 35,
    "direcao": "3/4 leve para a direita",
    "ponto_de_fuga": [1180, 668]
  },
  "luz": {
    "principal": {"direcao": "direita, baixa", "elevacao_graus": 14,
                  "cor": "#FFC53D", "dureza": "suave"},
    "preenchimento": {"fonte": "ceu azul-violeta", "intensidade": 0.35},
    "hora": "por do sol", "clima": "limpo"
  },
  "vento": {"direcao": "direita para esquerda", "forca": "media"},
  "paleta": {
    "dominante": "#26335E", "secundaria": "#00A6A6",
    "contraste": "#FFF3D6", "acento": "#FF5A5F"
  },
  "camadas": [
    {"nome": "fundo", "escala": 0.32, "veu_atmosferico": 0.35,
     "contorno_px": 0},
    {"nome": "medio", "escala": 0.62, "veu_atmosferico": 0.15,
     "contorno_px": 4},
    {"nome": "frente", "escala": 1.0, "veu_atmosferico": 0.0,
     "contorno_px": 7}
  ],
  "elementos": [
    {
      "nome": "personagem principal",
      "caixa": [640, 462, 220, 493],
      "ancora_chao": [748, 955],
      "camada": "frente",
      "primitivas": ["esfera cranio", "capsula tronco", "capsulas membros"],
      "proporcao": "chibi 3 cabecas",
      "pose": "peso na perna esquerda, braco direito apontando -13 graus",
      "olhar_alvo": [1380, 600],
      "materiais": ["pele fosca", "tecido turquesa", "cachecol coral"],
      "oclusao": "na frente da colina, atras da grama da frente"
    }
  ],
  "texto": {"caixa_reservada": [112, 84, 898, 346], "margem_mestra_x": 112},
  "proibido": ["tangencia", "objeto flutuando", "segunda fonte de luz",
               "sombra para o lado da luz", "dedo a mais"]
}
```

## 12. Prompt mestre para modelo de imagem

Estrutura para preencher com a especificação da §11. Modelo de imagem
responde melhor a **construção declarada** do que a adjetivo solto
(“lindo, detalhado, perfeito” não desenha nada).

```text
[ESTILO] ilustracao vetorial semi-realista, formas construidas com
volume, contorno limpo variando por profundidade, paleta fechada:
[paleta com funcoes].

[CAMERA] camera na altura de [altura], horizonte a [y]% da altura,
lente [mm]mm, vista [direcao], um unico ponto de fuga em [posicao].

[LUZ E CLIMA] [hora], luz principal vindo de [direcao] a [graus] graus
de elevacao, cor [cor]; preenchimento frio do ceu; sombras projetadas
para [direcao oposta], longas e suaves; oclusao de contato em tudo que
toca o chao; vento de [direcao] afetando roupa, cabelo e vegetacao.

[CENA POR CAMADAS] Fundo (escala [x], veu atmosferico [x]%): [elementos
com posicao e tamanho]. Plano medio: [elementos]. Primeiro plano:
[elementos]. Cada objeto com base apoiada, sombra de contato e escala
coerente com a profundidade.

[PERSONAGEM] proporcao [estilo, n cabecas], pose [descricao com
angulos], peso corporal na perna [lado], olhar dirigido a [alvo],
maos anatomicamente corretas com 5 dedos, pes em perspectiva com sola,
roupa com dobras nos pontos de flexao, cabelo como massa com planos.

[OBJETOS] cada objeto construido de primitivas corretas: cilindro com
elipses e faixas em arco, caixa com 3 faces coerentes, esfera com
terminador na direcao da luz; escala real contra [humano/porta].

[COMPOSICAO] foco principal em [posicao nos tercos], diagonal de
leitura de [A] para [B], espaco negativo em [regiao], nenhum elemento
tangenciando outro, caixa de texto reservada livre em [regiao].

[NEGATIVO] sem objeto flutuando, sem sombra para o lado errado, sem
dedo a mais ou a menos, sem membro dobrando ao contrario, sem segunda
fonte de luz, sem horizonte duplicado, sem escala impossivel, sem
tangencia, sem texto inventado, sem marca d'agua.
```

## 13. Desenho por código (Rust, SVG, Canvas, shader)

- Ordem de desenho = ordem de profundidade: céu → fundo → médio →
  sombras projetadas → frente → oclusão de contato → partículas →
  texto/interface. Nunca desenhar frente antes do fundo “para ajustar”.
- Cada forma é um caminho (path) construído dos pontos declarados na
  especificação; número mágico solto no código é defeito esperando
  acontecer. Constantes nomeadas: `HORIZONTE_Y`, `ESCALA_FUNDO`,
  `ANGULO_LUZ`.
- Contorno por profundidade: frente 7–8 px, médio 4–5 px, fundo 0–2 px
  ou cor da própria forma escurecida. Contorno sempre da cor tinta da
  paleta, nunca preto puro.
- Alfa se compõe em camada separada e se aplica uma vez (nuvem, halo,
  feixe, vinheta). Alfa empilhado em degraus cria anel e borda falsa.
- Degradê segue a forma: linear ao longo do eixo do cilindro, radial
  na esfera, ao longo do feixe de luz. Degradê genérico de tela inteira
  achata tudo.
- Recorte (clip) para textura e sombra dentro da silhueta; máscara para
  véu atmosférico por camada.
- Animação: quadros-chave com ângulos declarados, interpolação com
  easing (entrada `back.out`, saída `power2.in`, ciclo vivo em seno de
  duas frequências), arcos de movimento curvos, antecipação e
  assentamento em toda ação, pés ancorados enquanto o corpo se move.
- Sincronia com voz: tempos de palavra medidos por alinhamento, não
  estimados; evento visual de 0 a 40 ms depois do ataque da sílaba,
  nunca antes; reação facial 120–250 ms depois da palavra que a provoca.
- Performance: cache de glifo e de camada estática, paralelizar quadros,
  reusar buffers. Precisão não pode custar 10× o tempo de render.

## 14. QA geométrico — checklist de perfeição

Rodar em toda cena, nesta ordem. Qualquer “não” volta para a etapa
correspondente do pipeline (§1).

**Espaço**
- [ ] Um horizonte só, na altura declarada?
- [ ] Escala de cada camada coerente com a profundidade?
- [ ] Elipses de chão com a razão certa para a profundidade?
- [ ] Nenhum objeto flutuando; todo contato tem sombra de contato?
- [ ] Nenhuma tangência; toda sobreposição é oclusão clara?

**Forma**
- [ ] Silhueta se lê em preto sobre branco?
- [ ] Cada objeto é reconhecível pela primitiva e pela função das partes?
- [ ] Cilindro com faixa em arco; caixa com vértice fechado; esfera com
      terminador na direção da luz?
- [ ] Personagem: proporções do estilo, articulações dobrando para o
      lado certo, 5 dedos, pé com sola, peso corporal, olhar com alvo?

**Luz e cor**
- [ ] Uma luz principal; sombra projetada para o lado oposto, no
      comprimento coerente com a elevação?
- [ ] Três valores por material; rim só na silhueta voltada à luz?
- [ ] Cena se lê em preto e branco; fundo sem o maior contraste,
      salvo a fonte de luz visível?
- [ ] Véu atmosférico aplicado a tudo de cada camada, sem exceção?

**Composição e acabamento**
- [ ] Foco nº 1 óbvio em 1 segundo; diagonal de leitura funciona?
- [ ] Espelho horizontal não revela desequilíbrio nem erro de gesto?
- [ ] Frame a 360 px de largura: rosto, gesto e texto legíveis?
- [ ] Congelar em qualquer instante: nada descolado, nada flutuando,
      nada tangenciando?

### Catálogo rápido de erros (sintoma → causa → conserto)
| Sintoma | Causa | Conserto |
|---|---|---|
| Objeto flutua | sem âncora/sombra de contato | declarar âncora, oclusão de contato |
| Mão derretida | dedos como tubos iguais | palma-caixa, polegar na base, contar 5 |
| Personagem boneco | simetria, sem peso, pupila centrada | quadril deslocado, olhar com alvo |
| Cena “colagem” | cada objeto numa perspectiva | câmera única declarada (§4) |
| Fundo briga com frente | contraste/saturação sem véu | véu atmosférico por camada |
| Sombra estranha | direção/comprimento sem conta | oposta à luz, comprimento pela elevação |
| Forma “bolha” | só arcos iguais, sem plano | alternar curva tensa e quebra, 2 faces |
| Escala impossível | tamanho sem referência | medir contra humano/porta |
| Luz de flash | brilho no centro de tudo | brilho na direção da fonte declarada |
| Texto ilegível | elemento cruzando a caixa | caixa reservada como zona de exclusão |

## 15. Regras de ouro (resumo para colar no prompt do agente)

1. Declarar câmera, horizonte, luz, vento e paleta antes de desenhar.
2. Todo elemento tem caixa, âncora no chão, camada e primitiva.
3. Um horizonte, uma luz, um vento por cena.
4. Escala se mede contra humano ou porta; profundidade muda tamanho,
   contraste, cor, contorno e nitidez — tudo junto.
5. Cilindro tem elipse e faixa em arco; esfera tem terminador; caixa
   fecha o vértice; membro afunila e tem junta.
6. Personagem tem esqueleto, peso, olhar com alvo, 5 dedos e sola.
7. Três valores por material + oclusão de contato + sombra projetada
   na direção e comprimento calculados.
8. Tangência proibida; flutuar proibido; detalhe antes da forma,
   proibido.
9. Texto tem caixa reservada; foco nº 1 óbvio em 1 segundo.
10. QA de silhueta, cinza, espelho, régua e celular antes de entregar.
    Erro encontrado volta à etapa dele — nunca se enfeita por cima.
