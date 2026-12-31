"""Fotos da galeria de Marrakech: 1600 e 960 px de lado maior... (largura), JPEG, sRGB, sem EXIF/GPS. Uso: python3 fotos.py <pasta orig> <pasta destino>"""
import sys, os
from PIL import Image, ImageCms
F = [('124426-2-Enhanced-NR','01-sala-do-hotel'),('125200-3','02-piscina'),('132159-3','03-estacao-saguao'),('135245','04-jardim-majorelle'),
 ('140323-3','05-memorial-saint-laurent'),('143208-2','06-dromedarios'),('150656-Enhanced-NR','07-potes'),('152058-2','08-pedras-coloridas'),
 ('152152-2e','09-herboristerie'),('162740-3','10-dromedario-deitado'),('180238-dly','11-estacao-fim-da-tarde')]
if __name__ == '__main__':
    o, d = sys.argv[1:3]; srgb = ImageCms.ImageCmsProfile(ImageCms.createProfile('sRGB')).tobytes()
    for a, n in F:
        im = Image.open(f'{o}/aa_20140205_{a}.jpg').convert('RGB')  # todos os originais já são sRGB
        for w in (1600, 960):
            s = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
            p = f'{d}/marrakech-{n}-{w}.jpg'
            if os.path.exists(p): continue  # nunca reescrever
            s.info.clear(); s.save(p, quality=88 if w == 1600 else 85, optimize=True, progressive=True, subsampling=0, icc_profile=srgb)
