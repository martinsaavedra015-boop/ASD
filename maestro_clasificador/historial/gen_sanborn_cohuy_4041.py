# Sanborn S.A. / Yiwu Cohuy Trading - PI CHCI260707 (07/07/2026, USD 20.046) + CHCI260810 (10/08/2026, USD 12.323,65), FOB,
# BL DRAFT SC177LAMAMXVNN4041 (Tianjin Consol, MSC MIA V.GT639W, Xingang-Asuncion, FFAU1639447 40HC, 85 pkgs, 18.211 kg, 68 m3).
# PRELIMINAR: sin packing list -> pesos prorrateados por FOB. Valores = columna Total Amount (precios unitarios de la PI no cierran).
import sys,os
R="/home/user/ASD/maestro_clasificador"; sys.path.insert(0,R+"/src")
from generar_salida import generar_orden_notas, generar_csv
from orden_builder import formato_decimal as fd
M="COHUY"
# (ncm, texto arancel, [(cant, fob, desc, marca)])
IT=[("9406.90.10.000C","INVERNADEROS",[(1,18366.00,"INVERNADERO DESMONTABLE DE TRES NAVES CON ESTRUCTURA DE ACERO SET COMPLETO PI CHCI260707",M),
                                       (1,5000.00,"SISTEMA DE SOMBREO PARA INVERNADERO SET PI CHCI260810",M)]),
("8479.82.10.000D","MEZCLADORES",[(1,1350.00,"MEZCLADORA DIESEL PARA SUSTRATO DE HONGOS",M)]),
("8427.90.00.000U","LAS DEMAS CARRETILLAS",[(2,330.00,"TRANSPALETA MANUAL HIDRAULICA",M)]),
("8501.10.29.000Y","LOS DEMAS",[(70,2240.00,"MOTOR ELECTRICO VIBRADOR PARA ZARANDA 30 W",M)]),
("8504.40.50.000G","CONVERSORES ELECTRONICOS DE FRECUENCIA PARA VARIACION DE VELOCIDAD DE MOTORES ELECTRICOS",[(6,300.00,"VARIADOR DE FRECUENCIA TRIFASICO 380 V",M)]),
("8408.90.90.000J","LOS DEMAS",[(2,1500.00,"MOTOR DIESEL ESTACIONARIO 25 HP","YANMAR")]),
("8716.90.90.000M","LAS DEMAS",[(2,72.00,"GANCHO DE ENGANCHE RAPIDO PARA BARRA DE TIRO DE REMOLQUE",M),(2,130.00,"ARGOLLA DE REMOLQUE",M),(2,940.00,"PLATO GIRATORIO PARA REMOLQUE 1100 MM",M)]),
("8205.90.00.000C","LOS DEMAS INCLUIDOS LOS JUEGOS",[(1,65.00,"YUNQUE 25 KG",M),(1,20.00,"YUNQUE 5 KG",M),(1,9.65,"YUNQUE 5 KG",M)]),
("8467.29.99.000R","LAS DEMAS",[(1,300.00,"SIERRA SABLE RECIPROCANTE ELECTRICA MANUAL",M)]),
("8465.91.20.000W","CIRCULARES",[(1,450.00,"SIERRA INGLETADORA TELESCOPICA",M)]),
("8202.39.00.000V","LAS DEMAS INCLUIDAS LAS PARTES",[(10,160.00,"HOJA DE SIERRA CIRCULAR PARA INGLETADORA",M)]),
("8462.39.00.000G","LAS DEMAS",[(1,570.00,"MAQUINA CORTADORA DE VARILLAS DE HIERRO",M)]),
("8505.11.00.000W","DE METAL",[(3,54.00,"IMAN PERMANENTE CON ARGOLLA DE IZAJE",M)]),
("8431.41.00.000V","CANGILONES CUCHARAS CUCHARAS DE ALMEJA PALAS Y GARRAS O PINZAS",[(1,100.00,"BALDE ZARANDA 600 MM PARA EXCAVADORA",M),(1,100.00,"BALDE ALMEJA 600 MM PARA EXCAVADORA",M)]),
("6806.10.00.000E","LANA DE ESCORIA DE ROCA Y LANAS MINERALES SIMILARES",[(5,100.00,"MANTA AISLANTE REFRACTARIA",M)]),
("8483.40.10.000H","REDUCTORES MULTIPLICADORES Y VARIADORES DE VELOCIDAD",[(1,63.00,"CAJA REDUCTORA",M)]),
("8501.51.10.000N","TRIFASICOS CON ROTOR TIPO JAULA DE ARDILLA",[(1,150.00,"MOTOR ELECTRICO PARA MESA",M)])]
FOB=round(sum(l[1] for _,_,x in IT for l in x),2); assert FOB==32369.65, FOB
PB,PN=18211.0,round(18211*0.95,2)
cab=[]
for ncm,txt,x in IT:
    f=round(sum(l[1] for l in x),2); cab.append([ncm,txt,x,sum(l[0] for l in x),f,round(PB*f/FOB,2),round(PN*f/FOB,2)])
for i,t in ((5,PB),(6,PN)):
    d=round(t-sum(c[i] for c in cab),2); cab[0][i]=round(cab[0][i]+d,2)
filas=[]
for ncm,txt,x,q,f,b,n in cab:
    one=len(x)==1; mar=x[0][3]
    d=f"{txt} EN {q} UNIDAD "+(x[0][2] if one else "DETALLADO EN SUBITEM")
    filas.append(dict(zip("ABCDEFGHIJKLMNO",["N",ncm,"SIN ACUERDO",d,"07",fd(f),str(q),str(q),fd(b),"2","720","720",fd(n),"ML",mar])))
    if not one:
        for c,v,de,ma in x: filas.append(dict(zip("ABCDEFGHIJKLMNO",[str(c),fd(v),"ML",ma,de,str(c)]+[""]*9)))
notas=["OPERACION: SANBORN S.A. (RUC 80017371-6, Aregua) - YIWU COHUY TRADING CO LTD (Yiwu, Zhejiang, China). 2 facturas/contratos (PI): CHCI260707 del 07/07/2026 USD 20.046,00 + CHCI260810 del 10/08/2026 USD 12.323,65 = USD 32.369,65. FOB, pago 100 % antes del embarque (CONTADO). Origen China 720.",
"BL SC177LAMAMXVNN4041 (DRAFT, Tianjin Consol Lines, MSC MIA V.GT639W, Xingang -> Asuncion, contenedor FFAU1639447 40HC precinto FX48770816, CY/CY): 85 bultos, PB 18.211 kg, 68 m3, FREIGHT COLLECT. Agente: Saco Shipping S.A.",
"VALORES: se toma la columna TOTAL AMOUNT de cada PI (suma = total). Los precios unitarios NO cierran en varias lineas (invernadero 17.338 vs 18.366; sombreo 5.513 vs 5.000; motor diesel 770x2 vs 1.500; etc.): pedir factura comercial definitiva.",
"PESOS: sin packing list -> bruto 18.211 prorrateado por FOB; neto estimado 95 % del bruto. REEMPLAZAR con la lista de empaque.",
"FLETE: COLLECT, falta factura del agente (Saco Shipping). SEGURO: sin poliza -> 1 % FOB = USD 323,70.",
"NCM (confianza MEDIA salvo indicacion): invernadero + sombreo 9406.90.10 (construccion prefabricada; los ventiladores, bombas y motores del BL se consideran parte del set si vienen con el invernadero, confirmar desglose); mezcladora sustrato 8479.82.10; transpaletas 8427.90.00; motores vibradores 30 W 8501.10.29; variadores 8504.40.50; motor diesel 25 HP 8408.90.90 (marca YANMAR); gancho, argolla y plato giratorio de remolque 8716.90.90; yunques 8205.90.00; sierra sable 8467.29.99 (si es electrica manual); ingletadora 8465.91.20; hojas 8202.39.00; cortadora de varillas 8462.39.00 (BL dice 8716.90: incorrecto); imanes 8505.11.00; baldes de excavadora 8431.41.00; manta refractaria 6806.10.00 (si es fibra ceramica/lana mineral); caja reductora 8483.40.10; motor para mesa 8501.51.10 (BAJA: falta potencia/tipo).",
"Marca: COHUY (proveedor) salvo motor diesel YANMAR."]
os.chdir(R+"/salidas"); out="ORDEN_NOTAS_SANBORN_COHUY_4041"
generar_orden_notas(filas,notas,out+".xlsx"); generar_csv(filas,out+".csv")
