# Usage: python case_check_matplotlib25775.py PATH_TO_MATPLOTLIB o|p   (o = original, p = with the submitted sample-2 patch applied)
import sys; sys.path.insert(0,sys.argv[1])
import matplotlib as mpl, numpy as np
mpl.use('cairo')
from matplotlib.backends import backend_cairo as bc
from matplotlib.figure import Figure
def levels(rc,**kw):
    with mpl.rc_context({'text.antialiased':rc}):
        f=Figure(figsize=(2,1),dpi=100); c=bc.FigureCanvasCairo(f); f.text(.1,.4,'Hello agx',fontsize=20,**kw)
        s=c._get_printed_image_surface(); b=np.frombuffer(s.get_data(),np.uint8); return len(np.unique(b))
print(mpl.__version__, bc.cairo.version)
print(' global rc False: grey levels',levels(False),'| global rc True:',levels(True))
if sys.argv[2]=='p': print(' Text(antialiased=False):',levels(True,antialiased=False),'| Text(antialiased=True):',levels(True,antialiased=True))
r=bc.RendererCairo(100); r.set_context(bc.cairo.Context(bc.cairo.ImageSurface(bc.cairo.FORMAT_ARGB32,9,9))); g=r.new_gc()
g.set_antialiased(False); a=g.get_antialiased(); g.set_antialiased(True); print(' getter after False / True:',a,g.get_antialiased())
