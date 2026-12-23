# Nota al MIC - Licencia Previa de Importacion (siderurgicos) - Atenas/Elecon 502284
# Formato SIMPLE segun modelo del usuario (nota Man Pizzo cables, 08/07/2026)
from docx import Document
from docx.shared import Pt, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
import subprocess, os
OUT="/home/user/ASD/maestro_clasificador/salidas/ATENAS_ELECON_502284/NOTA MIC LPI ACERO ATENAS 502284.docx"
d=Document(); s=d.sections[0]
s.page_width=Cm(21); s.page_height=Cm(29.7)
s.top_margin=Cm(5); s.bottom_margin=Cm(2.5); s.left_margin=Cm(3); s.right_margin=Cm(2.5)
st=d.styles["Normal"]; st.font.name="Times New Roman"; st.font.size=Pt(12)
def P(t="",al=None,sp=6,ind=None):
    p=d.add_paragraph(); p.paragraph_format.space_after=Pt(sp)
    if t: p.add_run(t)
    if al is not None: p.alignment=al
    if ind: p.paragraph_format.first_line_indent=ind
    return p
P("Asunción, 23 de diciembre del 2026.",sp=24)
p=P(sp=0); p.add_run("SU EXCELENCIA SEÑOR")
p=P(sp=0); p.add_run("MINISTRO DE INDUSTRIA Y COMERCIO")
p=P(sp=18); r=p.add_run("E.        S.        D."); r.underline=True
P("De nuestra consideración.",sp=12)
p=P(al=WD_ALIGN_PARAGRAPH.JUSTIFY,ind=Cm(1.5),sp=6)
p.add_run("Tengo el agrado de dirigirme a Ud., con la intención de solicitar por donde corresponda la ")
p.add_run("LICENCIA").bold=True
p.add_run(" PREVIA de importación de productos siderúrgicos, conforme a la Resolución MIC N° 892/2011, "
          "para la firma ATENAS ENERGIA S.A. (RUC 80040465-3), para el desaduanamiento de 189 unidades de tubos "
          "de acero galvanizado soldados (electroductos NBR 5597 de 2 1/2\"), NCM 7306.30.90, de origen Brasil, "
          "con un peso neto de 3.591,00 kg y un valor FOB de USD 8.057,07, amparado por la factura comercial Nro: ")
p.add_run("502284").bold=True
p.add_run(", ingresados ante la Administración de Aduana de ")
p.add_run("SOLUCION LOGISTICA").bold=True
p.add_run(", tramitada mediante la Solicitud VUI N° ")
p.add_run("26VUISOL__________").bold=True
p.add_run(".")
p=P(al=WD_ALIGN_PARAGRAPH.JUSTIFY,ind=Cm(1.5),sp=0)
p.add_run("Sin otro particular, hago propicia la ocasión para saludarlo muy atentamente con el respeto que Ud., se merece.")
for _ in range(6): P(sp=0)
P("………………………………………",al=WD_ALIGN_PARAGRAPH.RIGHT,sp=0)
P("ATENAS ENERGIA S.A.",al=WD_ALIGN_PARAGRAPH.RIGHT,sp=0)
d.save(OUT)
subprocess.run(["soffice","--headless","--convert-to","pdf","--outdir",os.path.dirname(OUT),OUT],check=True,capture_output=True)
print(OUT)
