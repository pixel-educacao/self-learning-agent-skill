# As fontes, resumidas

Resumo em português das fontes do kit, com o que cada uma ensina e onde está no vídeo. Os números são dos autores e não foram auditados por nós. Para o original, siga os links.

## 1. Lauren Tan, "All Code Is Slop (Except Mine)"

- Quem: engenheira do time do Grok Bot, na AI Engineer Code Summit 2026. Vídeo de 17 minutos: https://www.youtube.com/watch?v=O_zcc6Xl12g
- Página da palestra, com capítulos e texto editado: https://ai.engineer/talks/O_zcc6Xl12g-all-code-is-slop-except-mine

**A tese.** Agente escreve mudança mais rápido do que uma pessoa consegue ler. A confiança não vem de ler tudo: vem de investir no ambiente em que o agente trabalha, para que ele mesmo confira o que fez.

**A pirâmide invertida** ([2:07](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=127s)). Do mais barato e forte para o mais caro e fraco:
1. o próprio sistema (desenhar as coisas para o erro nem ser possível);
2. conferências automáticas (regras que a máquina checa sempre);
3. verificação (rodar o resultado e ver se funciona);
4. texto (regras e skills escritas);
5. revisão humana.

Para quem não programa: a sua "pirâmide" é igual. Uma lista de portas sem volta que bloqueia de verdade vale mais que uma frase pedindo cuidado. A frase vale mais que nada.

**Ideias que viraram regra no kit:**
- O que o agente vê vira exemplo. Uma gambiarra deixada no lugar é copiada; no Cursor, um atalho virou 183 cópias e deixou o app lento ([7:27](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=447s)). Regra 2.
- Agentes usam texto para justificar decisões e transformam uma correção pequena em regra permanente ([6:55](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=415s)). Regra 9: o agente explica com fonte e não inventa.
- O time baniu quase todos os comentários no código: o agente lê e pula. A orientação passou para conferências que aparecem na hora do erro ([8:18](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=498s)). Regras 1 e 2.
- Cada correção vira uma conferência; elas foram de 7 para 167 entre julho e novembro ([9:28](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=568s)). Regras 1 e 2.
- Verificação é o passo mais importante: a revisão olha provas como vídeo, print e diagrama ([9:38](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=578s)). Um "mapa de funcionalidades" diz ao agente o que é "aquela coisa na barra lateral" ([10:36](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=636s)). Regra 3.
- Não automatize um loop ruim: se fazer e conferir ainda erra, rodar mais vezes só multiplica o erro ([16:00](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=960s)). Regra 6.

**Os números** ([13:30](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=810s)): 10.926 mudanças em produção em outubro (cerca de 11 mil), e a fatia revertida ficou estável em cerca de 0,5%. Citando a engenheira Cindy Sridharan, cerca de 70% dos tokens do dia vão para verificar ([12:05](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=725s)).

**O que ficou de fora do kit.** Ferramentas de programador (regras de lint, TLA+, Lean, testes de propriedade). O princípio entrou; a ferramenta não, porque o público do kit não programa.

## 2. Nate Herk, "SpaceX Engineer Explains: The New Rules of Building With AI"

- Vídeo de 12 minutos: https://www.youtube.com/watch?v=M7DZS0WnrGA
- O Nate parte da palestra da Lauren e junta regras da Anthropic, do Boris Cherny (criador do Claude Code) e de outros engenheiros. Foco em quem não programa.

**As 5 regras dele e onde estão no kit:**
1. **Pronto significa provado.** Defina antes o que conta como prova: site é print e todos os botões clicados; relatório é cada número batido com a origem. Regra 3.
2. **Use como uma pessoa real usaria.** Teste passando não prova que faz o que você queria; o agente precisa abrir e usar. Regra 3.
3. **Quem construiu não corrige a própria prova.** No experimento dele, o agente disse "tudo funciona" 73 vezes em 100 rodadas; um segundo agente achou erros que o primeiro nunca citou. Regra 4.
4. **Portas sem volta recebem olho humano ou trava.** A partir do Matt Pocock: parágrafo ruim se corrige, e-mail enviado não volta. No vídeo aparece o caso de um agente que mandou um cupom não aprovado para cerca de 150 mil pessoas. Liste as suas portas: enviar, apagar, pagar, publicar. O agente arquiva, não apaga. Regra 5.
5. **Toda correção vira uma conferência.** Vem da Lauren. Regras 1 e 2.

## 3. Anthropic

- **Guia de boas práticas do Claude Code**: o agente para quando o trabalho parece pronto; sem algo que confira, você vira o teste. https://code.claude.com/docs/en/best-practices (Regra 3.)
- **Harness design for long-running application development**: separar o agente que faz do agente que avalia funcionou melhor do que pedir autocrítica. O avaliador chegou a achar problemas reais e se convencer a aprovar mesmo assim. https://www.anthropic.com/research/harness-design-long-running-apps (Regra 4.)
- **Effective harnesses for long-running agents**: um agente que vê progresso tende a declarar o trabalho pronto cedo demais; a correção foi uma lista de funcionalidades que começam marcadas como "falhando". https://www.anthropic.com/research/effective-harnesses-for-long-running-agents (Regras 3 e 7.)

## Sobre as transcrições

Este repositório não copia as transcrições completas: elas são dos autores. Os links levam ao minuto exato, e a página da palestra da Lauren tem o texto editado oficial.
