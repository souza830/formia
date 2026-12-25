# Iluminação, reflexo e câmera — lições de produção

Descobertas validadas produzindo vídeos reais (cena de pôr do sol em
Rust e vídeo dark vertical 9:16). Cada regra aqui nasceu de um erro
visível numa versão anterior e do conserto que funcionou. Use junto
com o manual completo; este arquivo é o aprofundamento de luz,
reflexo, ângulo e perspectiva aplicada.

## 1. A luz tem queda, não é um interruptor

Erro original: parede inteira num tom só e porta como retângulo
amarelo chapado. A cena lia como colagem porque a luz não enfraquecia
com a distância.

Conserto que funcionou, nesta ordem:

1. **Queda radial a partir da fonte**: degradê radial centrado na
   porta/janela/sol, alfa ~0,40 no centro caindo a 0 na borda, raio
   cobrindo 60–80% da largura da cena. Aplicado sobre parede e chão.
2. **Gradiente frio oposto**: do lado longe da fonte, degradê linear
   azul-violeta escurecendo (alfa até ~0,55 na borda). Luz quente pede
   sombra fria — a oposição de temperatura é o que cria profundidade
   em cena escura.
3. **Núcleo estourado**: dentro da abertura da fonte, o centro é
   branco-quente (`#FFF7DC`) degradando para a cor da luz na borda.
   Fonte de luz de verdade estoura no meio; retângulo de cor uniforme
   lê como papel colado.
4. **Bloom em camadas**: halo radial grande e fraco ao redor da
   fonte, composto uma vez com alfa. Sem bloom, a fonte parece
   recortada; com bloom demais, vira névoa. Um halo, alfa de pico
   ≤0,40.
5. **Painéis e superfícies captando degradê**: parede com painéis,
   molduras e rodapé em dois tons (linha clara de um lado, escura do
   outro) mostra a direção da luz sem precisar de textura.

## 2. Feixe volumétrico sem borda dura

Erro original: um único polígono translúcido da porta até o chão —
lia como triângulo de papel.

Conserto: **três camadas do mesmo feixe**, cada uma mais larga e mais
fraca (ex.: expansão 150px/alfa 0,16×, 80px/0,30×, 0px/0,55× do alfa
base). A soma cria borda dissolvida. Poeira suspensa dentro do feixe
(pontos pequenos derivando devagar, brilho oscilando) vende o volume
mais que o próprio polígono: 40–60 partículas, alfa 0,15–0,60,
deriva contrária ao vento declarado ou lenta para um lado só.

Piscina de luz no chão segue a mesma lei: **degradê radial**, nunca
elipse de alfa uniforme — elipse dura lê como tapete.

## 3. Reflexo no chão polido

Dois reflexos diferentes, duas receitas:

**Reflexo da fonte de luz (coluna de luz):** faixas horizontais
empilhadas do ponto de contato em direção à câmera, cada faixa mais
larga, mais espaçada e mais fraca que a anterior (perspectiva +
queda), com leve tremulação lateral senoidal. Alfa de pico ~0,20
caindo a ~0,02. **Erro aprendido:** faixa sólida/opaca vira escada
desenhada no chão. Só alfa baixo, sem linha sólida por baixo.

**Reflexo de personagem/objeto:** desenhar a silhueta numa camada
separada, inverter na vertical, achatar para ~0,52 da altura a partir
da sola, alfa ~0,24, e **quebrar com faixas da cor do chão** por cima
(4–12px, crescendo com a distância) para simular piso que não é
espelho perfeito. Reflexo sem quebra lê como cópia colada; reflexo
quebrado lê como superfície.

Regra geral: reflexo é sempre mais escuro, mais frio e menos
saturado que o original, e some com a distância. Reflexo tão vivo
quanto o objeto destrói o chão.

## 4. Espelho e vidro

- Reflexo dentro do espelho: mesma silhueta, menor, alfa ~0,7,
  postura levemente diferente (cabeça mais baixa = distorção
  emocional), tremulação de poucos pixels se a cena pede instabilidade.
- **Brilho diagonal do vidro por cima do reflexo**: duas faixas
  translúcidas inclinadas (alfa 0,07–0,10, azul-claro). É a faixa que
  diz "isto é vidro", não o reflexo.
- Moldura com bevel: linha clara no topo, linha da cor da luz no lado
  voltado à fonte, sombra no lado oposto. Moldura de cor única lê
  como retângulo desenhado.
- Rachadura nasce de um ponto de impacto e irradia com comprimentos
  variados; impacto tem núcleo claro pequeno.

## 5. Oclusão de contato em faixas

Além da sombra sob os pés, todo encontro de planos ganha faixa de
degradê escuro: parede/chão (90px, alfa até 0,55 junto ao chão),
teto/parede (120px, alfa até 0,50 junto ao teto), atrás de móvel,
sob prateleira. Sem essas faixas o quarto parece maquete de papel;
com elas, os planos se encontram de verdade. É o efeito mais barato
e mais forte de realismo em interior.

## 6. Silhueta com volume (personagem escuro não é recorte preto)

Erro original: personagem 100% preto contra fundo escuro — sumia e
lia como buraco na cena.

Receita mínima de três valores mesmo em silhueta:

1. Base quase preta, nunca preto puro (`#05070D` em cena azulada).
2. **Plano frio** no lado oposto à luz: polígono azul-acinzentado
   alfa ~0,55 cobrindo 1/3 do tronco — é o preenchimento do céu/
   ambiente batendo no corpo.
3. **Luz pousando**: elipse quente de alfa baixo (0,16–0,20) no ombro
   e topo da cabeça do lado da fonte.
4. **Rim** só na borda voltada à fonte, 5–7px, com degradê (duas
   passadas: larga e fraca, fina e clara).
5. Um fio de luz numa dobra de roupa ou costura para separar braço
   de tronco quando os dois são escuros.

## 7. Ângulo, perspectiva e câmera em movimento

- **Perspectiva de 1 ponto para interior**: parede do fundo como
  retângulo, laterais e chão como polígonos fugindo para um ponto de
  fuga declarado (ex.: centro do horizonte). Tábuas/painéis do chão
  são linhas do primeiro plano convergindo para a base da parede —
  espaçamento igual no fundo, aberto na frente.
- **Câmera nunca parada**: push-in lento dentro de cada cena
  (zoom 1,00 → 1,035 ao longo da fala), texto fora do zoom. Parada
  total lê como slide; zoom rápido lê como erro. 3–4% por cena é o
  ponto.
- **Ângulo do gesto calculado**: braço apontando usa o ângulo
  ombro→alvo medido (ex.: −13°), e o dedo indicador usa o ângulo
  mão→alvo (ex.: −8°) — são ângulos diferentes e trocar um pelo
  outro faz o personagem apontar para o vazio.
- **Olhar com alvo em três peças**: pupila deslocada + cabeça virada
  10–15° + queixo acompanhando. Só pupila lê como boneco.
- **Reação depois da palavra**: expressão muda 120–250ms depois da
  palavra que a provoca, escondida numa piscada quando possível.
  Reação simultânea ou atrasada demais lê como robô.
- **Retrato simbólico por batida**: cada ideia da narração ganha um
  objeto/ação desenhado que nasce na palavra certa (a pessoa some na
  porta, o espelho racha, o ciclo gira) e vive 0,45–0,65s de ênfase.
  É o que separa vídeo construído de imagem genérica com legenda.

## 8. Texto em cena escura

- Caixa de texto reservada no topo (ex.: y 180–740 em 1080×1920);
  nenhum elemento da cena entra nela, nem nuvem, nem feixe.
- Palavra apaga em ~38% de alfa e acende a 100% quando a voz fala,
  com pulso curto; sem legenda separada duplicando o mesmo texto.
- Cor com função: creme = narração, coral = perigo/erro, ouro =
  verdade/revelação. Trocar a função no meio confunde sem o
  espectador saber por quê.
- Sombra do texto deslocada para o lado oposto da luz da cena, alfa
  baixo — texto também obedece à luz declarada.

## 9. Anti-padrões aprendidos (sintoma → conserto)

| Sintoma | Causa | Conserto |
|---|---|---|
| Porta/janela é retângulo amarelo | fonte sem núcleo nem bloom | núcleo branco-quente + halo radial |
| Luz parece tapete no chão | elipse de alfa uniforme | degradê radial, sem borda |
| Reflexo parece escada | faixa sólida/opaca | só alfa baixo, alargando e sumindo |
| Personagem é buraco preto | silhueta sem valores | plano frio + luz no ombro + rim |
| Quarto parece maquete | planos sem encontro | faixas de oclusão parede/chão/teto |
| Feixe parece triângulo de papel | polígono único | 3 camadas + poeira dentro |
| Espelho parece quadro | sem brilho de vidro | faixa diagonal translúcida + bevel |
| Cena parece slide | câmera parada | push-in de 3–4% por cena |
| Apontar para o vazio | ângulo do dedo = ângulo do braço | medir mão→alvo separado |
| Fundo briga com o texto | elemento na caixa de texto | caixa reservada como exclusão |

## 10. QA de luz e reflexo (rodar antes de entregar)

- [ ] A luz enfraquece com a distância em parede, chão e corpo?
- [ ] A fonte tem núcleo mais claro que a borda e bloom sem névoa?
- [ ] Todo reflexo é mais escuro/frio que o original e some longe?
- [ ] Nenhuma faixa de reflexo sólida; nenhuma elipse de luz dura?
- [ ] Silhueta tem plano frio, luz pousando e rim só do lado certo?
- [ ] Encontros de plano têm oclusão de contato?
- [ ] Vidro/espelho tem brilho diagonal e moldura com bevel?
- [ ] Câmera se move devagar; texto fora do zoom e da cena?
- [ ] Congelando em qualquer quadro: a luz continua vindo de um
      lugar só?
