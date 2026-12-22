# Nilcos / Laboratorio Ballerina - facturas 4569 y 4570 (EXP 367/26), CRT SCL45126, DINAVISA solicitud 5231369
import sys,os,openpyxl,unicodedata,re
def limpio(t): t=unicodedata.normalize('NFKD',t).encode('ascii','ignore').decode(); return re.sub(r'\s+',' ',re.sub(r'[^A-Za-z0-9 .,]',' ',t)).strip().upper()
R="/home/user/ASD/maestro_clasificador"; sys.path.insert(0,R+"/src")
from generar_salida import generar_orden_notas, generar_csv
from orden_builder import formato_decimal as fd
ws=openpyxl.load_workbook(R+"/historial/PLANILLA_EXP_367-26_NILCOS.xlsx",data_only=True).active
L=[]; fac=None
for r in ws.iter_rows(values_only=True):
    if r[1] and str(r[1]).startswith("FACTURA"): fac=str(r[1]).split()[-1]; continue
    if r[1] and str(r[1])[:4]=="3305":
        ncm,reg,venc,desc,fab,ori,marca,cj,u,ne,br,pu,fob,upc=r[1:15]
        ml=250 if "250" in desc else 750
        L.append(dict(f=fac,ncm=ncm,desc=desc,marca=marca,cj=cj,u=u,ne=round(ne,2),br=round(br,2),fob=round(fob,2),upc=upc,ml=ml,reg=reg))
assert len(L)==18 and sum(l["cj"] for l in L)==2889 and sum(l["u"] for l in L)==30376
assert abs(sum(l["fob"] for l in L)-27556.75)<.01 and abs(sum(l["ne"] for l in L)-22366.98)<.01 and abs(sum(l["br"] for l in L)-24269.79)<.01
for l in L: assert l["cj"]*l["upc"]==l["u"], l
ITEMS=[("3305.10.00","3305.10.00.000C","CHAMPUES"),("3305.90.00","3305.90.00.000Q","LAS DEMAS")]
filas=[]
for ncm,cod,txt in ITEMS:
    x=[l for l in L if l["ncm"]==ncm]
    cj=sum(l["cj"] for l in x); u=sum(l["u"] for l in x)
    filas.append(dict(zip("ABCDEFGHIJKLMNO",["N",cod,"MERCOCHILE",f"{txt} EN {cj} CAJAS DETALLADO EN SUBITEM","16",
        fd(sum(l["fob"] for l in x)),str(cj),str(u),fd(sum(l["br"] for l in x)),"2","512","512",fd(sum(l["ne"] for l in x)),"ML","BALLERINA"])))
    for l in x:
        filas.append(dict(zip("ABCDEFGHIJKLMNO",[str(l["cj"]),fd(l["fob"]),"ML",l["marca"],f'{limpio(l["desc"])} FACT {l["f"]}',str(l["u"])]+[""]*9)))
notas=["OPERACION: NILCOS S.R.L. - LABORATORIO BALLERINA LTDA (Chile). Facturas 4569 (USD 20.907,27, 2.177 cajas) y 4570 (USD 6.649,48, 712 cajas), 29/11/2026, planilla EXP 367/26. Total USD 27.556,75, 2.889 cajas, 30.376 envases, neto 22.366,98 / bruto 24.269,79 kg. Origen CHILE 512.",
"CRT SCL45126 (Latino America S.R.L., Los Andes 01/12/2026): 2.889 cajas, PB 24.269,79 / PN 22.366,98, FCA USD 27.556,75. FLETE = USD 2.600,00 DEL CRT (390 origen/frontera + 2.210 frontera/destino, flete collect). SEGURO: por cuenta del importador -> poliza Latino America (pendiente). Facturas 29/11/2026 FCA, vencimiento 27/02/2027 (90 dias) = A CREDITO. Bruto factura 4569 18.157,33 / 4570 6.112,46 (lineas de planilla suman 18.157,34 / 6.112,45; total igual 24.269,79). Aduana de ingreso (DINAVISA): EMPEDRIL S.A.",
"DINAVISA solicitud 5231369 (PENDIENTE, agrupada por partida): AUTODINAVISA por item cuando se apruebe.",
"CERTIFICADOS DE ORIGEN ACE 35: pendientes -> CERTIFICADORIGEN=<CO 4569> / <CO 4570> en ambos items.",
"Pesos y FOB por linea de la planilla EXP 367/26. Cant. declarada CAJAS (16); cant. estadistica = envases.",
"Marcas: BALLERINA y BABYLEE (subitems con su marca; cabecera BALLERINA).",
"Sufijos 3305: ZA ml por envase (750 / 250 Baby Lee), ZB envases por caja (10 FCO 750 / 12 DP y Baby Lee); acondicionadores NA01. PRODDIVERSOS: PARA USO HUMANO (VENTANILLA UNICA DEL IMPORTADOR)."]
os.chdir(R+"/salidas"); out="ORDEN_NOTAS_NILCOS_BALLERINA_EXP367_26"
generar_orden_notas(filas,notas,out+".xlsx"); generar_csv(filas,out+".csv")
