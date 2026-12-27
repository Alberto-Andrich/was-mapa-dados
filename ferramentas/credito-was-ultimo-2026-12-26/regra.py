"""Regra: no crédito, a WAS vem sempre por último (Alberto, 26/12/2026, 21h20 e 21h23). Sem rede.
1) "Roy Rudnick e Michelle Weiss / ..." vira sempre "... / Mundo por Terra / WAS" (aqui a WAS entra onde faltava: decisão das 21h20);
2) qualquer "X / WAS / Projeto" vira "X / Projeto / WAS" (21h23). Não põe WAS onde ela não está;
3) menos no Igor Bely da Rota Polar: ali a WAS entra sempre (decisão das 19h44, "em todas"). "Alexandre Socci / Rota Polar" sem WAS fica sem: vai ser perguntado.
Só mexe em crédito já escrito com barra: texto corrido, título e autoria de livro ficam como estão."""
import re
PROJETOS = ['Rota Polar', 'Green Pixel', 'Mundo por Terra']
_P = '|'.join(PROJETOS)
ROY = re.compile(r'(Roy Rudnick (?:e|and|y|et) Michelle Weiss)(?: ?/ ?(?:WAS|Mundo por Terra)(?!\w))+')
MEIO = re.compile(rf' ?/ ?WAS ?/ ?({_P})(?!\w)(?! / WAS)')
IGOR = re.compile(r'Igor Bell?y / Rota Polar(?!\w)(?! / WAS)')
QUALQUER = re.compile(r'/ ?(?:WAS|World Adventure Society) ?/ ?(?=[A-ZÀ-Ý])')  # para achar projeto que não esteja na lista
def regra(s):
    return IGOR.sub('Igor Bely / Rota Polar / WAS', MEIO.sub(r' / \1 / WAS', ROY.sub(r'\1 / Mundo por Terra / WAS', s)))
