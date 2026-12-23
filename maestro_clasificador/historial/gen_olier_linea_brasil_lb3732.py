# Olier S.A. / Linea Brasil (Arapongas PR) - Factura LB 3732/2026 (DRAFT, 11/12/2026), FCA Arapongas, en REALES (R$)
# CRT BR.1972.13179 (GINSA), CO BR051A1826QO03852900 (FIEP, PROVISORIO). Pesos por linea del packing list draft v2.
import sys,os,re,subprocess
R="/home/user/ASD/maestro_clasificador"; sys.path.insert(0,R+"/src")
from generar_salida import generar_orden_notas, generar_csv
from orden_builder import formato_decimal as fd
N=lambda s: float(s.replace(".","").replace(",","."))
inv=subprocess.run(["pdftotext","-layout",sys.argv[1],"-"],capture_output=True,text=True).stdout
pl=subprocess.run(["pdftotext","-layout",sys.argv[2],"-"],capture_output=True,text=True).stdout
def filas_(txt): return [re.split(r" {2,}",l.strip()) for l in txt.splitlines() if re.match(r"^ *[0-9]{9}",l)]
I=filas_(inv); P=filas_(pl); assert len(I)==len(P)==33
# NCM corregidas para los 4 accesorios (factura trae NCM sin fundamento: 8305.20 = grapas, 4202.21 = bolsos, 7604.29 = barras)
FIX={"TORNILLO PHILIPS":"7318.12","MANIJA DE CUERO":"9403.99","BOTÓN ALUMINIO POLIDO":"8302.42"}
L=[]
for a,b in zip(I,P):
    desc=next(x for x in a if re.search(r"[A-Z]{3}",x) and not x.startswith("8") and x!="-")
    qty=int(a[2] if a[0].isdigit() and len(a[0])==9 and a[1].replace("*","").isdigit() else a[1]) if False else None
    nums=[x for x in a if re.fullmatch(r"[0-9.]+,[0-9]{2}",x)]
    q=int(a[2]) if re.fullmatch(r"\d{1,4}",a[2]) else int(a[1])
    ncm=next(x for x in a if re.fullmatch(r"\d{8}",x)); ncm=ncm[:4]+"."+ncm[4:6]+"."+ncm[6:]
    for k,v in FIX.items():
        if k in desc: ncm=v+".00"
    if ncm=="3919.90.90": pass
    cod=a[0].split()[0]
    br,ne=N(b[-2]),N(b[-1])
    dd=desc.replace("Ó","O").replace("SOPERIOR","SUPERIOR").replace("CONJ.","CONJUNTO ").replace("MOD CRISTALERO","MODULO CRISTALERO").replace("CRIST ","CRISTALERO ").replace("LAT)","LATERAL)").replace("1.6","160 CM").replace("1.8","180 CM").replace("2.20","220 CM").replace("12MM","12 MM")
    dd=dd.replace(" - "," ").replace("+"," Y ").replace("("," ").replace(")","").replace("|","/").replace(",","").replace("."," ").replace("-"," ")
    dd=re.sub(r"\s+"," ",dd).strip()
    L.append(dict(cod=cod,q=q,desc=dd,ncm=ncm,fob=N(nums[-1]),br=br,ne=ne))
assert sum(l["q"] for l in L)==410 and abs(sum(l["fob"] for l in L)-224898.18)<.01
assert abs(sum(l["br"] for l in L)-26664.8)<.01 and abs(sum(l["ne"] for l in L)-25704.926)<.01, (sum(l["br"] for l in L),sum(l["ne"] for l in L))
IT=[("9403.50.00","9403.50.00.000F","MUEBLES DE MADERA DE LOS TIPOS UTILIZADOS EN DORMITORIOS","MERCOSUR"),
    ("9403.60.00","9403.60.00.000V","LOS DEMAS MUEBLES DE MADERA","MERCOSUR"),
    ("9403.91.00","9403.91.00.000Z","DE MADERA","MERCOSUR"),
    ("3919.90.90","3919.90.90.000M","LAS DEMAS","SIN ACUERDO"),
    ("7318.12.00","7318.12.00.000M","LOS DEMAS TORNILLOS PARA MADERA","SIN ACUERDO"),
    ("9403.99.00","9403.99.00.000V","LAS DEMAS","SIN ACUERDO"),
    ("8302.42.00","8302.42.00.000G","LOS DEMAS GUARNICIONES HERRAJES Y ARTICULOS SIMILARES PARA MUEBLES","SIN ACUERDO")]
cab=[]
for ncm,cod,txt,ac in IT:
    x=[l for l in L if l["ncm"]==ncm]; assert x, ncm
    cab.append([cod,txt,ac,x,sum(l["q"] for l in x),round(sum(l["fob"] for l in x),2),round(sum(l["br"] for l in x),2),round(sum(l["ne"] for l in x),2)])
assert sum(len(c[3]) for c in cab)==33
for i,tot in ((6,26664.8),(7,25704.93)):
    d=round(tot-sum(c[i] for c in cab),2); max(cab,key=lambda c:c[i])[i]=round(max(cab,key=lambda c:c[i])[i]+d,2)
filas=[]
for cod,txt,ac,x,q,fob,br,ne in cab:
    one=len(x)==1
    d=f"{txt} EN {q} UNIDAD "+(f'{x[0]["desc"]} COD {x[0]["cod"]}' if one else "DETALLADO EN SUBITEM")
    filas.append(dict(zip("ABCDEFGHIJKLMNO",["N",cod,ac,d,"07",fd(fob),str(q),str(q),fd(br),"2","508","508",fd(ne),"ML","LINEA BRASIL"])))
    if not one:
        for l in x:
            filas.append(dict(zip("ABCDEFGHIJKLMNO",[str(l["q"]),fd(l["fob"]),"ML","LINEA BRASIL",f'{l["desc"]} COD {l["cod"]}',str(l["q"])]+[""]*9)))
notas=["OPERACION: OLIER S.A. (RUC 80026692-7) - LINEA BRASIL IND. E COM. DE MOVEIS LTDA (Arapongas PR). Factura LB 3732/2026 del 11/12/2026 (DRAFT), FCA Arapongas, MONEDA REAL (R$). Total R$ 224.898,18 - descuento repuestos R$ 1.416,04 = R$ 223.482,14. 410 unidades, 998 cajas, PB 26.664,800 / PN 25.704,926, 65,716 m3. Pago 30 dias despues del CRT = A CREDITO.",
"VALOR: FOB en el CSV = R$ 224.898,18 (bruto de factura); DESCUENTO R$ 1.416,04 = AJUSTE A DEDUCIR en caratula (regla descuentos). El descuento = valor de los repuestos (lineas 160..., 510..., Mesa Monaco V1 710289001).",
"CRT BR.1972.13179 (GINSA, Arapongas 13/11/2026): 998 volumenes, PB 26.664,80 / PN 25.704,926, R$ 223.482,14. FLETE USD 1.760,00 y SEGURO USD 80,00 (destinatario) -> en REALES (cotiz. DNIT 23/12/2026: USD 6.196,04 / R$ 1.095,63): FLETE R$ 9.953,21, SEGURO R$ 452,42. DU-E 26BR002.343.606-7. Despachante BR: NC Nova Consultoria.",
"CERTIFICADO DE ORIGEN DIGITAL BR051A1826QO03852900 (FIEP) - DEFINITIVO firmado 23/12/2026 (coincide con el provisorio): 9403.50 60 un R$ 6.709,20 / 9403.60 326 un R$ 217.174,52 / 9403.91 16 un R$ 991,74 = R$ 224.875,46. Items 1-3 (9403): CERTIFICADORIGEN=BR051A1826QO03852900.",
"ACCESORIOS (4 lineas, R$ 22,72, NO amparados por el CO -> SIN ACUERDO): tapa adhesiva 3919.90.90; tornillo Philips 7318.12.00 (factura 8305.20 = grapas); manija de cuero 9403.99.00 = parte identificable de mueble, no excluida por Nota 1 d) Cap. 94 (factura 4202.21 = bolsos); boton de aluminio pulido 8302.42.00 (factura 7604.29 = barras); tornillo y boton excluidos del Cap. 94 por Nota 1 d) (uso general, Nota 2 Secc. XV). Confianza MEDIA: confirmar con el usuario.",
"Unidad 07; cantidad estadistica = unidades. Marca LINEA BRASIL (proveedor). Pesos por linea del packing list draft v2 (ajuste de redondeo en el item mayor)."]
os.chdir(R+"/salidas"); out="ORDEN_NOTAS_OLIER_LINEA_BRASIL_LB3732-2026"
generar_orden_notas(filas,notas,out+".xlsx"); generar_csv(filas,out+".csv")
