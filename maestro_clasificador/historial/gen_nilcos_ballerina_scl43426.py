# Nilcos / Laboratorio Ballerina - facturas 4546 y 4547 (17/11/2026), CRT SCL43426, CO ACE 35 57005164 / 57005097
import sys,os
R="/home/user/ASD/maestro_clasificador"; sys.path.insert(0,R+"/src")
from generar_salida import generar_orden_notas, generar_csv
from orden_builder import formato_decimal as fd
# (factura, codigo, desc, cajas, fob, kg_neto_CO, u_por_caja, ncm)
L=[("4546","16002808","BALLERINA NATURAL SHAMPOO LARGO INCREIBLE 750 ML FCO",100,974.00,750.00,10,"3305.10"),
("4546","16002836","BALLERINA SHAMPOO MANZANILLA 750 ML FCO",70,681.80,525.00,10,"3305.10"),
("4546","16002846","BALLERINA NATURAL SHAMPOO SIN SAL PALTA AGUACATE Y ALMENDRA 750 ML FCO",360,3506.40,2700.00,10,"3305.10"),
("4546","16002895","BALLERINA NATURAL SHAMPOO ONDAS Y RIZOS CONTROLADOS MANGO Y ACEITE DE ARGAN FRASCO X 750 ML",35,340.90,262.50,10,"3305.10"),
("4546","16002961","BALLERINA NATURAL SHAMPOO DETOX CARBON ACTIVADO Y MENTA CABELLO GRASO 750 ML FCO",460,4480.40,3450.00,10,"3305.10"),
("4546","16003115","BALLERINA NATURAL SHAMPOO ACEITE DE COCO Y JAZMIN ALOE FRASCO X 750 ML",100,974.00,750.00,10,"3305.10"),
("4546","16003461","BALLERINA NATURAL SHAMPOO GRANADA HIDRATACION INTENSA FRASCO 10X750 ML",150,1461.00,1125.00,10,"3305.10"),
("4547","16003045","BALLERINA SHAMPOO MANZANILLA 750 ML DP",50,429.50,450.00,12,"3305.10"),
("4547","16003055","BALLERINA NATURAL SHAMPOO DETOX CARBON ACTIVADO Y MENTA CABELLO GRASO 750 ML DP",150,1288.50,1350.00,12,"3305.10"),
("4546","16003116","BALLERINA NATURAL ACONDICIONADOR ACCION ANTI FRIZZ CON ALOE ORGANICO ACEITE DE COCO Y JAZMIN 750 ML FCO",35,340.90,262.50,10,"3305.90"),
("4547","16003056","BALLERINA NATURAL ACONDICIONADOR DETOX CARBON ACTIVADO Y MENTA CABELLO GRASO 750 ML DP",250,2147.50,2205.00,12,"3305.90"),
("4547","16003057","BALLERINA ACONDICIONADOR MANZANILLA 750 ML DP",20,171.80,178.20,12,"3305.90"),
("4547","16003059","BALLERINA NATURAL ACONDICIONADOR SIN SAL PALTA AGUACATE Y ALMENDRA 750 ML DP",360,3092.40,3175.20,12,"3305.90"),
("4546","16003029","BALLERINA NATURAL JABON LIQUIDO AVENA Y ACEITE DE ALMENDRAS DOBLE HUMECTACION DOY PACK X 750 ML",200,1690.00,1800.00,12,"3401.30"),
("4546","16003256","BALLERINA JABON LIQUIDO YOGHURT ARANDANOS DOBLE HUMECTACION 750 ML DP",210,1774.50,1890.00,12,"3401.30"),
("4547","16003027","BALLERINA NATURAL JABON LIQUIDO CREMA HUMECTANTE DOBLE HUMECTACION DOY PACK X 750 ML",90,760.50,810.00,12,"3401.30"),
("4547","16003419","BALLERINA JABON LIQUIDO DOBLE HUMECTACION GLICERINA ACEITE DE COCO Y JAZMIN DOYPACK 12 X 750 ML",150,1267.50,1350.00,12,"3401.30")]
FAC={"4546":dict(fob=16223.90,cj=1720,neto=13515.00,bruto=14650.80),"4547":dict(fob=9157.70,cj=1070,neto=9518.40,bruto=10130.44)}
for f,d in FAC.items():
    x=[l for l in L if l[0]==f]
    assert abs(sum(l[4] for l in x)-d["fob"])<.01 and sum(l[3] for l in x)==d["cj"] and abs(sum(l[5] for l in x)-d["neto"])<.01, f
# bruto por linea: prorrateo del bruto de cada factura por kg neto
br={l[1]+l[0]:l[5]*FAC[l[0]]["bruto"]/FAC[l[0]]["neto"] for l in L}
ITEMS=[("3305.10","3305.10.00.000C","CHAMPUES"),("3305.90","3305.90.00.000Q","LAS DEMAS"),
       ("3401.30","3401.30.00.000N","PRODUCTOS Y PREPARACIONES ORGANICOS TENSOACTIVOS PARA EL LAVADO DE LA PIEL CONTENGAN JABON")]
filas=[]; brs=[]
for ncm,cod,txt in ITEMS:
    x=[l for l in L if l[7]==ncm]
    cj=sum(l[3] for l in x); u=sum(l[3]*l[6] for l in x); fob=sum(l[4] for l in x)
    ne=sum(l[5] for l in x); b=round(sum(br[l[1]+l[0]] for l in x),2); brs.append(b)
    kg_est = ncm=="3401.30"   # 3401.30: unidad estadistica KG (KITAPP: "cantidad estadistica 7,800 tiene que ser igual al peso neto 5,850")
    filas.append(dict(zip("ABCDEFGHIJKLMNO",["N",cod,"MERCOCHILE",f"{txt} EN {cj} CAJAS DETALLADO EN SUBITEM","16",fd(fob),str(cj),fd(ne) if kg_est else str(u),fd(b),"2","512","512",fd(ne),"ML","BALLERINA"])))
    for l in x:
        filas.append(dict(zip("ABCDEFGHIJKLMNO",[str(l[3]),fd(l[4]),"ML","BALLERINA",f"{l[2]} {l[1]}",fd(l[5]) if kg_est else str(l[3]*l[6])]+[""]*9)))
# bruto exacto 24.781,24 (CRT)
dif=round(24781.24-sum(brs),2)
if dif:
    k=max(range(3),key=lambda i:brs[i]); it=[f for f in filas if f["A"]=="N"][k]; it["I"]=fd(brs[k]+dif)
notas=["OPERACION: NILCOS S.R.L. - LABORATORIO BALLERINA LTDA (Santiago, Chile). Facturas de exportacion 4546 (USD 16.223,90, 1.720 cajas, neto 13.515,00 / bruto 14.650,80) y 4547 (USD 9.157,70, 1.070 cajas, neto 9.518,40 / bruto 10.130,44), ambas 17/11/2026, FCA Los Libertadores, pago 90 dias contra B/L (A CREDITO). Total FCA USD 25.381,60. Origen CHILE 512.",
"CRT SCL43426 (Latino America S.R.L., Santiago -> Asuncion, 20/11/2026): 2.790 cajas, PB 24.781,24 / PN 23.033,40 kg, FCA USD 25.381,60. EXP 352/26. MIC/DTA con poliza de seguro.",
"CERTIFICADOS DE ORIGEN ACE 35 (MERCOCHILE): 57005164 (factura 4546, 10 lineas) y 57005097 (factura 4547, 7 lineas). Los 3 items tienen lineas de ambas facturas: CERTIFICADORIGEN=57005164 / 57005097. NCM por linea tomada del CO.",
"PESOS: neto por linea del CO (kg neto); bruto prorrateado por neto dentro de cada factura; total bruto ajustado a 24.781,24 (CRT).",
"CANTIDAD: unidad declarada CAJAS (16); 3401.30 cantidad estadistica = KG NETO (exigido por KITAPP); 3305 cantidad estadistica = envases (FCO 10 x 750 ml por caja = 7,5 kg; DOY PACK/DP 12 x 750 ml por caja = 9 kg).",
"FLETE = USD 2.600,00 DEL CRT SCL43426 (390 + 2.210; confirmado por el usuario 22/12/2026), NO la parte exenta de la factura 001-001-0003995 (1.950 + 715 gravado). SEGURO = USD 53,30: poliza factura 001-001-0003997 (CRT SCL43426).",
"DINAVISA solicitud 5224503 (aduana de ingreso EMPEDRIL S.A.; 17 lineas = factura, cantidades en UN y kg neto iguales al CO; agrupada por partida, validez 21/03/2027): item 3305.10 AUTODINAVISA=DNV5224503-0092026; item 3305.90 AUTODINAVISA=DNV5224503-0132026; item 3401.30 AUTODINAVISA=DNV5224503-0172026.",
"Marca BALLERINA (factura). Sufijos 3305: ZA contenido 750 ml, ZB envases por caja; acondicionadores NA01. 3401.30: NO=MUESTRAS OPCIO1=PRODDIVERSOS + AUTODINAVISA / AUTORIZALPIDOMI."]
os.chdir(R+"/salidas"); out="ORDEN_NOTAS_NILCOS_BALLERINA_SCL43426"
generar_orden_notas(filas,notas,out+".xlsx"); generar_csv(filas,out+".csv")
