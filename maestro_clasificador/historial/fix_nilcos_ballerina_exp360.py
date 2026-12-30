# Nilcos/Ballerina EXP 360/26 (fact. 4557/4558/4559, CRT SCL44726, DINAVISA solicitud 5230347)
# Ajustes 22/12/2026: 3401.30 cant. estadistica = kg neto (KITAPP); limpieza de descripciones.
import sys,os,csv
R="/home/user/ASD/maestro_clasificador"; sys.path.insert(0,R+"/src")
from generar_salida import generar_orden_notas, generar_csv
from orden_builder import formato_decimal as fd
rows=[r for r in csv.reader(open(R+"/historial/ORDEN_NOTAS_NILCOS_BALLERINA_EXP360_26.csv",encoding="utf-8"),delimiter=";")]
FIX={"750 ML FCO ML FCO":"750 ML FCO","ACOND HIDRATACION INTENSA CON ACIDO HIALUR GRANADA 750 GRANADA 750 ML FCO":"ACONDICIONADOR HIDRATACION INTENSA CON ACIDO HIALURONICO GRANADA 750 ML FCO",
     "ACOND SIN SAL":"ACONDICIONADOR SIN SAL","SHAMPOO ACEITE DE COCO Y JAZMIN ALOE FRASCO X 750 ML":"SHAMPOO ACCION ANTI FRIZZ CON ALOE ORGANICO ACEITE DE COCO Y JAZMIN 750 ML FCO",
     ";JABON LIQUIDO DOBLE HUMECTACION GLICERINA":";BALLERINA JABON LIQUIDO DOBLE HUMECTACION GLICERINA"}
KG={"16003027":585.0,"16003029":1350.0,"16003419":765.0}   # neto planilla/CO
filas=[]; kg=False
for r in rows:
    r=r+[""]*(15-len(r)); s=";".join(r)
    for a,b in FIX.items(): s=s.replace(a,b)
    r=s.split(";")
    if r[0]=="N":
        kg=r[1].startswith("3401.30")
        if kg: r[7]=r[12]
    elif kg:
        r[5]=fd(KG[r[4].split()[-1]])
    filas.append(dict(zip("ABCDEFGHIJKLMNO",r)))
notas=["OPERACION: NILCOS S.R.L. - LABORATORIO BALLERINA LTDA (Chile). Facturas 4557 (USD 22.402,00, 2.300 cajas), 4558 (USD 3.331,20, 355 cajas), 4559 (USD 2.535,00, 300 cajas), 20/11/2026, FCA, vencimiento 18/02/2027 (90 dias) = A CREDITO. EXP 360/26. Total USD 28.268,20, 2.955 cajas, neto 22.777,50 / bruto 24.762,98.",
"CRT SCL44726 (Latino America S.R.L., 30/11/2026): FLETE = USD 2.600,00 del CRT (390 + 2.210). Factura Latino America 001-001-0004007 (24/12/2026) USD 2.665 (1.950 exento + 715 gravado) NO se usa: manda el CRT. SEGURO = USD 59,36 factura Latino America 001-001-0004008 (24/12/2026, poliza CRT SCL44726).",
"DINAVISA solicitud 5230347 (PENDIENTE, agrupada por partida, aduana EMPEDRIL S.A.): AUTODINAVISA por item al aprobarse. Autorizacion Labach Paraguay (S/N 10/12/2026): HCNSO-006434-01, HCNSO-012966-02, HCNSO-012965-02, HC-011212-01.",
"CERTIFICADOS DE ORIGEN ACE 35: pendientes -> CERTIFICADORIGEN en los 3 items.",
"Cant. declarada CAJAS (16). Estadistica: 3305 = envases; 3401.30 = KG NETO (exigido por KITAPP).",
"Sufijos 3305: ZA 750, ZB 10 (FCO) / 12 (DP); acondicionadores NA01. 3401.30: NO=MUESTRAS + PRODDIVERSOS = PARA USO HUMANO (VENTANILLA UNICA DEL IMPORTADOR)."]
os.chdir(R+"/salidas"); out="ORDEN_NOTAS_NILCOS_BALLERINA_EXP360_26"
generar_orden_notas(filas,notas,out+".xlsx"); generar_csv(filas,out+".csv")
