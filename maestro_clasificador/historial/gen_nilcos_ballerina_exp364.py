# Nilcos / Laboratorio Ballerina - facturas 4566 y 4567 (EXP 364/26), CRT SCL44826, DINAVISA solicitud 5234591
# FOB por linea = cajas x precio (la planilla trae mal el FOB del acond. manzanilla FCO: 1.391,96 = bruto; factura 1.655,80)
import sys,os,openpyxl,unicodedata,re
def limpio(t): t=unicodedata.normalize('NFKD',t).encode('ascii','ignore').decode(); return re.sub(r'\s+',' ',re.sub(r'[^A-Za-z0-9 .,]',' ',t)).strip().upper()
R="/home/user/ASD/maestro_clasificador"; sys.path.insert(0,R+"/src")
from generar_salida import generar_orden_notas, generar_csv
from orden_builder import formato_decimal as fd
ws=openpyxl.load_workbook(R+"/historial/PLANILLA_EXP_364-26_NILCOS.xlsx",data_only=True).active
L=[]; fac=None
for r in ws.iter_rows(values_only=True):
    if r[1] and str(r[1]).startswith("FACTURA"): fac=str(r[1]).split()[-1]; continue
    if r[1] and str(r[1])[:4]=="3305":
        ncm,reg,venc,desc,fab,ori,marca,cj,u,ne,br,pu,fob,upc=r[1:15]
        ml=250 if "250" in desc else 750
        L.append(dict(f=fac,ncm=ncm,desc=desc,marca=marca,cj=cj,u=u,ne=round(ne,2),br=round(br,2),fob=round(cj*pu,2),upc=upc,ml=ml,reg=reg))
assert len(L)==20 and sum(l["cj"] for l in L)==2990 and sum(l["u"] for l in L)==30340
assert abs(sum(l["fob"] for l in L if l["f"]=="4566")-23424.70)<.01
assert abs(sum(l["fob"] for l in L)-28869.60)<.01 and abs(sum(l["ne"] for l in L)-22746.45)<.01 and abs(sum(l["br"] for l in L)-24778.05)<.01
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
notas=["OPERACION: NILCOS S.R.L. - LABORATORIO BALLERINA LTDA (Chile). Facturas 4566 (USD 23.424,70, 2.405 cajas, PN 18.037,50 / PB 19.692,14) y 4567 (USD 5.444,90, 585 cajas, PN 4.708,95 / PB 5.085,91), 26/11/2026, FCA, vencimiento 24/02/2027 (90 dias) = A CREDITO. EXP 364/26. Total USD 28.869,60, 2.990 cajas, 30.340 envases.",
"CRT SCL44826 (Latino America S.R.L., 30/11/2026): PB 24.778,05 / PN 22.746,45. FLETE = USD 2.600,00 del CRT (390 + 2.210). SEGURO por cuenta del importador: poliza (pendiente).",
"PLANILLA EXP 364/26: FOB del acondicionador manzanilla 750 ML FCO (170 cajas) figura 1.391,96 (es el bruto); FACTURA = 1.655,80 (170 x 9,74). Se usa la factura. La DINAVISA 5234591 tiene el mismo error -> corregir.",
"DINAVISA solicitud 5234591 (PENDIENTE, agrupada por partida): AUTODINAVISA por item al aprobarse. Autorizacion Labach Paraguay EXP 364/26: HCNSO-012966-02, HCNSO-010325-01, HCNSO-006434-01, HCNSO-012965-02.",
"CERTIFICADOS DE ORIGEN ACE 35: pendientes -> CERTIFICADORIGEN en ambos items.",
"Cant. declarada CAJAS (16); estadistica = envases. Sufijos 3305: ZA 750, ZB 10 (FCO) / 12 (DP); acondicionadores NA01. PRODDIVERSOS: PARA USO HUMANO (VENTANILLA UNICA DEL IMPORTADOR)."]
os.chdir(R+"/salidas"); out="ORDEN_NOTAS_NILCOS_BALLERINA_EXP364_26"
generar_orden_notas(filas,notas,out+".xlsx"); generar_csv(filas,out+".csv")
