# Self-learning agent

Uma skill que ensina o seu agente de IA a aprender com cada correção. Você corrige normalmente, ele registra a lição e, na segunda vez que o mesmo erro aparece, transforma a lição numa conferência para o erro não voltar.

Feita para quem não programa. Baseada na operação real da Amora, a agente do Bruno Okamoto, e nas regras de "verificação primeiro" da palestra "All Code Is Slop (Except Mine)", da Lauren Tan.

## Como usar (10 minutos)

1. Baixe o arquivo [`SKILL.md`](SKILL.md).
2. Mande para o seu agente no Telegram e escreva: **"Lê esse arquivo e se configura com ele."**
3. Quando ele mostrar o plano, responda **"pode"**.

No fim ele mostra o resultado de 4 testes. Se algum falhar, ele diz o que faltou.

## O que o agente monta

- **Registro de lições** (`licoes/REGISTRO.md`) com uma escada de 4 degraus: anotada, no checklist, automática e provada. Lição só fecha quando o erro não consegue mais voltar.
- **8 regras no `AGENTS.md`**: correção vira lição na hora, erro repetido sobe de degrau, "pronto" só com prova, revisão por quem não fez, portas sem volta ("nenhum" não é sim), o alarme fora do cano que ele vigia, lição só fecha com prova e uma seção de lições na ficha semanal.
- **Skill `aprender-com-erro`**, acionada quando você corrige o agente. Ela procura lição parecida antes de criar outra.
- **10 lições herdadas** da operação da Amora, sem dado privado.

Nada é apagado e nenhuma permissão muda. Para desfazer, peça: "remove o loop de aprendizado".

## Claude e ChatGPT

O final do `SKILL.md` explica como usar num Projeto do Claude ou do ChatGPT. Lá funcionam os degraus 1 e 2.

## Conferência da instalação

Quem tem acesso ao computador do agente pode conferir a instalação sem depender da palavra dele:

```bash
python3 scripts/verificar_instalacao.py <pasta-do-agente> --original <AGENTS-de-antes.md> --nova
```

Sai com 0 quando tudo passa e 1 quando algo falha. Os testes do verificador montam uma instalação a partir do próprio `SKILL.md` e plantam 11 defeitos (lição duplicada, `AGENTS.md` antigo alterado, bloco instalado duas vezes, lição de teste no registro real e outros):

```bash
python3 tests/test_verificar_instalacao.py
```

## Versão

1.0.0 · dezembro de 2026 · Pixel AI Hub
