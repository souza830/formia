# Changelog

## Não lançado

- Corrigida a distância entre os olhos no manual: 1 largura de olho é o
  vão entre eles, não a distância entre centros.
- Sincronia com voz: evento visual de 0 a 40 ms depois da sílaba. A
  regra anterior (±40 ms, nunca antes) se contradizia.
- Fonte de luz visível pode ser o ponto mais claro do fundo.
- Corrigido o caminho do manual no prompt mestre.
- `validar_especificacao.py`, mais rigoroso: recusa campo vazio, tipo
  errado, valor fora da faixa e intenção com o texto do modelo; confere
  caixa de texto, margens verticais, âncora horizontal, e tangência
  pelo canto e entre camadas. Especificações antes aceitas podem falhar.
- Exceções declaradas no elemento: `suspenso` (não toca o chão),
  `sangra` (sai do quadro), `sob_texto` (atrás do texto) e `grupo`
  (peças repetidas que podem se tocar entre si).
- Exemplo de especificação preenchida, testes e GitHub Actions.

## 1.1.0 — 2026-12-25

Lições de iluminação, reflexo, ângulo e perspectiva validadas
produzindo vídeos reais (cena de pôr do sol e vídeo dark vertical):

- Nova referência `iluminacao-reflexo-e-camera.md`: queda radial de
  luz, núcleo estourado e bloom da fonte, feixe volumétrico em 3
  camadas com poeira, piscina de luz em degradê radial, reflexo da
  fonte e do personagem no chão polido, brilho diagonal de
  espelho/vidro com bevel, oclusão de contato em faixas, silhueta
  com três valores, push-in de câmera de 3–4% por cena, ângulo do
  dedo separado do ângulo do braço, retrato simbólico por batida.
- SKILL.md ganha a seção "Luz e reflexo na prática" e 7 anti-padrões
  novos no catálogo de erros (porta-retângulo, luz-tapete,
  reflexo-escada, personagem-buraco, quarto-maquete, feixe-papel,
  cena-slide).

## 1.0.0 — 2026-12-25

Primeira versão pública: pipeline de construção por especificação,
cinco primitivas, perspectiva e câmera declaradas, personagem e
objetos universais, sistema de luz único, especificação de cena em
JSON com validador, prompt mestre e manual completo. Originada de
três auditorias visuais reais (em `examples/`).
