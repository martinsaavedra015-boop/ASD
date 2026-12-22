# Nota SIMPLE al INTN pidiendo informe tecnico - electroductos Atenas/Elecon 928379
# (solo cantidad y kilos del item que pide LPI acero; pedido del usuario 22/12/2026)
from docx import Document
from docx.shared import Pt, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
import subprocess, os
OUT="/home/user/ASD/maestro_clasificador/salidas/ATENAS_ELECON_928379/NOTA INTN INFORME TECNICO ATENAS 928379.docx"
d=Document(); st=d.styles["Normal"]; st.font.name="Arial"; st.font.size=Pt(11)
for s in d.sections: s.left_margin=s.right_margin=Cm(2.5); s.top_margin=Cm(2.5); s.bottom_margin=Cm(2)
def P(t="",b=False,al=None,sp=6):
    p=d.add_paragraph(); r=p.add_run(t); r.bold=b; p.paragraph_format.space_after=Pt(sp)
    if al is not None: p.alignment=al
    return p
J=WD_ALIGN_PARAGRAPH.JUSTIFY
P("Asunción, 22 de diciembre de 2026",al=WD_ALIGN_PARAGRAPH.RIGHT,sp=24)
P("Señor",sp=0); P("Presidente",b=True,sp=0)
P("Instituto Nacional de Tecnología, Normalización y Metrología (INTN)",sp=0); P("Presente",b=True,sp=18)
P("Ref.: Solicitud de Informe Técnico – Tubos de acero galvanizado (electroductos)",b=True,sp=14)
P("ATENAS ENERGIA S.A., RUC 80040465-3, por intermedio de su Despachante de Aduanas SAAVEDRA NIELSEN "
  "MARTIN IGNACIO, RUC 4037677-0, se dirige respetuosamente a Usted a fin de solicitar la emisión del "
  "Informe Técnico correspondiente a la siguiente mercadería, requerido para la Licencia Automática Previa "
  "de Importación de Productos Siderúrgicos (Resolución MIC N° 892/2011):",al=J,sp=12)
t=d.add_table(rows=2,cols=4); t.style="Table Grid"
for i,(h,v) in enumerate([("Mercadería","Electroductos – tubos de acero galvanizado NBR 5597 2 1/2 pulg con rosca NPT"),
                          ("NCM","7306.30.90"),("Cantidad","82 unidades"),("Peso neto","1.388,10 kg")]):
    t.rows[0].cells[i].text=h; t.rows[0].cells[i].paragraphs[0].runs[0].bold=True
    t.rows[1].cells[i].text=v
    for r in t.rows: r.cells[i].paragraphs[0].alignment=WD_ALIGN_PARAGRAPH.CENTER
P("",sp=6)
P("Origen: Brasil – Fabricante: ELECON INDUSTRIA E COMERCIO LTDA – Factura N° 928379 del 23/10/2026.",al=J,sp=24)
P("Sin otro particular, aprovechamos la ocasión para saludarle muy atentamente.",sp=60)
t=d.add_table(rows=1,cols=2)
t.rows[0].cells[0].text="………………………………………\nATENAS ENERGIA S.A.\nRepresentante legal"
t.rows[0].cells[1].text="………………………………………\nSAAVEDRA NIELSEN MARTIN IGNACIO\nDespachante de Aduanas – RUC 4037677-0"
for c in t.rows[0].cells: c.paragraphs[0].alignment=WD_ALIGN_PARAGRAPH.CENTER
d.save(OUT)
subprocess.run(["soffice","--headless","--convert-to","pdf","--outdir",os.path.dirname(OUT),OUT],check=True,capture_output=True)
print(OUT)
