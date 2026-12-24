cd /home/claude/was-mapa-dados
for k in 1 2 3 4; do ferramentas/cms/sobe.sh "$1" >/dev/null 2>&1; git push -q origin HEAD:main 2>/dev/null; git status -sb | head -1 | grep -q ahead || break; git pull -q --rebase --autostash; done
sleep 5; gh api -X POST repos/Alberto-Andrich/was-mapa-dados/actions/workflows/$2/dispatches -f ref=main; sleep 15
for i in $(seq 1 40); do gh api "repos/Alberto-Andrich/was-mapa-dados/actions/workflows/$2/runs?per_page=1" --jq '.workflow_runs[0]|.status+" "+(.conclusion//"")' >/tmp/q; grep -q completed /tmp/q && break; sleep 10; done; cat /tmp/q; git pull -q --rebase --autostash
