# Nota solicitud de ENTREGA DE EFECTOS PERSONALES USADOS por expediente (EQNAC), modelo expediente 26000162456X.
# Datos del BL Hapag-Lloyd: FANU3039492, precinto HLD2952260, 219 bultos, 3.284 kg, 18,8 m3. Completar los [ ].
from docx import Document
from docx.shared import Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH as A
d=Document(); st=d.styles["Normal"]; st.font.name="Arial"; st.font.size=Pt(12)
def p(t="",al=A.JUSTIFY,b=False):
    q=d.add_paragraph(); q.alignment=al; r=q.add_run(t); r.bold=b; return q
p("[CIUDAD], [DIA] de [MES] de [AÑO]",A.RIGHT)
p("Señor/a:",A.LEFT,True); p("ADMINISTRADOR/A DE LA ADUANA DE [ADUANA]",A.LEFT,True); p("Presente:",A.LEFT,True); p()
p("Tengo el agrado de dirigirme a Usted, con el objeto de solicitar se sirva autorizar por donde corresponda la "
  "ENTREGA DE EFECTOS PERSONALES Y DEL HOGAR USADOS, consistente en (219) BULTOS de EFECTOS PERSONALES USADOS "
  "con 3.284 Kilos Brutos, contenidos en el contenedor FANU3039492 (precinto HLD2952260), consignado al/a la Sr./Sra. "
  "[NOMBRE DEL CONSIGNATARIO], [INMIGRANTE CON CARNET DE ADMISION TEMPORARIA/PERMANENTE N° ...] / [CEDULA DE IDENTIDAD N° ...], "
  "con Registro de Entrada Exterior N° [..........], amparado por el CONOCIMIENTO N° [BL HAPAG-LLOYD], procedente de VALENCIA - ESPAÑA, con transbordo en Buenos Aires (buque CONAY II viaje 2701, arribo estimado a Asuncion el 12/01/2027).")
p("La presente solicitud se fundamenta en el Art. 225 de la Ley N° 2422/04 Código Aduanero, el Art. 291 del Decreto N° 4672/05 "
  "(equipaje no acompañado), la Resolución DNA N° 570/10, la Circular DNA N° 18/14 y la Ley N° 7143/23, tratándose de efectos "
  "personales usados no destinados al comercio, cuyo propietario no detenta la condición de comerciante.")
p("Se adjuntan: copia de cédula de identidad / pasaporte, carnet de admisión expedido por la Dirección General de Migraciones, "
  "conocimiento de embarque, constancia de inscripción como importador ocasional y compromiso de devolución del contenedor.")
p("Sin otro particular, aprovecho la oportunidad para saludarlo/a muy atentamente.")
for _ in range(3): p()
t=d.add_table(rows=1,cols=2)
t.cell(0,0).text="[NOMBRE DEL CONSIGNATARIO]\nIMPORTADOR OCASIONAL\n[DOCUMENTO N°]"
t.cell(0,1).text="SAAVEDRA NIELSEN MARTIN IGNACIO\nDESPACHANTE DE ADUANAS\nRUC 4037677-0"
for c in t.rows[0].cells:
    for q in c.paragraphs: q.alignment=A.CENTER
d.save("/home/user/ASD/maestro_clasificador/salidas/EFECTOS_PERSONALES_FANU3039492/NOTA ENTREGA EFECTOS PERSONALES FANU3039492.docx")
