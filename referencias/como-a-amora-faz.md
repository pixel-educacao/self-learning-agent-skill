# Como a equipe da Amora faz

A Amora é a agente do Bruno Okamoto. Ela roda dezenas de rotinas por dia e trabalha com um time de subagentes. Este arquivo mostra como as regras do kit funcionam numa operação real, para você copiar o que fizer sentido. Sem dado privado.

## 1. Um registro só de lições

Antes, as lições ficavam espalhadas em várias pastas e notas. Quando juntamos tudo, havia dezenas de lições escritas e nenhuma com teste. Anotar, sozinho, não impedia o erro de voltar.

Hoje existe um registro único com a mesma escada do kit: anotada, no checklist, automática e provada. Um comando mostra quantas lições estão em cada degrau. Em dezembro de 2026, de 27 lições, 6 estavam provadas. O número que importa é quantas sobem de degrau por semana.

## 2. Portas sem volta com trava de verdade

Regra escrita o agente pode pular. Por isso a Amora tem uma trava que olha cada ferramenta antes de ela rodar e reconhece as portas sem volta: enviar para fora, publicar, pagar, apagar, mexer em acesso.

A trava foi ligada em duas fases:
1. **Só observando** por uma semana: registra o que teria bloqueado, sem bloquear. Assim dá para ver se ela pega a coisa certa e não atrapalha o trabalho normal.
2. **Bloqueando**, regra por regra, depois da revisão.

A primeira regra a bloquear de verdade nasceu de um erro da própria Amora: um comando que deixou a sincronização do cérebro travada por horas. A lição virou trava no mesmo dia, com teste, e o próximo agente que tentar o mesmo comando recebe a instrução do jeito certo.

## 3. Quem fez não revisa sozinho

Trabalho grande vai para um subagente. Quando ele termina, a Amora não aceita o relatório dele como prova:
1. roda os testes de novo, por conta própria;
2. quebra de propósito a parte que o teste deveria pegar e confere se ele fica vermelho;
3. desfaz e confere se volta ao verde.

Se o teste não fica vermelho com o erro plantado, ele não testa nada (lição H-02).

Este kit passou pelo mesmo processo: três agentes novos, que nunca tinham visto o arquivo, instalaram o kit ao pé da letra em uma pasta de teste. Cada um apontou onde travou. Depois de cada rodada, um verificador conferiu os arquivos que o agente gerou, sem confiar no que ele disse.

## 4. Prova antes de "pronto"

Peça visual (carrossel, apresentação, página, vídeo) só sai depois de uma checagem automática que abre a peça no navegador e procura texto cortado, fonte pequena demais e proporção errada. Se a checagem falha, a peça não chega ao Bruno.

"Feito" e "entregue" são palavras diferentes: entregue só com a confirmação da ferramenta de envio (lição H-04).

## 5. O alarme fora do cano

- Toda rotina importante avisa um serviço de monitoramento externo quando roda. Se ela parar de avisar, o serviço externo alerta, mesmo que o canal principal esteja quebrado (lição H-03).
- Rotina que falha 3 vezes seguidas pelo mesmo motivo é pausada sozinha e manda um aviso só, com o que fazer. Algumas rotinas ficam de fora dessa pausa de propósito, como o próprio monitor e o backup (lição H-06).

## 6. A revisão semanal com dono

Uma rotina semanal lê os erros da semana e propõe melhorias. No começo, ela gerou dezenas de propostas e ninguém implementou nenhuma (lição H-05). Agora ela agrupa as propostas por família, mostra as poucas que resolvem a maior parte dos problemas e o Bruno escolhe uma. A escolhida vira trava, checagem ou passo obrigatório, com teste.

## O que copiar primeiro

1. O registro único de lições com a escada (o kit já instala).
2. A lista das suas portas sem volta (o kit já instala como regra).
3. Na segunda vez que corrigir a mesma coisa, peça ao agente: "transforma isso numa conferência".
