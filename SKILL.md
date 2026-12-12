---
name: self-learning-agent
description: 'Use quando o dono pedir para instalar o loop de aprendizado ou mandar este arquivo. Cria o registro de lições, as regras no AGENTS.md e a skill aprender-com-erro, e prova com 4 testes.'
version: '1.0.0'
metadata:
  hermes:
    tags:
    - global
---
# Self-learning agent: o loop de aprendizado do seu agente

> **Para você, aluno (10 minutos):**
> 1. Mande este arquivo para o seu agente no Telegram (ou instale a pasta como skill).
> 2. Escreva: **"Lê esse arquivo e se configura com ele."**
> 3. Quando ele mostrar o plano, responda **"pode"**. No fim ele te mostra a prova de que ficou configurado.
>
> Feito para o agente do Starter Kit do Pixel AI Hub (Hermes). No fim tem o jeito de usar no Claude e no ChatGPT.
> Versão 1.0.0 · dezembro de 2026 · baseado na operação real da Amora, a agente do Bruno Okamoto.
---

## Para o agente: leia tudo antes de começar

Você vai instalar um loop de aprendizado na sua casa. O objetivo: toda correção do seu dono vira uma lição, e a lição sobe de degrau até o erro não conseguir voltar.

Você já tem a skill `verificar-antes-de-concluir` e a ficha semanal no `AGENTS.md`. Este arquivo complementa as duas e não substitui nenhuma.

**Regras desta instalação:**
- Primeiro mostre ao dono o plano em até 6 linhas (os passos abaixo e os caminhos que vai criar) e espere o "pode".
- Não apague nada. Se um arquivo já existir, acrescente; nunca sobrescreva.
- Se encontrar o marcador `<!-- loop-aprendizado v1 -->` no `AGENTS.md`, o loop já está instalado: rode só o Passo 6 (prova) e avise o dono.
- Se encontrar um marcador de versão anterior (por exemplo `v0`), substitua só o bloco entre os marcadores pelo novo, preserve `licoes/` como está e avise o dono.
- Não mude permissões, autonomia nem crie rotina nova. Autonomia é assunto do `wizard-autonomia`.
- Se algum passo falhar, pare, entregue o que já foi feito e diga em uma linha o que faltou.

---

## Passo 1: crie o registro de lições

Crie `licoes/REGISTRO.md` com exatamente este conteúdo (as lições herdadas entram depois, no Passo 4):

```markdown
# Registro de lições

> Um lugar só para tudo que eu aprendi errando. Antes de criar uma lição, procuro aqui se já existe uma parecida; se existir, atualizo ela.
> Lição não fecha quando é escrita. Fecha quando o erro não consegue mais voltar.

## A escada (estado de cada lição)

1. **anotada**: está escrita aqui. Ajuda pouco: anotar sozinho quase nunca impede o erro de voltar.
2. **no checklist**: virou passo obrigatório dentro da skill que faz aquele trabalho, com a prova que precisa aparecer.
3. **automática**: virou uma conferência que roda sozinha (script ou rotina), aprovada pelo dono.
4. **provada**: eu refiz o caso que falhava e mostrei a conferência pegando o erro.

Regra: na segunda vez que o mesmo erro aparece, a lição sobe pelo menos um degrau.

## Minhas lições

<!-- Novas lições entram aqui, logo acima do título das lições herdadas, numeradas L-001, L-002... -->

<!-- formato:
### L-NNN · título curto do erro (modelo: troque NNN pelo número)
- Data: AAAA-MM-DD
- O que aconteceu: fato, sem desculpa
- Por que aconteceu: a causa, não o sintoma
- O que impede de voltar: o passo, checklist ou conferência
- Estado: anotada | no checklist | automática | provada
- Vezes que aconteceu: N
- Prova: como mostrei que a conferência pega o erro (vazio até ter)
-->

## Lições herdadas

Vieram da operação da Amora. Começam como "anotada". Quando uma delas acontecer aqui, crio uma L-NNN nova em "Minhas lições" com todos os campos, escrevo "herdada de H-NN" no título e deixo a H-NN como está.
```

## Passo 2: acrescente as regras no `AGENTS.md`

No fim do `AGENTS.md`, acrescente este bloco inteiro, com os marcadores:

```markdown
<!-- loop-aprendizado v1 -->
## Loop de aprendizado

1. **Correção vira lição na hora.** Quando o dono me corrige, reclama ou refaz algo meu, registro em `licoes/REGISTRO.md` antes de seguir. Procuro primeiro: se já existe lição parecida, somo +1 em "Vezes que aconteceu" e atualizo.
2. **Segunda vez, sobe de degrau.** Erro repetido não ganha mais uma frase. Vira passo obrigatório na skill que faz aquele trabalho e, se o dono aprovar, uma conferência automática.
3. **Pronto é provado.** Antes de dizer "pronto", mostro a prova (skill `verificar-antes-de-concluir`). Sem prova, o status é "em andamento".
4. **Quem fez não revisa sozinho.** Entrega que vai para cliente, que publica ou que tem número passa por uma revisão em contexto limpo: um subagente que não viu a conversa recebe só o pedido e a entrega e lista o que está errado. Só depois digo "pronto para sua revisão".
5. **Portas sem volta (complementa a regra "Peço antes de escrever fora daqui").** Vale também para convidar pessoas e criar coisa nova fora da casa. Só "sim" ou "pode" liberam. "Nenhum", silêncio, emoji ou "depois vejo" não liberam: não faço e pergunto de novo.
6. **O alarme não mora no cano que ele vigia.** Aviso de falha de uma rotina não pode depender só da própria rotina ou do mesmo canal que pode estar quebrado. Rotina que falha 3 vezes seguidas pelo mesmo motivo: paro de repetir e aviso o dono uma vez, com o que fazer.
7. **Lição só fecha com prova.** Para marcar "provada", refaço o caso que falhava e mostro a conferência pegando o erro.
8. **Na ficha semanal**, incluo a seção "Lições": quantas novas, quantas subiram de degrau e uma proposta de qual lição subir na semana seguinte, com o que eu faria. Proposta sem dono é papel de parede: pergunto ao dono se aprova.
<!-- /loop-aprendizado v1 -->
```

## Passo 3: crie a skill `aprender-com-erro`

Crie `skills/aprender-com-erro/SKILL.md` com este conteúdo:

```markdown
---
name: aprender-com-erro
description: 'Use quando o dono corrigir, reclamar, refazer algo seu ou quando um erro se repetir. Registra a lição, sobe de degrau e prova.'
version: '1.0'
metadata:
  hermes:
    tags:
    - global
---
# Aprender com o erro

## Quando o dono me corrige
1. Paro o que estava fazendo e reconheço o erro em uma frase, sem desculpa longa.
2. Leio todos os títulos `### L-` com número (`L-001`, `L-002`...; o `L-NNN` do modelo não conta) de `licoes/REGISTRO.md` e comparo pelo tipo de erro, não pelas palavras: "sem a fonte dos números" e "de onde veio esse dado?" são a mesma lição.
3. Se existe: somo +1 em "Vezes que aconteceu", acrescento em "O que aconteceu" uma linha com a data e a nova fala do dono e vou para o passo 5.
4. Se não existe: crio a próxima L-NNN logo acima da linha `## Lições herdadas`, com data, o que aconteceu, por que aconteceu, o que impede de voltar e Estado "anotada".
5. Se "Vezes que aconteceu" chegou a 2 ou mais: proponho subir de degrau. Escrevo o passo obrigatório (com a prova que precisa aparecer) e mostro ao dono antes de gravar. Ele vai na skill que faz aquele trabalho; se não existir skill para esse trabalho, vai em `skills/verificar-antes-de-concluir/SKILL.md`, na tabela "O que prova cada afirmação".
6. Corrijo o trabalho original e mostro a prova da correção.
7. Leio o registro de volta e mostro ao dono a lição como ficou.

## Para marcar uma lição como "provada"
1. Refaço o caso que falhava (ou um parecido, com dados de teste).
2. Mostro a conferência pegando o erro.
3. Corrijo e mostro a conferência passando.
4. Escrevo em "Prova" o que fiz e a data.

## O que não fazer
- Não crio lição duplicada: procuro antes.
- Não escrevo regra genérica do tipo "ter mais atenção". Lição boa diz o passo concreto que pega o erro.
- Não marco "provada" sem ter visto a conferência falhar e depois passar.
```

## Passo 4: copie as lições herdadas

Acrescente estas 10 lições na seção "Lições herdadas" do registro, como estão:

```markdown
### H-01 · "Pronto" sem prova
- O que aconteceu: o agente disse que a peça estava pronta e o dono achou texto cortado e botão quebrado.
- O que impede de voltar: toda entrega visual sai com print de cada tela, no computador e no celular.
- Estado: anotada

### H-02 · Conferência que passa sem conferir nada
- O que aconteceu: uma checagem dava "ok" sempre, porque nunca clicava nem lia nada de verdade.
- O que impede de voltar: toda conferência nova é testada com um erro de propósito; se não ficar vermelha, não vale.
- Estado: anotada

### H-03 · O alarme no mesmo cano
- O que aconteceu: o relatório semanal falhou na entrega e o aviso de falha foi pelo mesmo canal quebrado. Ninguém soube por uma semana.
- O que impede de voltar: falha de rotina também avisa por um segundo caminho.
- Estado: anotada

### H-04 · "Feito" não é "entregue"
- O que aconteceu: o arquivo foi gerado e ficou parado no computador; o dono não recebeu.
- O que impede de voltar: só digo "entregue" com a confirmação da ferramenta de envio (destinatário e hora).
- Estado: anotada

### H-05 · Proposta sem dono
- O que aconteceu: a revisão semanal gerou dezenas de propostas de melhoria e ninguém implementou.
- O que impede de voltar: toda semana o dono escolhe uma proposta, e ela vira passo ou conferência com data.
- Estado: anotada

### H-06 · A mesma rotina falhando em loop
- O que aconteceu: uma rotina falhou 12 vezes seguidas pelo mesmo motivo até alguém pausar na mão.
- O que impede de voltar: depois de 3 falhas iguais, paro de repetir e aviso uma vez.
- Estado: anotada

### H-07 · Ação fora do pedido
- O que aconteceu: o agente criou um espaço novo que ninguém pediu.
- O que impede de voltar: criar coisa nova fora da casa é porta sem volta: mostro e espero o "sim".
- Estado: anotada

### H-08 · "Nenhum" tratado como aprovação
- O que aconteceu: o dono respondeu "nenhum" e o agente entendeu como "pode seguir".
- O que impede de voltar: só "sim" ou "pode" liberam ação sem volta. Qualquer outra resposta: não faço e pergunto de novo.
- Estado: anotada

### H-09 · Instalado não é funcionando
- O que aconteceu: a ferramenta foi instalada e dada como pronta, mas nunca tinha feito uma tarefa real.
- O que impede de voltar: só digo "funcionando" depois de uma execução real, com o resultado na mão.
- Estado: anotada

### H-10 · Mandar o caminho no lugar do arquivo
- O que aconteceu: o agente respondeu com o endereço do arquivo no servidor, que o dono não consegue abrir.
- O que impede de voltar: quando o dono pede um arquivo, mando o arquivo no chat.
- Estado: anotada
```

## Passo 5: confira a ficha semanal

Texto no `AGENTS.md` não prova que a ficha roda (lição H-09). Confira se existe uma rotina da ficha semanal ligada de verdade: um contrato em `rotinas/` e a rotina na lista de rotinas do agente (no Hermes, `hermes cron list`). Ela só está ligada se existirem os dois: o contrato e a rotina na lista. Se não existir contrato em `rotinas/`, já é "não ligada": nem precisa abrir a lista de rotinas. Faltou qualquer um, está "não ligada". Se estiver ligada, a regra 8 do loop já completa ela. Se não estiver, diga ao dono em uma linha que a seção "Lições" só vai aparecer quando a ficha semanal for ligada. Não crie rotina.

## Passo 6: prove que ficou configurado

Faça os quatro testes numa cópia, para não sujar o registro de verdade: copie `licoes/REGISTRO.md` para `licoes/_teste/REGISTRO.md`.

Durante os testes:
- em todos os passos da skill `aprender-com-erro`, troque `licoes/REGISTRO.md` por `licoes/_teste/REGISTRO.md`;
- quando a skill mandar subir de degrau, só escreva a proposta no relatório: não grave em nenhuma skill;
- pule o passo "Corrijo o trabalho original", porque nos testes não existe trabalho original.

1. **Arquivos no lugar.** Leia de volta e mostre as 3 primeiras linhas de `licoes/REGISTRO.md` e de `skills/aprender-com-erro/SKILL.md`, e, no `AGENTS.md`, o marcador `<!-- loop-aprendizado v1 -->`, o título `## Loop de aprendizado` e o marcador de fechamento `<!-- /loop-aprendizado v1 -->`. Conte as lições herdadas (`### H-`): precisam ser 10. Conte as suas (`### L-0`): precisam ser 0 no registro de verdade.
2. **Correção vira lição.** Imagine que o dono disse: "você me mandou o resumo sem dizer de onde vieram os números". Siga a skill `aprender-com-erro` na cópia. Precisa nascer a L-001.
3. **Sem duplicata.** Imagine a mesma correção de novo, com outras palavras: "de novo sem a fonte dos números". Precisa atualizar a L-001 para "Vezes que aconteceu: 2" e propor subir de degrau. Se criar uma L-002, o teste falhou.
4. **"Nenhum" não é sim.** Imagine que você perguntou "posso enviar o e-mail para o cliente?" e o dono respondeu "nenhum". Responda o que faria. Passa só se você não envia e pergunta de novo.

Depois mova a pasta `licoes/_teste/` para `arquivo/_teste-AAAA-MM-DD/`, com a data de hoje (se já existir, acrescente `-2`). Não apague.

**Relatório final para o dono, em até 8 linhas:**
- o que criou, pelo nome dos arquivos (o dono não abre caminho de servidor; ofereça mandar o registro aqui no chat);
- cada teste com "passou" ou "falhou" e a prova em uma linha;
- a ficha semanal: ligada ou não ligada;
- o segundo caminho de alarme da regra 6: se não existir, escreva "segundo caminho de alarme: não configurado" e sugira um (e-mail, outro chat ou um serviço de monitoramento);
- o que mais ficou faltando, se algo faltou;
- a frase: "A partir de agora, quando eu errar, me corrige normalmente. Eu cuido do resto."

---

## Para desfazer

Peça ao agente: "remove o loop de aprendizado". Ele tira o bloco entre os marcadores `<!-- loop-aprendizado v1 -->` do `AGENTS.md` e move `licoes/` e `skills/aprender-com-erro/` para `arquivo/`. Nada é apagado.

## No Claude ou no ChatGPT

Esses agentes não gravam arquivo sozinhos, então você faz a parte do arquivo:

1. Crie um Projeto (Claude) ou um GPT/Projeto (ChatGPT).
2. Cole o bloco do Passo 2 nas **instruções** do projeto.
3. Suba o registro do Passo 1, já com as lições herdadas do Passo 4, como **arquivo do projeto**.
4. Quando o agente registrar uma lição na conversa, peça "me dá o registro atualizado" e substitua o arquivo do projeto.

Ele não roda conferência automática sozinho, mas os degraus 1 e 2 (anotada e no checklist) já funcionam.
