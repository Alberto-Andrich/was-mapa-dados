# Capas do Commons: correção do erro 429 (13/12/2026, por volta de 15h30)

## Causa
A partir das 14h32, o Wikimedia passou a responder "429 Too many requests" a todos os pedidos do GitHub Action "Fotos capas". O problema tinha várias partes:
- O `commons.py` baixava primeiro o arquivo **original**, que pode ter muitos MB.
- O User-Agent não trazia contato, como pede a política do Wikimedia.
- Cada nova capa na lista disparava outra rodada.
- O job batia no limite de tempo e era cancelado antes do passo final de commit. Assim, tudo o que já tinha sido baixado se perdia.

## O que mudou
- **`ferramentas/fotos-leves/commons.py`, versão 1.1:**
  - O User-Agent traz contato: o repositório e o site.
  - Baixa a miniatura de 1920 px, um tamanho padrão que o Wikimedia guarda em cache, e só tenta o original se a miniatura falhar.
  - Respeita o Retry-After e espera cada vez mais entre tentativas, até 300 s.
  - Faz uma pausa de cerca de 3 s por foto e pula as que já existem.
  - Com `COMMIT_CADA=N`, faz commit e push a cada N capas novas.
  - O "Fotos leves" (480/960) continua usando o mesmo script, sem `COMMIT_CADA`.
- **`.github/workflows/fotos-capas.yml`:**
  - `cancel-in-progress: false`: uma rodada que já começou não é cancelada.
  - `COMMIT_CADA=10`.

## Como desfazer
Copie de volta `commons.py` e `fotos-capas.yml` desta pasta para os lugares originais e faça o commit.

## Rodada manual extra (15h35)
O arquivo `.github/workflows/fotos-capas-agora.yml` só roda manualmente (workflow_dispatch) e fica em outro grupo de concorrência, para não esperar a rodada antiga presa. Para desfazer, apague o arquivo.
