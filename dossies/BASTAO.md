# Bastão: qual conta publica agora
Só UMA conta mexe no Webflow, em `v1/`, em `worker/` e publica. É a que está nesta linha:

**COM O BASTÃO: Conta 2 (chat WAS Inicial 83), por ordem do Alberto em 30/12/2026, 0h24. A Conta 1 parou.**
**Limpeza do histórico já feita? SIM, em 29/12/2026, às 8h41. Toda cópia do repositório anterior a esse horário tem de ser APAGADA e CLONADA de novo. Nunca `git pull` nem `--force` nela.**

## Regras
1. A outra conta só assume quando o Alberto escrever, no chat dela: "A Conta 1 parou, pode assumir".
2. Quem assume: `git pull --rebase`, confere que nenhum "CMS gravar" está rodando (`gh run list -L 5`), troca a linha acima, faz push e só então começa.
3. Quem devolve: termina a tarefa, escreve o que ficou no meio em "Estado", troca a linha, faz push e avisa o Alberto.
4. Se a linha acima não for a sua, não publique, nem "só uma coisinha".
5. Se a limpeza do histórico estiver "SIM", a cópia antiga do repositório não serve: apagar e clonar de novo. Nunca `git pull` nela, nunca `--force`.

## Estado (quem está com o bastão mantém em dia)
Ver `dossies/DOSSIE-2026-12-30-0030.md`, parte 3. Nada ficou no meio: nenhuma fila rodando, nenhuma publicação pela metade.
A Conta 1 só volta a mexer se o Alberto pedir lá; antes, a Conta 2 termina o que estiver fazendo e troca a linha acima.
