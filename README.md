# Self-learning agent

Uma skill que ensina o seu agente de IA a aprender com cada correção e a não fazer o que não tem volta sem o seu "sim". Você corrige normalmente, ele registra a lição e, na segunda vez que o mesmo erro aparece, transforma a lição numa conferência para o erro não voltar.

Feita para quem não programa. Junta três fontes num formato que o agente instala sozinho:

- a palestra **"All Code Is Slop (Except Mine)"**, da Lauren Tan, engenheira do time do Grok Bot (AI Engineer Code Summit 2026);
- o vídeo **"SpaceX Engineer Explains: The New Rules of Building With AI"**, do Nate Herk, que traduz a palestra em 5 regras para não programadores;
- os guias de engenharia da **Anthropic** sobre agentes que conferem o próprio trabalho.

E a operação real da **Amora**, a agente do Bruno Okamoto, que aplica essas regras todo dia.

## Como usar (10 minutos)

1. Baixe o arquivo [`SKILL.md`](SKILL.md).
2. Mande para o seu agente no Telegram e escreva: **"Lê esse arquivo e se configura com ele."**
3. Ele mostra o plano e a lista de portas sem volta (enviar, publicar, apagar, pagar, convidar, mexer na agenda dos outros). Acrescente alguma, se quiser, e responda **"pode"**.

No fim ele mostra o resultado de 5 testes. Se algum falhar, ele diz o que faltou.

Depois, pergunte quando quiser: **"de onde vem essa regra?"**. Ele responde com a ideia, quem disse e o link do vídeo no minuto certo.

## O que o agente monta

- **Registro de lições** (`licoes/REGISTRO.md`) com uma escada de 4 degraus: anotada, no checklist, automática e provada. Lição só fecha quando o erro não consegue mais voltar.
- **9 regras no `AGENTS.md`** (os guardrails), cada uma com a fonte abaixo.
- **Referências** (`licoes/REFERENCIAS.md`): de onde vem cada regra, com links.
- **Skill `aprender-com-erro`**, acionada quando você corrige o agente. Ela procura lição parecida antes de criar outra.
- **10 lições herdadas** da operação da Amora, sem dado privado.

Nada é apagado e nenhuma permissão muda. Para desfazer, peça: "remove o loop de aprendizado".

## De onde vem cada regra

| Regra no agente | De onde vem |
|---|---|
| 1. Correção vira lição na hora | Lauren Tan: cada correção do agente vira uma conferência ([9:28](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=568s)); Nate Herk, regra 5 |
| 2. Segunda vez, sobe de degrau | Lauren Tan: gambiarra vira padrão que o próximo agente copia ([7:27](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=447s)); comentário o agente pula, conferência barra ([8:18](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=498s)) |
| 3. Pronto é provado | Anthropic: o agente para quando parece pronto ([guia do Claude Code](https://code.claude.com/docs/en/best-practices)); Lauren Tan: a verificação é o passo mais importante ([9:38](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=578s)); Nate Herk, regras 1 e 2 |
| 4. Quem fez não revisa sozinho | Anthropic: agentes se avaliam com otimismo, e separar quem faz de quem julga funciona melhor ([artigo](https://www.anthropic.com/research/harness-design-long-running-apps)); Nate Herk, regra 3 ("tudo funciona" 73 vezes em 100) |
| 5. Portas sem volta | Nate Herk, regra 4 (portas de mão única, a partir do Matt Pocock; o cupom enviado para 150 mil pessoas) |
| 6. O alarme não mora no cano que vigia | Lauren Tan: não automatize um loop ruim ([16:00](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=960s)); lições H-03 e H-06 da Amora |
| 7. Lição só fecha com prova | Operação da Amora (lição H-02: a checagem que dava "ok" sem conferir nada) |
| 8. Lições na ficha semanal | Operação da Amora (lição H-05: propostas sem dono que ninguém fez) |
| 9. Explica com fonte | Lauren Tan: documento sem fonte vira desculpa do agente ([6:55](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=415s)) |

Resumo de cada fonte: [`referencias/fontes.md`](referencias/fontes.md).
Como a equipe da Amora aplica isso no dia a dia: [`referencias/como-a-amora-faz.md`](referencias/como-a-amora-faz.md).

## Guardrail de texto e trava de verdade

As 9 regras são texto. O agente lê e quase sempre segue, mas pode pular. É a camada mais fraca da pirâmide da Lauren Tan, e por isso a escada existe: erro que volta sobe para checklist e depois para conferência automática.

Para as portas sem volta, a proteção mais forte é uma trava que bloqueia a ferramenta antes de o comando rodar. No agente do Starter Kit, quem configura o nível de aprovação é o `wizard-autonomia`. Esta skill não muda a autonomia do agente.

## Claude e ChatGPT

O final do `SKILL.md` explica como usar num Projeto do Claude ou do ChatGPT. Lá funcionam os degraus 1 e 2.

## Conferência da instalação

Quem tem acesso ao computador do agente confere a instalação sem depender da palavra dele:

```bash
python3 scripts/verificar_instalacao.py <pasta-do-agente> --original <AGENTS-de-antes.md> --nova
```

Sai com 0 quando tudo passa e 1 quando algo falha. Os testes do verificador montam uma instalação a partir do próprio `SKILL.md` e plantam 14 defeitos (lição duplicada, `AGENTS.md` antigo alterado, link de fonte inventado, portas sem volta cortadas e outros):

```bash
python3 tests/test_verificar_instalacao.py
```

## Versão

1.1.1 · dezembro de 2026 · Bruno Okamoto / Pixel AI. Os números citados são dos autores das fontes e não foram auditados por nós.

## Licença

MIT, © 2026 Bruno Okamoto / Pixel AI. Pode usar, copiar, adaptar e redistribuir, inclusive em trabalho pago, mantendo o aviso de licença. As fontes citadas (palestra, vídeo e artigos) continuam sendo dos seus autores; aqui só há links e resumos.
