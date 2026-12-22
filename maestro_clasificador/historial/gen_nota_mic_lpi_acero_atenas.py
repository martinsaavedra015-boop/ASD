# Nota al MIC - solicitud LPI acero, Atenas Energia / Elecon 928379 (item 2 del provisorio 597)
from docx import Document
from docx.shared import Pt, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
import subprocess, os
OUT="/home/user/ASD/maestro_clasificador/salidas/ATENAS_ELECON_928379/NOTA MIC LPI ACERO ATENAS 928379.docx"
sub=[("ELECTRODUCTO TUBO DE ACERO GALVANIZADO PESADO 1/2 PULG CON ROSCA NPT COD 19350",342,2277.72),
("ELECTRODUCTO TUBO DE ACERO GALVANIZADO PESADO 3/4 PULG CON ROSCA NPT COD 19360",603,5041.08),
("ELECTRODUCTO TUBO DE ACERO GALVANIZADO PESADO 1 PULG CON ROSCA NPT COD 19370",170,2034.90),
("ELECTRODUCTO TUBO DE ACERO GALVANIZADO PESADO 1 1/4 PULG CON ROSCA NPT COD 19375",394,6327.64),
("ELECTRODUCTO TUBO DE ACERO GALVANIZADO PESADO 1 1/2 PULG CON ROSCA NPT COD 19380",143,2970.11),
("ELECTRODUCTO TUBO DE ACERO GALVANIZADO PESADO 2 PULG CON ROSCA NPT COD 19400",42,1160.04),
("ELECTRODUCTO TUBO DE ACERO GALVANIZADO NBR5597 2 1/2 PULG CON ROSCA NPT COD 19410",82,3495.66)]
NETO,BRUTO=9255.08,9717.84
fob=sum(s[2] for s in sub); assert abs(fob-23307.15)<0.01
def fmt(x,d=2):
    s=f"{x:,.{d}f}"; return s.replace(",","X").replace(".",",").replace("X",".")
# kg neto prorrateado por FOB, ajustando el ultimo para cerrar
kg=[round(NETO*s[2]/fob,2) for s in sub]; kg[-1]=round(NETO-sum(kg[:-1]),2)
d=Document()
st=d.styles["Normal"]; st.font.name="Arial"; st.font.size=Pt(10)
for s in d.sections: s.left_margin=s.right_margin=Cm(2.5); s.top_margin=Cm(1.0); s.bottom_margin=Cm(0.8)
def P(t="",b=False,al=None,sp=6):
    p=d.add_paragraph(); r=p.add_run(t); r.bold=b; p.paragraph_format.space_after=Pt(sp)
    if al: p.alignment=al
    return p
P("Asunción, 22 de diciembre de 2026",al=WD_ALIGN_PARAGRAPH.RIGHT,sp=2)
P("Señor",sp=0); P("Viceministro de Comercio",b=True,sp=0); P("Ministerio de Industria y Comercio (MIC)",sp=0)
P("Presente",b=True,sp=6)
P("Ref.: Solicitud de Licencia Automática Previa de Importación de Productos Siderúrgicos – Res. MIC N° 892/2011 – NCM 7306.30",b=True,sp=6)
p=P("ATENAS ENERGIA S.A., RUC 80040465-3, con domicilio en Camino a Alberdi, ciudad de Alberdi, "
  "por intermedio de su Despachante de Aduanas SAAVEDRA NIELSEN MARTIN IGNACIO, RUC 4037677-0, "
  "se dirige respetuosamente a Usted a fin de solicitar, conforme a la Resolución MIC N° 892/2011 "
  "(Registro de Importadores y Licencia Automática Previa a la Importación de Productos Siderúrgicos, "
  "NCM 7306.30 y 7306.61), la emisión de la Licencia Automática Previa de Importación para la "
  "mercadería detallada a continuación.",sp=8)
p.alignment=WD_ALIGN_PARAGRAPH.JUSTIFY
P("Datos de la operación",b=True,sp=4)
datos=[("Importador","ATENAS ENERGIA S.A. – RUC 80040465-3"),
("Domicilio","Camino a Alberdi, ciudad de Alberdi, Dpto. Ñeembucú"),
("Actividad principal / contacto","[COMPLETAR actividad principal, teléfono y correo]"),
("Registro de Importadores siderúrgicos MIC","[COMPLETAR N° de constancia de inscripción vigente]"),
("Marca","ELECON"),
("Proveedor / exportador","ELECON INDUSTRIA E COMERCIO LTDA – CNPJ 43.486.604/0001-00, Guarulhos SP, Brasil"),
("Factura comercial","928379 del 23/10/2026"),
("País de origen / procedencia","BRASIL / BRASIL"),
("Posición arancelaria","7306.30.90.000X – Tubos de acero soldados, de sección circular (los demás)"),
("Condición de venta","EXW – pago anticipado"),
("Medio de transporte","Terrestre – CRT BR-3592-00070 (Rayo Transporte S.R.L.)"),
("DU-E de exportación","26BR0022254658"),
("Despacho de importación","Provisorio N° 260000000597 – Aduana Puertos y Estibajes"),
("Peso neto / bruto","9.255,08 kg / 9.717,84 kg"),
("Valor FOB / cantidad","USD 23.307,15 – 1.776 unidades – MERCOSUR")]
t=d.add_table(rows=0,cols=2); t.style="Table Grid"; t.autofit=False
for k,v in datos:
    c=t.add_row().cells; c[0].text=k; c[1].text=v
    c[0].paragraphs[0].runs[0].bold=True; c[0].width=Cm(5.5); c[1].width=Cm(10.5)
t.columns[0].width=Cm(5.5); t.columns[1].width=Cm(10.5)
for r in t.rows:
    for c in r.cells:
        for pp in c.paragraphs:
            pp.paragraph_format.space_after=Pt(0)
            for rr in pp.runs: rr.font.size=Pt(8.5)
P("",sp=0)
P("Detalle de la mercadería",b=True,sp=4)
t=d.add_table(rows=1,cols=5); t.style="Table Grid"
for i,h in enumerate(["#","Descripción","Cant. (UN)","Kg neto","FOB USD"]):
    t.rows[0].cells[i].text=h; t.rows[0].cells[i].paragraphs[0].runs[0].bold=True
for i,(s,k) in enumerate(zip(sub,kg),1):
    c=t.add_row().cells
    for j,v in enumerate([str(i),s[0],fmt(s[1],0),fmt(k),fmt(s[2])]): c[j].text=v
c=t.add_row().cells
for j,v in enumerate(["","TOTAL",fmt(1776,0),fmt(NETO),fmt(fob)]):
    c[j].text=v; c[j].paragraphs[0].runs[0].bold=True
t.autofit=False
for j,w in enumerate([0.8,9.2,2,2.2,2.3]): t.columns[j].width=Cm(w)
for r in t.rows:
    for j,w in enumerate([0.8,9.2,2,2.2,2.3]):
        r.cells[j].width=Cm(w)
        for pp in r.cells[j].paragraphs:
            for rr in pp.runs: rr.font.size=Pt(8.5)
            if j>=2: pp.alignment=WD_ALIGN_PARAGRAPH.RIGHT
P("",sp=0)
p=P("Se adjuntan (Art. 5° Res. MIC 892/2011): formulario de solicitud de Licencia Previa de Importación "
  "(en duplicado), constancia de inscripción en el Registro de Importadores de Productos Siderúrgicos, "
  "copia autenticada de la factura comercial, informe técnico / certificado de ensayo del fabricante "
  "(norma NBR 5597/5598), copia legalizada del certificado de origen MERCOSUR N° BR082A18260302208600, lista de empaque y CRT.",sp=8); p.alignment=WD_ALIGN_PARAGRAPH.JUSTIFY
P("Sin otro particular, aprovechamos la ocasión para saludarle muy atentamente.",sp=10)
t=d.add_table(rows=1,cols=2)
t.rows[0].cells[0].text="………………………………………\nATENAS ENERGIA S.A.\nRepresentante legal"
t.rows[0].cells[1].text="………………………………………\nSAAVEDRA NIELSEN MARTIN IGNACIO\nDespachante de Aduanas – RUC 4037677-0"
for c in t.rows[0].cells: c.paragraphs[0].alignment=WD_ALIGN_PARAGRAPH.CENTER
d.save(OUT)
subprocess.run(["soffice","--headless","--convert-to","pdf","--outdir",os.path.dirname(OUT),OUT],check=True,capture_output=True)
print(OUT)
