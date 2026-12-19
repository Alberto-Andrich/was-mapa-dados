"""v123 (18/12/2026) = v122 + item técnico "Modo Plano: o círculo de destaque fica 5 s no meio do mapa".
Causa: ao abrir, o radar (2 círculos pulsantes, 5,2 s) ia para cfg.c ou, sem ele, para o centro da vista local
(meio do retângulo da rota) quando a config não tinha globo. Nos mapas de perfil (k='V') e nos que abrem no Plano
(cfg.pl) esse centro não é um lugar. Agora, sem alvo nem cfg.c, o radar só aparece se a config não for de perfil
nem abrir no Plano. Desfazer = voltar o rodapé do modelo de Grandes exploradores para a v122."""
base, nova = 122, 123
src = open(f'v1/mini/mini-mapa-v{base}.js', encoding='utf8').read()
a_ = "if(S.alvo||cfg.c||!cfg.globo) radar(M,S.alvo?S.alvo.xy:(cfg.c||loc.center));"
b_ = "if(S.alvo||cfg.c||(!cfg.globo&&!cfg.pl&&cfg.k!=='V')) radar(M,S.alvo?S.alvo.xy:(cfg.c||loc.center));// v123: sem radar no meio do retângulo (perfis e Plano)"
assert src.count(a_) == 1
src = src.replace(a_, b_)
src = src.replace('/* WAS · mini mapa interativo · ', f'/* WAS · mini mapa interativo · v{nova} (18/12/2026): = v{base} + sem o círculo de destaque no meio do mapa ao abrir perfis e mapas no Plano. Antes: ', 1)
open(f'v1/mini/mini-mapa-v{nova}.js', 'w', encoding='utf8').write(src)
print('ok', len(src))
