import importlib, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
DEST = {}
for mod in ['c_santo_domingo', 'c_havana', 'c_san_salvador']:
    if os.path.exists(os.path.join(os.path.dirname(os.path.abspath(__file__)), mod + '.py')):
        m = importlib.import_module(mod)
        DEST[m.SLUG] = m.D
ONLY = os.environ.get('ONLY')
if ONLY:
    DEST = {k: v for k, v in DEST.items() if k == ONLY}
