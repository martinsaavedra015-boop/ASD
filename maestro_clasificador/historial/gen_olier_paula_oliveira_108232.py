# Olier S.A. / Paula Oliveira Moveis (Tocantins MG) - Factura 108232 (05/10/2026, archivo LNP-458-26), FCA Tocantins, REALES.
# CRT BR.3706.00602 (TRIN), CO BR036A18260004491000 (FIEMG, ampara las 21 lineas). 1 NCM -> 1 item con 21 subitems.
import sys,os,re,subprocess
R="/home/user/ASD/maestro_clasificador"; sys.path.insert(0,R+"/src")
from generar_salida import generar_orden_notas, generar_csv
from orden_builder import formato_decimal as fd
N=lambda s: float(s.replace(".","").replace(",","."))
inv=subprocess.run(["pdftotext","-layout",sys.argv[1],"-"],capture_output=True,text=True).stdout
pl=subprocess.run(["pdftotext","-layout",sys.argv[2],"-"],capture_output=True,text=True).stdout
rx=lambda t:[re.split(r" {2,}",l.strip()) for l in t.splitlines() if re.match(r"^ *\d{1,2} +\d{1,3} +",l)]
I=rx(inv); P=rx(pl); assert len(I)==len(P)==21,(len(I),len(P))
L=[]
for a,b in zip(I,P):
    q=int(a[1]); cod=a[2]; desc=a[3]; cor=a[4]; tec=a[5]; assert a[6]=="94016100"
    fob=N(a[-1].replace("R$","").strip()); ne=N(b[-5]); br=N(b[-4]); assert int(b[1])==q and N(b[-5])==N(a[7])
    d=re.sub(r"\s+"," ",f"{desc} COR {cor} {tec} COD {cod.replace('.',' ')}".replace("ESOFADO","ESTOFADO")).strip()
    L.append(dict(q=q,fob=fob,ne=ne,br=br,d=d))
Q=sum(l["q"] for l in L); F=round(sum(l["fob"] for l in L),2)
assert Q==494 and F==166689.96 and round(sum(l["ne"] for l in L),2)==2867.65 and round(sum(l["br"] for l in L),2)==3519.09,(Q,F,sum(l["ne"] for l in L),sum(l["br"] for l in L))
CO="BR036A18260004491000"; MARCA="PAULA OLIVEIRA"
filas=[dict(zip("ABCDEFGHIJKLMNO",["N","9401.61.00.000V","MERCOSUR",f"CON RELLENO EN {Q} UNIDAD DETALLADO EN SUBITEM","07",fd(F),str(Q),str(Q),fd(3519.09),"2","508","508",fd(2867.65),"ML",MARCA]))]
for l in L: filas.append(dict(zip("ABCDEFGHIJKLMNO",[str(l["q"]),fd(l["fob"]),"ML",MARCA,l["d"],str(l["q"])]+[""]*9)))
USD,BRL=float(sys.argv[3]),float(sys.argv[4])   # cotizacion DNIT Gs por USD y por R$
fl=round(3480*USD/BRL,2); se=round(60*USD/BRL,2)
notas=[f"OPERACION: OLIER S.A. (RUC 80026692-7) - PAULA E OLIVEIRA MOVEIS LTDA (CNPJ 16.895.894/0001-65, Tocantins MG). Commercial invoice 108232 del 05/10/2026 (archivo LNP-458-26), FCA TOCANTINS, MONEDA REAL. Pago IN ADVANCE (anticipado). 21 lineas, {Q} unidades (sillas y banquetas de madera tapizadas), R$ {fd(F)}. 301 volumenes, PB 3.519,09 / PN 2.867,65, 91,39 m3.",
f"CRT BR.3706.00602 (TRIN S.A., Foz do Iguacu, 03/12/2026): FLETE USD 3.480,00 y SEGURO USD 60,00 (destinatario) -> en REALES (cotiz. DNIT 30/12/2026 USD {fd(USD)} / R$ {fd(BRL)}): FLETE R$ {fd(fl)}, SEGURO R$ {fd(se)}. DU-E 26BR0023836600. Despachante BR: TK Brasil Desp.",
f"CERTIFICADO DE ORIGEN DIGITAL {CO} (FIEMG, 23/12/2026), factura 108232, 21 ordenes 9401.61.00 = mismos valores que la factura: ampara TODO. Item 1: CERTIFICADORIGEN={CO}.",
"NCM 9401.61.00.000V (asientos con armazon de madera, con relleno) = NCM de factura y CO. Unidad 07, estadistica = unidades. Marca PAULA OLIVEIRA (proveedor, sin marca en factura). Pesos por linea del packing list."]
os.chdir(R+"/salidas"); out="ORDEN_NOTAS_OLIER_PAULA_OLIVEIRA_108232"
generar_orden_notas(filas,notas,out+".xlsx"); generar_csv(filas,out+".csv"); print(fl,se)
