# Planilla DINAVISA formato del usuario (PLANILLA_MS_PY_GAE_007_260904.xlsx): mixsoon MS_PY_GAE_008_261001.
# Edita el XML del modelo (sin openpyxl) para que abra en Excel. Una fila por linea de factura; FOC restado en K.
import sys, zipfile, re
from xml.sax.saxutils import escape
MODELO, SALIDA = sys.argv[1], sys.argv[2]
TM="MIXSOON PDRN COLLAGEN TINTED MOINSTURIZER / CREMA HIDRATANTE CON COLOR Y COLAGENO 50ML"
P10,P90,P34="3304.99.10.000P","3304.99.90.000T","3401.30.00.000N"
# (pa, rs, venc_serial, desc, presentacion, unidades, fob, neto, bruto)  pesos = planilla DINAVISA (estimados por volumen)
L=[(P90,"-",None,"Bean Hydrogel Eye Patch [60ea]_Renewal","60 UNID",1440,12096.00,181.44,199.79),
(P10,"-",None,"Soybean Milk Serum [30ml]","30ML",550,4125.00,62.48,68.80),
(P90,"-",None,"Bean Sun Serum","-",1000,7800.00,90.11,99.22),
(P34,"-",None,"Bean Cleansing Oil [100ml]","100ML",1700,7650.00,215.84,237.67),
(P34,"HCNSO-008599-01",47945,"MIXSOON CENTELLA ASIATICA / CLEANSING FOAM / ESPUMA LIMPIADORA 150ML","150ML",1500,8100.00,345.90,380.88),
(P10,"-",None,"Bean Essence [20ml]","20ML",1434,7743.60,131.64,144.95),
(P10,"-",None,"Glacier Water Hyaluronic Acid Serum [30ml]","30ML",1000,4500.00,112.41,123.78),
(P10,"-",None,"Bean Cream [25ml]","25ML",2000,9000.00,105.37,116.03),
(P10,"-",None,"Centella Toner [30ml]","30ML",4000,7200.00,216.12,237.98),
(P10,"HCNSO-012111-01",48113,TM+" (21)","50ML",512,3379.20,60.96,67.12),
(P10,"HCNSO-012111-01",48113,TM+" (17)","50ML",512,3379.20,58.97,64.93),
(P90,"-",None,"Bean Sun Serum (FOC)","-",400,3120.00,36.04,39.69),
(P34,"-",None,"Bean Cleansing Oil Miniature(No Box) [20ml]","20ML",2000,2160.00,68.57,75.50),
(P34,"HCNSO-008599-01",47945,"MIXSOON CENTELLA ASIATICA / CLEANSING FOAM / ESPUMA LIMPIADORA MINIATURE 20ML","20ML",1600,1264.00,67.80,74.66)]
FOC=-13302.40
assert sum(l[5] for l in L)==19648 and abs(sum(l[6] for l in L)-81517)<.01
assert abs(sum(l[7] for l in L)-1753.65)<.02 and abs(sum(l[8] for l in L)-1931)<.02, (sum(l[7] for l in L),sum(l[8] for l in L))
z=zipfile.ZipFile(MODELO); files={n:z.read(n) for n in z.namelist()}
sst=[]; idx={}
def s(t):
    if t not in idx: idx[t]=len(sst); sst.append(t)
    return idx[t]
head=["P.A","R.S.","VENCIMIENTO","DESCRIPCION","FABRICANTE","MARCA","ACLARACION","PRESENTACION","UNIDADES","P. TOTAL","P. NETO","P. BRUTO"]
hs=["3","3","3","3","3","3","4","4","3","3","3","3"]
num=lambda v: repr(round(v,2))
rows=['<row r="3" spans="2:13" x14ac:dyDescent="0.3">'+"".join(f'<c r="{c}3" s="{st}" t="s"><v>{s(h)}</v></c>' for c,h,st in zip("BCDEFGHIJKLM",head,hs))+'</row>']
r=4
for pa,rs,ve,de,pr,u,fob,ne,br in L:
    c=[f'<c r="B{r}" t="s"><v>{s(pa)}</v></c>', f'<c r="C{r}" s="2" t="s"><v>{s(rs)}</v></c>',
       (f'<c r="D{r}" s="5"><v>{ve}</v></c>' if ve else f'<c r="D{r}" t="s"><v>{s("-")}</v></c>'),
       f'<c r="E{r}" t="s"><v>{s(de)}</v></c>', f'<c r="F{r}" t="s"><v>{s("PARKET INC")}</v></c>', f'<c r="G{r}" t="s"><v>{s("MIXSOON")}</v></c>',
       f'<c r="H{r}"><v>1</v></c>', f'<c r="I{r}" t="s"><v>{s(pr)}</v></c>', f'<c r="J{r}"><v>{u}</v></c>',
       f'<c r="K{r}"><v>{num(fob)}</v></c>', f'<c r="L{r}"><v>{num(ne)}</v></c>', f'<c r="M{r}"><v>{num(br)}</v></c>']
    rows.append(f'<row r="{r}" spans="2:13" x14ac:dyDescent="0.3">'+"".join(c)+'</row>'); r+=1
last=r-1; t1,t2,t3=r,r+1,r+2
rows.append(f'<row r="{t1}" spans="2:13" x14ac:dyDescent="0.3">'+"".join(f'<c r="{c}{t1}"><f>SUM({c}4:{c}{last})</f></c>' for c in "JKLM")+'</row>')
rows.append(f'<row r="{t2}" spans="2:13" x14ac:dyDescent="0.3"><c r="E{t2}" t="s"><v>{s("FOC (SIN CARGO)")}</v></c><c r="K{t2}"><v>{num(FOC)}</v></c></row>')
rows.append(f'<row r="{t3}" spans="2:13" x14ac:dyDescent="0.3"><c r="E{t3}" t="s"><v>{s("TOTAL A PAGAR")}</v></c><c r="K{t3}"><f>SUM(K{t1}:K{t2})</f></c></row>')
sh=files["xl/worksheets/sheet1.xml"].decode()
sh=re.sub(r"<sheetData>.*</sheetData>","<sheetData>"+"".join(rows)+"</sheetData>",sh,flags=re.S)
sh=re.sub(r'<dimension ref="[^"]*"/>',f'<dimension ref="B3:M{t3}"/>',sh)
files["xl/worksheets/sheet1.xml"]=sh.encode()
files["xl/sharedStrings.xml"]=('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n<sst xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main" count="%d" uniqueCount="%d">'%(len(sst),len(sst))+"".join(f"<si><t>{escape(t)}</t></si>" for t in sst)+"</sst>").encode()
# sin calcChain + recalculo al abrir
files.pop("xl/calcChain.xml",None)
files["xl/_rels/workbook.xml.rels"]=re.sub(rb'<Relationship Id="rId\d+" Type="[^"]*/calcChain" Target="calcChain.xml"/>',b"",files["xl/_rels/workbook.xml.rels"])
files["[Content_Types].xml"]=files["[Content_Types].xml"].replace(b'<Override PartName="/xl/calcChain.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.calcChain+xml"/>',b"")
wb=files["xl/workbook.xml"].decode()
wb=re.sub(r"<calcPr[^>]*/>",'<calcPr calcId="191029" fullCalcOnLoad="1"/>',wb) if "<calcPr" in wb else wb.replace("</workbook>",'<calcPr calcId="191029" fullCalcOnLoad="1"/></workbook>')
files["xl/workbook.xml"]=wb.encode()
with zipfile.ZipFile(SALIDA,"w",zipfile.ZIP_DEFLATED) as o:
    for n in z.namelist():
        if n in files: o.writestr(z.getinfo(n) if n!="xl/calcChain.xml" else n, files[n])
print(SALIDA)
