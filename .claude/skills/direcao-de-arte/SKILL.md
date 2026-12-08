---
name: direcao-de-arte
description: Criar e criticar designs visuais com olhar de diretor de arte — cartazes, capas, identidade visual, peças para redes, apresentações, páginas, moodboards e direção visual de filmes. Use quando a pessoa pedir um design bonito, uma identidade, uma paleta, tipografia, composição, layout, moodboard, conceito visual, ou quiser saber por que um design "não está bom" e como melhorar.
---

# Direção de arte

Objetivo: design com intenção. Cada escolha de cor, fonte, espaço e imagem precisa servir a uma ideia, não a um enfeite.

## Fluxo de trabalho

1. **Briefing** (pergunte só o que faltar): o que é a peça, para quem, onde vai aparecer (tamanho e meio), a mensagem principal, o tom em 3 adjetivos, as referências, e o que já existe (logo, cores, fontes).
2. **Conceito**: uma frase com a ideia visual. Ex.: "a memória como papel que se desfaz: textura, bordas rasgadas, tons sépia que somem no branco". Proponha 2 ou 3 conceitos diferentes antes de executar.
3. **Sistema visual**: paleta, tipografia, grid, tratamento de imagem e elementos gráficos.
4. **Execução**: a peça no meio certo:
   - página ou peça visual: publique como artifact;
   - peça editável: use o conector Canva;
   - imagem: use a skill `image-generation` ou o conector Boia;
   - vídeo: use `onetake`, `lemo-opuscar` ou `gbro-collage-broll`.
5. **Crítica e refinamento**: aplique o checklist e corrija antes de entregar.

## Fundamentos

**Hierarquia**
- Uma coisa é lida primeiro, sem disputa. Defina a ordem de leitura: 1, 2, 3.
- Crie contraste de tamanho com coragem: o título deve ter 3 a 5 vezes o tamanho do texto, não 1,3.
- Use no máximo 3 níveis de importância por peça.

**Composição**
- Grid: 12 colunas para web, 4 a 6 para impressos, e margens generosas.
- Espaço negativo é um elemento, não sobra. Na dúvida, aumente o respiro.
- Alinhe tudo a alguma linha. Elementos "quase alinhados" parecem erro.
- Use tensão de propósito: assimetria, corte de imagem na borda, escala inesperada.
- Proximidade: o que é relacionado fica junto e o que não é fica separado (Gestalt).

**Tipografia**
- No máximo 2 famílias: uma para títulos (com personalidade) e uma para texto (legível).
- Combinações seguras: serifa expressiva com sem serifa neutra, ou uma família só com pesos bem contrastantes.
- Texto corrido: 45 a 75 caracteres por linha, entrelinha entre 1,4 e 1,6, alinhado à esquerda.
- Títulos grandes pedem entrelinha apertada (1,0 a 1,15) e ajuste de kerning.
- Fontes gratuitas recomendadas: Inter, Manrope, DM Sans, Fraunces, Playfair Display, Cormorant, Space Grotesk, IBM Plex, Libre Caslon e Syne.

**Cor**
- Regra 60-30-10: dominante, secundária e destaque.
- Defina a paleta com códigos hex e funções (fundo, texto, destaque, apoio).
- Contraste de texto: mínimo 4,5:1, ou 3:1 para títulos grandes (WCAG).
- Fuja do "azul genérico de tecnologia" e de gradientes roxos sem motivo.
- Busque paletas na história da arte. Ex.: os ocres e vermelhos do barroco, os azuis e rosas de Tarsila, as cores primárias da Bauhaus. Use a skill `historia-da-arte`.

**Imagem**
- Um tratamento consistente: mesma luz, mesma temperatura, mesmo grão ou filtro.
- Recorte com intenção: corte apertado dá tensão e intimidade; plano aberto dá contexto e solidão.
- Imagem e texto não competem: coloque o texto onde a imagem tem respiro, ou use uma faixa ou sobreposição.

## Moodboard

Ao montar um moodboard, organize em:
1. palavras-chave (3 a 5);
2. paleta (5 a 7 cores com hex);
3. tipografia (exemplo de título e de texto);
4. referências de imagem (fotografia, arte, cinema), com o porquê de cada uma;
5. texturas e elementos gráficos;
6. o que **não** é ("não é: corporativo, infantil, neon").

## Direção de arte para cinema

Para quem combina com a skill `roteiro`:
- **Paleta por ato ou personagem**: a cor muda conforme o arco. Ex.: o mundo frio do 1º ato ganha calor no 3º.
- **Cenografia e figurino** contam a história: objetos revelam passado, classe e conflito.
- **Proporção de tela**: 2.39:1 para épico e paisagem; 1.85:1 como padrão; 4:3 para intimidade, nostalgia e confinamento.
- **Referências pictóricas**: Hopper (solidão urbana), Vermeer (luz de janela), Caravaggio (claro-escuro), Friedrich (sublime). Descreva a luz e a cor, não só o nome.

## Checklist de crítica

- [ ] Em 3 segundos, sei o que é e o que fazer.
- [ ] A hierarquia é clara e não há dois elementos disputando o primeiro lugar.
- [ ] Tudo está alinhado a um grid.
- [ ] Há espaço negativo suficiente.
- [ ] No máximo 2 fontes, com pesos e tamanhos com contraste real.
- [ ] A paleta é coerente e os contrastes passam no WCAG.
- [ ] O conceito é reconhecível: a peça não poderia ser de qualquer outra marca ou tema.
- [ ] Os detalhes estão resolvidos: viúvas e órfãs, kerning de títulos, imagens com boa resolução.
- [ ] Funciona no tamanho real (miniatura no celular, cartaz a 3 metros).

Ao criticar o design de alguém, aponte primeiro o que funciona. Depois liste até 5 problemas por ordem de impacto, cada um com a correção concreta ("aumentar o título de 32 para 72 px", "trocar #888 por #555 no texto").
