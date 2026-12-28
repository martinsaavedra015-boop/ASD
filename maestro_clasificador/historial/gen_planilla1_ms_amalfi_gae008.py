# Planilla DINAVISA formato PLANILLA1.xlsx del usuario (B:NCM C:DESCRIPCION factura D:R.S E:VENC F:NOMBRE G:FAB H:MARCA
# I:UNID J:P.TOTAL K:P.NETO L:P.BRUTO; encabezado fila 4). mixsoon MS_PY_GAE_008_261001. Registros del antecedente PLANILLA1.
# Estilo s=3 con registro, s=5 sin registro/en tramite, s=4 fecha.
import sys, zipfile, re
from xml.sax.saxutils import escape
MODELO, SALIDA = sys.argv[1], sys.argv[2]
P10,P90,P34="3304.99.10.000P","3304.99.90.000T","3401.30.00.000N"
CF="MIXSOON CENTELLA ASIATICA / CLEANSING FOAM / ESPUMA LIMPIADORA (Centella Cleansing Foam %s)"
OIL="MIXSOON BEAN CLEANSING OIL / ACEITE LIMPIADOR FACIAL %s"
SUN="MIXSOON BEAN SUN SERUM / SERUM SOL DE FRIJOL 50ML"
TM="MIXSOON PDRN COLLAGEN TINTED MOINSTURIZER / CREMA HIDRATANTE CON COLOR Y COLAGENO 50ML"
# (ncm, desc factura, rs, venc, nombre, unid, fob, neto, bruto)
L=[(P90,"Bean Hydrogel Eye Patch [60ea]_Renewal","24120-2026",None,"Bean Hydrogel Eye Patch Renewal",1440,12096.00,181.44,199.79),
(P90,"Soybean Milk Serum [30ml]","HC-015109-01",48015,"MIXSOON DOBLE FUNCION BLANQUEAMIENTO Y ANTIARRUGAS SOYBEAN MILK SERUM / SUERO DE LECHE DE SOJA 30ML",550,4125.00,62.48,68.80),
(P90,"Bean Sun Serum","HC-014934-01",47955,SUN,1000,7800.00,90.11,99.22),
(P90,"Bean Cleansing Oil [100ml]","HCNSO-008600-01",47945,OIL%"100ml",1700,7650.00,215.84,237.67),
(P34,"Centella Cleansing Foam [150ml]","HCNSO-008599-01",47945,CF%"150ml",1500,8100.00,345.90,380.88),
(P90,"Bean Essence [20ml]","HCNSO-008601-01",47945,"MIXSOON BEAN ESENCE ESENCIA FACIAL DE FRIJOLES HIDRATANTE Y EXFOLIANTE SUAVE 20ml",1434,7743.60,131.64,144.95),
(P10,"Glacier Water Hyaluronic Acid Serum [30ml]","HCNSO-008604-01",47945,"MIXSOON GLACIER WATER HYALURONIC ACID SERUM / SUERO DE ACIDO HIALURONICO DE AGUA GLACIAR 30ml",1000,4500.00,112.41,123.78),
(P10,"Bean Cream [25ml]","-",None,"Bean Cream 25ml",2000,9000.00,105.37,116.03),
(P10,"Centella Toner [30ml]","-",None,"Centella Toner 30ml",4000,7200.00,216.12,237.98),
(P10,"PDRN Collagen Tinted Moisturizer 21 [50ml] (FOC)","HCNSO-012111-01",48113,TM,512,3379.20,60.96,67.12),
(P10,"PDRN Collagen Tinted Moisturizer 17 [50ml] (FOC)","HCNSO-012111-01",48113,TM,512,3379.20,58.97,64.93),
(P90,"Bean Sun Serum (FOC)","HC-014934-01",47955,SUN,400,3120.00,36.04,39.69),
(P90,"Bean Cleansing Oil Miniature(No Box) [20ml] (FOC)","HCNSO-008600-01",47945,OIL%"20ml",2000,2160.00,68.57,75.50),
(P34,"Centella Cleansing Foam Miniature [20ml] (FOC)","HCNSO-008599-01",47945,CF%"20ml",1600,1264.00,67.80,74.66)]
FOC=-13302.40
assert sum(l[5] for l in L)==19648 and abs(sum(l[6] for l in L)-81517)<.01
assert abs(sum(l[7] for l in L)-1753.65)<.02 and abs(sum(l[8] for l in L)-1931)<.02
z=zipfile.ZipFile(MODELO); files={n:z.read(n) for n in z.namelist()}
sst=[]; idx={}
def s(t):
    if t not in idx: idx[t]=len(sst); sst.append(t)
    return idx[t]
num=lambda v: repr(round(v,2))
head=["NCM","DESCRIPCION","R.S","VENCIMIENTO","NOMBRE","FABRICANTE","MARCA","UNID","P. TOTAL","P. NETO","P. BRUTO"]
rows=['<row r="4" spans="2:12" x14ac:dyDescent="0.25">'+"".join(f'<c r="{c}4" t="s"><v>{s(h)}</v></c>' for c,h in zip("BCDEFGHIJKL",head))+'</row>']
r=5
for nc,de,rs,ve,no,u,fob,ne,br in L:
    st="3" if ve else "5"
    T=lambda c,t: f'<c r="{c}{r}" s="{st}" t="s"><v>{s(t)}</v></c>'
    N=lambda c,v: f'<c r="{c}{r}" s="{st}"><v>{v}</v></c>'
    c=[T("B",nc),T("C",de),T("D",rs),(f'<c r="E{r}" s="4"><v>{ve}</v></c>' if ve else T("E","-")),T("F",no),T("G","PARKET INC"),T("H","MIXSOON"),
       N("I",u),N("J",num(fob)),N("K",num(ne)),N("L",num(br))]
    rows.append(f'<row r="{r}" spans="2:12" x14ac:dyDescent="0.25">'+"".join(c)+'</row>'); r+=1
last=r-1; t1,t2,t3=r,r+1,r+2
rows.append(f'<row r="{t1}" spans="2:12" x14ac:dyDescent="0.25">'+"".join(f'<c r="{c}{t1}"><f>SUM({c}5:{c}{last})</f></c>' for c in "IJKL")+'</row>')
rows.append(f'<row r="{t2}" spans="2:12" x14ac:dyDescent="0.25"><c r="F{t2}" t="s"><v>{s("FOC (SIN CARGO)")}</v></c><c r="J{t2}"><v>{num(FOC)}</v></c></row>')
rows.append(f'<row r="{t3}" spans="2:12" x14ac:dyDescent="0.25"><c r="F{t3}" t="s"><v>{s("TOTAL A PAGAR")}</v></c><c r="J{t3}"><f>SUM(J{t1}:J{t2})</f></c></row>')
sh=files["xl/worksheets/sheet1.xml"].decode()
sh=re.sub(r"<sheetData>.*</sheetData>","<sheetData>"+"".join(rows)+"</sheetData>",sh,flags=re.S)
sh=re.sub(r'<dimension ref="[^"]*"/>',f'<dimension ref="B4:L{t3}"/>',sh)
sh=re.sub(r'<autoFilter ref="[^"]*"',f'<autoFilter ref="B4:L{t3}"',sh)
sh=sh.replace('width="42" hidden="1" customWidth="1"','width="42" customWidth="1"')
files["xl/worksheets/sheet1.xml"]=sh.encode()
files["xl/sharedStrings.xml"]=('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n<sst xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main" count="%d" uniqueCount="%d">'%(len(sst),len(sst))+"".join(f"<si><t>{escape(t)}</t></si>" for t in sst)+"</sst>").encode()
files.pop("xl/calcChain.xml",None)
files["xl/_rels/workbook.xml.rels"]=re.sub(rb'<Relationship Id="rId\d+" Type="[^"]*/calcChain" Target="calcChain.xml"/>',b"",files["xl/_rels/workbook.xml.rels"])
files["[Content_Types].xml"]=re.sub(rb'<Override PartName="/xl/calcChain.xml"[^>]*/>',b"",files["[Content_Types].xml"])
wb=files["xl/workbook.xml"].decode()
wb=re.sub(r"<calcPr[^>]*/>",'<calcPr calcId="191029" fullCalcOnLoad="1"/>',wb) if "<calcPr" in wb else wb.replace("</workbook>",'<calcPr calcId="191029" fullCalcOnLoad="1"/></workbook>')
files["xl/workbook.xml"]=wb.encode()
with zipfile.ZipFile(SALIDA,"w",zipfile.ZIP_DEFLATED) as o:
    for n in z.namelist():
        if n in files: o.writestr(n, files[n])
print(SALIDA)
