"""Gera os webp da abertura nova do Thistlegorm (26/12/2026). Uso, na raiz do repo: python3 -B ferramentas/fotos-guias/thistlegorm-2026-12-26/fotos.py /home/claude/w80/v1.png
800 e 1600 = padrão de v1/leves-h. O "-1600" tem 1500 px reais: a foto só tem isso e nada é ampliado. sRGB com perfil gravado, qualidade 82 (o padrão 78 borra os corais)."""
import io, os, sys
from PIL import Image, ImageCms, ImageOps
A = os.path.dirname(os.path.abspath(__file__)); N = 'Descendiendo_al_Thistlegorm-cor-was'
im = Image.open(sys.argv[1]); assert im.size == (1500, 1046) and im.mode == 'RGB' and not im.info.get('icc_profile'), (im.size, im.mode)
icc = ImageCms.ImageCmsProfile(ImageCms.createProfile('sRGB')).tobytes()
for nome, w in ((800, 800), (1600, 1500)):
    x = im if w == 1500 else im.resize((w, round(1046 * w / 1500)), Image.LANCZOS)
    p = f'{A}/v1/leves-h/{N}-{nome}.webp'; x.save(p, 'WEBP', quality=82, method=6, icc_profile=icc); print(p[len(A) + 1:], x.size, os.path.getsize(p))
p = f'{A}/v1/quando/f/ss-thistlegorm.webp'; ImageOps.fit(im, (480, 300), Image.LANCZOS, centering=(.61, .43)).save(p, 'WEBP', quality=72, method=6, icc_profile=icc); print(p[len(A) + 1:], os.path.getsize(p))
