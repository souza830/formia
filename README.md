# Formia — desenho geométrico preciso para IA

Skill e sistema universal para qualquer IA — modelo de imagem, agente
de código, animação procedural — desenhar **qualquer forma
geométrica, personagem, objeto e cena** com precisão de construção,
volume e realismo ilustrado.

O princípio: **IA não desenha por intuição; constrói por
especificação.** Antes de desenhar, ela declara em números a câmera,
o horizonte, a luz, o vento, a paleta, as camadas de profundidade e,
para cada elemento, caixa delimitadora, âncora no chão, primitiva
base, material e ordem de oclusão. Depois desenha obedecendo à
especificação e roda um QA geométrico antes de entregar.

Nasceu de três auditorias visuais reais de uma cena animada em Rust
(posicionamento, geometria, perspectiva, sincronização, realismo),
generalizadas para qualquer desenho — os relatórios originais estão em
[`examples/`](examples/) como exemplo do método de análise.

## O que tem aqui

```
skills/formia/
  SKILL.md                      núcleo operacional da skill
  references/
    manual-completo.md          geometria, anatomia, perspectiva,
                                luz, materiais e catálogo de erros
    iluminacao-reflexo-e-camera.md
                                queda de luz, bloom, feixe, reflexo
                                em chão/espelho, câmera em movimento
  templates/
    especificacao-cena.json     modelo de especificação para preencher
    prompt-modelo-imagem.md     prompt estruturado p/ modelo de imagem
  scripts/
    validar_especificacao.py    validador da especificação (só stdlib)
templates/prompt-mestre.md      bloco pronto p/ colar em qualquer IA
examples/                       especificação preenchida e os 3
                                relatórios que originaram o sistema
```

## Como usar

### Como skill de agente (Muse, Claude Code e compatíveis)

Copie a pasta `skills/formia/` para o diretório de
skills do seu agente. A skill dispara sozinha em pedidos de desenho,
ilustração, imagem, cena, personagem, objeto, animação e também na
análise/correção de erros visuais.

### Em qualquer outra IA (ChatGPT, Gemini, modelo de imagem…)

Cole o bloco de [`templates/prompt-mestre.md`](templates/prompt-mestre.md)
no início da conversa e descreva a cena no final. A IA é obrigada a
mostrar a especificação declarada antes de desenhar e a rodar o QA
antes de entregar.

### Validando uma especificação

```bash
python3 skills/formia/scripts/validar_especificacao.py \
  examples/especificacao-por-do-sol.json
```

O validador recusa campo ausente, vazio, de tipo errado ou fora da
faixa. Também avisa sobre elemento fora do canvas ou da margem, dentro
da caixa de texto, âncora longe da base e tangência provável entre
elementos. Exceções de propósito se declaram com `suspenso`, `sangra`,
`sob_texto` e `grupo` (detalhes na `SKILL.md`). O modelo em
`skills/formia/templates/` é recusado até ser preenchido.

### Testes do validador

```bash
python3 -m unittest discover tests
```

## As 10 regras de ouro

1. Declarar câmera, horizonte, luz, vento e paleta antes de desenhar.
2. Todo elemento tem caixa, âncora no chão, camada e primitiva.
3. Um horizonte, uma luz, um vento por cena.
4. Escala se mede contra humano (1,70 m) ou porta (2,10 m);
   profundidade muda tamanho, contraste, cor, contorno e nitidez —
   tudo junto, com véu atmosférico por camada.
5. Cilindro tem elipse e faixa em arco; esfera tem terminador; caixa
   fecha o vértice; membro afunila e tem junta.
6. Personagem tem esqueleto, peso corporal, olhar com alvo, 5 dedos
   e sola no pé.
7. Três valores por material + oclusão de contato + sombra projetada
   na direção e comprimento calculados.
8. Tangência proibida; flutuar proibido; detalhe antes da forma,
   proibido.
9. Texto tem caixa reservada; foco nº 1 óbvio em 1 segundo.
10. QA de silhueta, cinza, espelho, régua e celular antes de
    entregar. Erro encontrado volta à etapa dele — nunca se enfeita
    por cima.

## Licença

MIT — use, copie e adapte, inclusive comercialmente.
