# Planilla DINAVISA - Grupo Amalfi / PARKET INC (mixsoon) - Invoice MS_PY_GAE_008_261001 (16/12/2026), aereo HAWB FEI2082017
# Formato = plantillas/PLANILLA_DINAVISA_AMALFI_DRALTHEA_GAE007.xlsx. Pesos por producto ESTIMADOS: bruto del pallet/total
# (1.931 kg PL) repartido por volumen de cajas; neto = bruto x 1.753,65/1.931.
import openpyxl, copy
R="/home/user/ASD/maestro_clasificador"
V=lambda a,b,c: a*b*c/1e6
# producto: (ncm, nomen, nombre, presentacion ml, unidades, fob, cajas, volumen litros, aclaracion, foc)
S="260*260*235"
P=[("3304.99.90.000","Las demas","MIXSOON BEAN HYDROGEL EYE PATCH 60 UNIDADES","60 PARCHES",1440,12096.00,20,20*V(505,260,195),"72 UNIDADES DE 60 PARCHES CADA CAJA",""),
("3304.99.10.000","Cremas de belleza y cremas nutritivas; lociones tonicas","MIXSOON SOYBEAN MILK SERUM 30ML","30ML",550,4125.00,11,11*V(475,250,135),"50 UNIDADES DE 30ML CADA CAJA",""),
("3304.99.90.000","Las demas","MIXSOON BEAN SUN SERUM","-",1400,10920.00,28,28*V(340,220,170),"50 UNIDADES CADA CAJA","400 U FOC (USD 3.120)"),
("3401.30.00.000","Productos y preparaciones organicos tensoactivos para el lavado de la piel","MIXSOON BEAN CLEANSING OIL 100ML","100ML",1700,7650.00,34,34*V(410,230,190),"50 UNIDADES DE 100ML CADA CAJA",""),
("3401.30.00.000","Productos y preparaciones organicos tensoactivos para el lavado de la piel","MIXSOON CENTELLA CLEANSING FOAM 150ML","150ML",1500,8100.00,30,30*V(485,315,213),"50 UNIDADES DE 150ML CADA CAJA",""),
("3304.99.10.000","Cremas de belleza y cremas nutritivas; lociones tonicas","MIXSOON BEAN ESSENCE 20ML","20ML",1434,7743.60,19,18*V(445,370,120)+V(260,260,235),"80 UNIDADES DE 20ML CADA CAJA",""),
("3304.99.10.000","Cremas de belleza y cremas nutritivas; lociones tonicas","MIXSOON GLACIER WATER HYALURONIC ACID SERUM 30ML","30ML",1000,4500.00,20,20*V(470,250,135),"50 UNIDADES DE 30ML CADA CAJA",""),
("3304.99.10.000","Cremas de belleza y cremas nutritivas; lociones tonicas","MIXSOON BEAN CREAM 25ML","25ML",2000,9000.00,10,10*V(335,335,265),"200 UNIDADES DE 25ML CADA CAJA",""),
("3304.99.10.000","Cremas de belleza y cremas nutritivas; lociones tonicas","MIXSOON CENTELLA TONER 30ML","30ML",4000,7200.00,20,20*V(345,340,260),"200 UNIDADES DE 30ML CADA CAJA",""),
("3304.99.10.000","Cremas de belleza y cremas nutritivas; lociones tonicas","MIXSOON PDRN COLLAGEN TINTED MOISTURIZER 21 / CREMA HIDRATANTE CON COLOR Y COLAGENO 50ML","50ML",512,3379.20,8,8*V(420,320,160),"64 UNIDADES DE 50ML CADA CAJA","FOC"),
("3304.99.10.000","Cremas de belleza y cremas nutritivas; lociones tonicas","MIXSOON PDRN COLLAGEN TINTED MOISTURIZER 17 / CREMA HIDRATANTE CON COLOR Y COLAGENO 50ML","50ML",512,3379.20,8,7*V(420,320,160)+V(260,260,235),"64 UNIDADES DE 50ML CADA CAJA","FOC"),
("3401.30.00.000","Productos y preparaciones organicos tensoactivos para el lavado de la piel","MIXSOON BEAN CLEANSING OIL MINIATURE 20ML","20ML",2000,2160.00,10,10*V(300,300,215),"200 UNIDADES DE 20ML CADA CAJA","FOC"),
("3401.30.00.000","Productos y preparaciones organicos tensoactivos para el lavado de la piel","MIXSOON CENTELLA CLEANSING FOAM MINIATURE 20ML","20ML",1600,1264.00,8,8*V(325,320,230),"200 UNIDADES DE 20ML CADA CAJA","FOC")]
assert sum(p[4] for p in P)==19648 and abs(sum(p[5] for p in P)-81517)<.01 and sum(p[6] for p in P)==226
tv=sum(p[7] for p in P); br=[round(1931*p[7]/tv,2) for p in P]; br[-1]=round(br[-1]+1931-sum(br),2)
ne=[round(b*1753.65/1931,2) for b in br]; ne[-1]=round(ne[-1]+1753.65-sum(ne),2)
wb=openpyxl.load_workbook(R+"/plantillas/PLANILLA_DINAVISA_AMALFI_DRALTHEA_GAE007.xlsx"); ws=wb.active
ws.title="SOLICITUD DINAVISA"
sty=[copy.copy(ws.cell(13,c)._style) for c in range(1,22)]; tsty=[copy.copy(ws.cell(20,c)._style) for c in range(1,22)]; nsty=copy.copy(ws.cell(21,1)._style)
for r in range(13,ws.max_row+1):
    for c in range(1,22): ws.cell(r,c).value=None
ws["A1"]="SOLICITUD IMPORTACION DINAVISA - GRUPO AMALFI E.A.S. - COSMETICOS MIXSOON (PARKET INC) - FACTURA MS_PY_GAE_008_261001"
ws["C6"]="25/12/2026 (HAWB FEI2082017 / MAWB 006-5765 8904 Delta, Incheon ICN - ATL - MIA - ASU, 6 pallets 1.937 kg)"
ws["C7"]="PARKET INC - COREA DEL SUR - SEOUL - #202, 6, DOSAN-DAERO 45-GIL, GANGNAM-GU"
ws["C9"]="NO (una linea por producto, como 26DNVPDN0100342M)"
ws["C10"]="MS_PY_GAE_008_261001 del 16/12/2026 - FOB - total USD 81.517,00 (FOC USD 13.302,40, a pagar USD 68.214,60) - pago T/T anticipado"
r=13
for i,(p,b,n) in enumerate(zip(P,br,ne),1):
    reg,venc=("HCNSO-012111-01","22/09/2031") if "TINTED" in p[2] else ("COMPLETAR","COMPLETAR")
    vals=[i,p[0],p[1],"Ninguno","SI",reg,"NO",venc,p[2],p[2].replace("MIXSOON ",""),"COREA DEL SUR","PARKET INC","MIXSOON",p[4],"UNIDAD",p[3],p[4],"UNIDAD",n,b,p[5]]
    for c,v in enumerate(vals,1): ws.cell(r,c).value=v; ws.cell(r,c)._style=copy.copy(sty[c-1])
    r+=1
last=r-1
for c in range(1,22): ws.cell(r,c)._style=copy.copy(tsty[c-1])
ws.cell(r,10).value="TOTAL"
for c,L in ((14,"N"),(17,"Q"),(19,"S"),(20,"T"),(21,"U")): ws.cell(r,c).value=f"=SUM({L}13:{L}{last})"
notas=["DOCUMENTOS A ADJUNTAR:",
"- FACTURA COMERCIAL MS_PY_GAE_008_261001 del 16/12/2026",
"- LISTA DE EMPAQUE MS_PY_GAE_008_261001 del 16/12/2026",
"- GUIA AEREA HAWB FEI2082017 / MAWB 006-5765 8904 del 25/12/2026",
"- NOTA HCNSO-012111-01 (Tinted Moisturizer, de la autorizacion 26DNVPDN0100342M del 19/11/2026) + notas de los demas productos (COMPLETAR)",
"NOTAS:",
"- MARCA: MIXSOON (prefijo MS de la factura; los documentos no la nombran). Si el registro esta a nombre de otra marca, cambiar.",
"- FOC (sin cargo): Tinted Moisturizer 21 y 17, Bean Sun Serum 400 u, Cleansing Oil Mini y Foam Mini. Se declaran con el valor de la factura (USD 13.302,40); total FOB USD 81.517,00.",
"- Bean Sun Serum: 1.000 u pagas + 400 u FOC = 1.400 u en una sola linea.",
"- PESOS ESTIMADOS: la lista de empaque solo da bruto por pallet y neto total (1.753,65 kg). Bruto 1.931 kg repartido por volumen de cajas; neto proporcional. Guia aerea: 1.937 kg.",
"- ANTECEDENTE 26DNVPDN0100342M (MS_PY_GAE_009, autorizada 19/11/2026): Tinted Moisturizer 3304.99.10 HCNSO-012111-01 vence 22/09/2031; Soondy Esencia Centella 30ML 3304.99.90 en tramite 25261-2026 (no viene ahora); Bean Collagen Hydrogel Mask 35G 3304.99.90 HC-015726-01 vence 30/10/2031 (NO es el Eye Patch 60 parches de esta factura: confirmar si el registro lo cubre). Formato del antecedente: presentacion UNIDAD, aclaracion = contenido.",
"- NCM: protector solar 3304.99.90; parches de ojos 3304.99.90; serums, esencia, crema y tonico 3304.99.10; cleansing oil y espumas limpiadoras 3401.30 (como Dr.Althea/TTVV) -> el item del despacho pide LPI MIC.",
"- Cajas: 226 cajas de producto (la lista de empaque dice 227 C/T; las cajas 193 y 199 de 260x260x235 son mixtas)."]
for k,t in enumerate(notas): ws.cell(r+1+k,1).value=t; ws.cell(r+1+k,1)._style=copy.copy(nsty)
out=R+"/salidas/AMALFI_MIXSOON_GAE008/PLANILLA DINAVISA AMALFI MIXSOON GAE008.xlsx"
import os; os.makedirs(os.path.dirname(out),exist_ok=True); wb.save(out)
for p,b,n in zip(P,br,ne): print(p[0],p[2][:45],p[6],p[4],n,b,p[5])
print(sum(p[6] for p in P),sum(ne),sum(br))
