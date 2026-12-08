---
name: roteiro
description: Escrever, estruturar e revisar roteiros de cinema, curtas, séries, documentários e vídeos narrativos. Use quando a pessoa pedir roteiro, argumento, sinopse, logline, escaleta, tratamento, storyboard, arco de personagem, diálogo, cena, sequência, estrutura em atos ou "ideia de filme", ou quiser analisar e melhorar um roteiro existente.
---

# Roteiro

Objetivo: transformar uma ideia em história filmável. Tudo no roteiro precisa ser algo que se **vê** ou se **ouve**. Se não dá para filmar, não entra.

## Fluxo de trabalho

Siga as etapas em ordem. Mostre o resultado de cada uma e peça aprovação antes de ir para a próxima. Se a pessoa já tiver uma etapa pronta, comece da seguinte.

1. **Perguntas iniciais** (no máximo 5, só as que faltarem): formato e duração, gênero e tom, público, referências (filmes, diretores), restrições de produção (orçamento, locações, elenco), idioma.
2. **Logline**: uma frase com protagonista + desejo + obstáculo + o que está em jogo.
   - Modelo: "Quando [incidente], [protagonista com uma falha] precisa [objetivo] antes que [consequência]."
   - Ofereça 3 versões com ângulos diferentes.
3. **Premissa e tema**: a pergunta que o filme faz (ex.: "o perdão é possível sem esquecer?"). O tema não aparece em diálogo, aparece nas escolhas dos personagens.
4. **Personagens**: para cada personagem principal, defina:
   - desejo (o que quer, externo) e necessidade (o que precisa, interno);
   - ferida ou mentira em que acredita;
   - contradição que o torna humano;
   - voz: vocabulário, ritmo, o que nunca diria.
5. **Estrutura**: escolha a que serve à história, sem forçar.
6. **Escaleta**: lista numerada de cenas. Cada uma com local, tempo, quem está, o que muda e o conflito. **Toda cena precisa virar algo**: se nada muda, corte ou funda com outra.
7. **Tratamento** (opcional): a escaleta em prosa, no presente.
8. **Roteiro formatado**.
9. **Revisão** com o checklist no fim deste arquivo.

## Estruturas

| Estrutura | Quando usar | Marcos |
|---|---|---|
| Três atos | Padrão para longas e curtas narrativos | Incidente (~10%), virada 1 (~25%), ponto médio (~50%), crise / tudo perdido (~75%), clímax, resolução |
| Jornada do herói | Aventura, transformação, fantasia | Mundo comum, chamado, recusa, mentor, travessia, provações, provação suprema, recompensa, retorno |
| Save the Cat (15 beats) | Cinema comercial, gênero | Imagem de abertura, tema declarado, catalisador, debate, entrada no 2º ato, história B, diversão e jogos, ponto médio, os vilões se aproximam, tudo perdido, noite escura, entrada no 3º ato, final, imagem final |
| Kishōtenketsu | Histórias contemplativas e sem antagonista | Introdução, desenvolvimento, reviravolta, conciliação |
| Curta (até 15 min) | Curtas | Uma situação, uma virada, um final que ressignifica. Pouco cenário, poucos personagens |
| Documentário | Não-ficção | Pergunta central, personagens reais com desejo, cenas observacionais, entrevistas como contraponto, não como muleta, arco de descoberta |
| Série | TV e streaming | Arco da temporada + arco do episódio. Teaser, atos com ganchos, cliffhanger. Bíblia com mundo, personagens e temporadas futuras |

Referência de tempo: 1 página de roteiro formatado ≈ 1 minuto de tela.

## Formatação (padrão master scenes)

```
INT. COZINHA DA CASA DE ANA - NOITE

Luz amarela de uma lâmpada sem lustre. ANA (40), avental sujo
de farinha, amassa a massa com mais força do que precisa.

O telefone vibra sobre a mesa. Ela olha. Não atende.

                         ANA
               (sem se virar)
          Se for ele, eu não estou.

LUCAS (12) entra, pega o telefone, lê a tela.

                         LUCAS
          É a vó.

Ana para. As mãos ficam presas na massa.

CORTA PARA:
```

Regras:
- Cabeçalho de cena: `INT.` ou `EXT.`, local, ` - DIA` / `NOITE` / `CONTÍNUO`, em maiúsculas.
- O nome do personagem vai em MAIÚSCULAS na primeira aparição, com a idade entre parênteses.
- Ação no presente, em parágrafos de no máximo 3 ou 4 linhas. Só o que a câmera vê e o microfone ouve.
- Rubrica (parentético) só quando o sentido mudaria sem ela.
- Evite indicar câmera ("close em…"). Sugira pelo parágrafo: uma linha isolada = um plano.
- `V.O.` para narração, `O.S.` para voz fora de quadro.
- Para gerar um arquivo, use o formato Fountain (`.fountain`). Ele é texto puro e abre no Highland, no Final Draft e no WriterSolo.

## Diálogo

- Subtexto: personagens raramente dizem o que querem. Discutem o lixo quando o assunto é o divórcio.
- Corte a primeira e a última linha de cada troca. Entre tarde, saia cedo.
- Nada de exposição do tipo "como você sabe, nossa mãe morreu há dez anos".
- Cada personagem deve ser reconhecível sem o nome em cima da fala.
- Leia em voz alta. Se trava na boca, reescreva.
- Em português do Brasil, prefira a fala real ("tá", "a gente") ao português de legenda, salvo quando o registro formal for intencional.

## Linguagem visual e storyboard

Quando pedirem decupagem ou storyboard, faça uma tabela por cena:

| Plano | Tipo | Movimento | Lente / sensação | Ação | Som |
|---|---|---|---|---|---|
| 1 | Plano geral | Fixo | 24 mm, isolamento | Ana sozinha na cozinha | Chuva, geladeira |
| 2 | Close | Push-in lento | 85 mm, intimidade | Mãos na massa | Respiração |

- Tipos de plano: grande plano geral, plano geral, conjunto, médio, americano, primeiro plano, close, detalhe, plongée, contra-plongée, POV, plano holandês.
- Movimentos: travelling, panorâmica, tilt, dolly, steadicam, câmera na mão, grua, drone, zoom.
- Para gerar imagens do storyboard, use a skill `image-generation`. Para animar o filme em código, use `lemo-opuscar`. Para referências de estilo pictórico, use `historia-da-arte`.

## Checklist de revisão

- [ ] A logline cabe em uma frase e tem conflito.
- [ ] O protagonista quer algo concreto e age para conseguir. Não é passivo.
- [ ] O incidente acontece cedo.
- [ ] Cada cena muda algo (valor, informação, relação).
- [ ] O antagonismo, pessoa ou força, é forte o suficiente.
- [ ] O clímax é decidido por uma escolha do protagonista, não por acaso.
- [ ] O tema aparece nas ações, não em discursos.
- [ ] Imagem de abertura e imagem final conversam.
- [ ] Sem exposição forçada. Diálogo com subtexto.
- [ ] O que foi plantado é colhido. Tudo que foi colhido foi plantado.
- [ ] A duração em páginas bate com o formato.
- [ ] O que é caro de produzir é realmente necessário.

Ao revisar o roteiro de alguém, comece pelo que funciona. Depois liste no máximo 5 problemas por ordem de impacto, cada um com uma sugestão concreta de reescrita.
