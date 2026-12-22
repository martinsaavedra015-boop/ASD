# Nota al INTN pidiendo informe tecnico (ensayo) - electroductos Atenas/Elecon 928379
# Requisito Art. 5 f) Res. MIC 892/2011 (LPI productos siderurgicos)
from docx import Document
from docx.shared import Pt, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
import subprocess, os
OUT="/home/user/ASD/maestro_clasificador/salidas/ATENAS_ELECON_928379/NOTA INTN INFORME TECNICO ATENAS 928379.docx"
sub=[("ELECTRODUCTO TUBO DE ACERO GALVANIZADO PESADO 1/2 PULG CON ROSCA NPT COD 19350",342,2277.72),
("ELECTRODUCTO TUBO DE ACERO GALVANIZADO PESADO 3/4 PULG CON ROSCA NPT COD 19360",603,5041.08),
("ELECTRODUCTO TUBO DE ACERO GALVANIZADO PESADO 1 PULG CON ROSCA NPT COD 19370",170,2034.90),
("ELECTRODUCTO TUBO DE ACERO GALVANIZADO PESADO 1 1/4 PULG CON ROSCA NPT COD 19375",394,6327.64),
("ELECTRODUCTO TUBO DE ACERO GALVANIZADO PESADO 1 1/2 PULG CON ROSCA NPT COD 19380",143,2970.11),
("ELECTRODUCTO TUBO DE ACERO GALVANIZADO PESADO 2 PULG CON ROSCA NPT COD 19400",42,1160.04),
("ELECTRODUCTO TUBO DE ACERO GALVANIZADO NBR5597 2 1/2 PULG CON ROSCA NPT COD 19410",82,3495.66)]
NETO=9255.08; fob=sum(s[2] for s in sub)
def fmt(x,d=2): return f"{x:,.{d}f}".replace(",","X").replace(".",",").replace("X",".")
kg=[round(NETO*s[2]/fob,2) for s in sub]; kg[-1]=round(NETO-sum(kg[:-1]),2)
d=Document(); st=d.styles["Normal"]; st.font.name="Arial"; st.font.size=Pt(10)
for s in d.sections: s.left_margin=s.right_margin=Cm(2.5); s.top_margin=Cm(1.2); s.bottom_margin=Cm(1.0)
def P(t="",b=False,al=None,sp=6):
    p=d.add_paragraph(); r=p.add_run(t); r.bold=b; p.paragraph_format.space_after=Pt(sp)
    if al is not None: p.alignment=al
    return p
J=WD_ALIGN_PARAGRAPH.JUSTIFY
P("Asunción, 22 de diciembre de 2026",al=WD_ALIGN_PARAGRAPH.RIGHT,sp=6)
P("Señor",sp=0); P("Presidente",b=True,sp=0)
P("Instituto Nacional de Tecnología, Normalización y Metrología (INTN)",sp=0); P("Presente",b=True,sp=8)
P("Ref.: Solicitud de inspección, muestreo, ensayo e Informe Técnico – Tubos de acero (electroductos) – NCM 7306.30.90",b=True,sp=8)
P("ATENAS ENERGIA S.A., RUC 80040465-3, por intermedio de su Despachante de Aduanas SAAVEDRA NIELSEN "
  "MARTIN IGNACIO, RUC 4037677-0, se dirige respetuosamente a Usted a fin de solicitar la inspección, "
  "toma de muestras y ensayos de la mercadería detallada a continuación, y la emisión del correspondiente "
  "INFORME TÉCNICO de conformidad con la norma de fabricación declarada (ABNT NBR 5597 / NBR 5598 – "
  "electroductos de acero galvanizado con rosca NPT).",al=J,sp=6)
P("El informe es requerido para la tramitación de la Licencia Automática Previa de Importación de "
  "Productos Siderúrgicos ante el Ministerio de Industria y Comercio, conforme al Art. 5°, inciso f) de la "
  "Resolución MIC N° 892/2011, y para la liberación del despacho de importación correspondiente.",al=J,sp=8)
P("Datos de la mercadería",b=True,sp=4)
datos=[("Importador","ATENAS ENERGIA S.A. – RUC 80040465-3"),
("Fabricante / exportador","ELECON INDUSTRIA E COMERCIO LTDA – Guarulhos SP, Brasil"),
("Marca / país de origen","ELECON / BRASIL"),
("Factura comercial","928379 del 23/10/2026"),
("Certificado de origen","MERCOSUR N° BR082A18260302208600"),
("Transporte","Terrestre – CRT BR-3592-00070"),
("Despacho de importación","Provisorio N° 260000000597 – Aduana Puertos y Estibajes"),
("Ubicación de la mercadería","[COMPLETAR depósito / dirección para la inspección]"),
("Cantidad / peso neto / FOB","1.776 unidades – 9.255,08 kg – USD 23.307,15"),
("Contacto","[COMPLETAR nombre, teléfono y correo]")]
t=d.add_table(rows=0,cols=2); t.style="Table Grid"; t.autofit=False
for k,v in datos:
    c=t.add_row().cells; c[0].text=k; c[1].text=v; c[0].paragraphs[0].runs[0].bold=True
t.columns[0].width=Cm(5.5); t.columns[1].width=Cm(10.5)
for r in t.rows:
    r.cells[0].width=Cm(5.5); r.cells[1].width=Cm(10.5)
    for c in r.cells:
        for pp in c.paragraphs:
            pp.paragraph_format.space_after=Pt(0)
            for rr in pp.runs: rr.font.size=Pt(8.5)
P("",sp=0); P("Detalle",b=True,sp=4)
W=[0.8,9.2,2,2.2,2.3]
t=d.add_table(rows=1,cols=5); t.style="Table Grid"; t.autofit=False
for i,h in enumerate(["#","Descripción","Cant. (UN)","Kg neto","FOB USD"]):
    t.rows[0].cells[i].text=h; t.rows[0].cells[i].paragraphs[0].runs[0].bold=True
for i,(s,k) in enumerate(zip(sub,kg),1):
    c=t.add_row().cells
    for j,v in enumerate([str(i),s[0],fmt(s[1],0),fmt(k),fmt(s[2])]): c[j].text=v
c=t.add_row().cells
for j,v in enumerate(["","TOTAL",fmt(1776,0),fmt(NETO),fmt(fob)]):
    c[j].text=v; c[j].paragraphs[0].runs[0].bold=True
for j,w in enumerate(W): t.columns[j].width=Cm(w)
for r in t.rows:
    for j,w in enumerate(W):
        r.cells[j].width=Cm(w)
        for pp in r.cells[j].paragraphs:
            pp.paragraph_format.space_after=Pt(0)
            for rr in pp.runs: rr.font.size=Pt(8.5)
            if j>=2: pp.alignment=WD_ALIGN_PARAGRAPH.RIGHT
P("",sp=0)
P("Se adjuntan: copia de la factura comercial, lista de empaque, certificado de origen, CRT y ficha "
  "técnica / catálogo del fabricante. Quedamos a disposición para coordinar la fecha de inspección y "
  "abonar los aranceles correspondientes al servicio.",al=J,sp=6)
P("Sin otro particular, aprovechamos la ocasión para saludarle muy atentamente.",sp=24)
t=d.add_table(rows=1,cols=2)
t.rows[0].cells[0].text="………………………………………\nATENAS ENERGIA S.A.\nRepresentante legal"
t.rows[0].cells[1].text="………………………………………\nSAAVEDRA NIELSEN MARTIN IGNACIO\nDespachante de Aduanas – RUC 4037677-0"
for c in t.rows[0].cells: c.paragraphs[0].alignment=WD_ALIGN_PARAGRAPH.CENTER
d.save(OUT)
subprocess.run(["soffice","--headless","--convert-to","pdf","--outdir",os.path.dirname(OUT),OUT],check=True,capture_output=True)
print(OUT)
