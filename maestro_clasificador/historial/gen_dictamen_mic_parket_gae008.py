# Solicitud de dictamen DINAVISA para Licencia Previa MIC (FOR-DGV-040), modelo del usuario (GAE_006).
import sys
from docx import Document
MODELO, SALIDA = sys.argv[1], sys.argv[2]
d=Document(MODELO)
def put(par, txt):
    rs=par.runs
    if not rs: par.add_run(txt); return
    rs[0].text=txt
    for r in rs[1:]: r.text=""
put(d.paragraphs[1],"Asunción, 28 de diciembre de 2026.")
t0=d.tables[0]
put(t0.rows[2].cells[1].paragraphs[0],"MS_PY_GAE_008_261001")
put(t0.rows[3].cells[1].paragraphs[0],"16/12/2026")
L=[("MIXSOON CENTELLA ASIATICA / CLEANSING FOAM / ESPUMA LIMPIADORA (Centella Cleansing Foam 150ml)","HCNSO-008599-01"),
   ("MIXSOON CENTELLA ASIATICA / CLEANSING FOAM / ESPUMA LIMPIADORA (Centella Cleansing Foam Miniature 20ml)","HCNSO-008599-01"),
   ("MIXSOON BEAN CLEANSING OIL / ACEITE LIMPIADOR (Bean Cleansing Oil 100ml)","COMPLETAR"),
   ("MIXSOON BEAN CLEANSING OIL / ACEITE LIMPIADOR (Bean Cleansing Oil Miniature 20ml)","COMPLETAR")]
t1=d.tables[1]
for i,(n,r) in enumerate(L,1):
    c=t1.rows[i].cells
    put(c[0].paragraphs[0],n)
    ps=c[1].paragraphs; put(ps[-1],r)
    for p in ps[:-1]: put(p,"")
d.save(SALIDA); print(SALIDA)
