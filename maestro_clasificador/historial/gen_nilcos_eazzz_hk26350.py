# Nilcos S.R.L. / Guangdong Eazzz Cleaning Products - CI HK26350 (23/10/2026), FOB Shenzhen, HBL ASSNZA02578
# (Masterline, Sao Paulo Express 2642W, Shekou/Yantian -> Asuncion, MSDU6637064 40HC, 1.820 ctns, 12.955,60 kg).
import sys,os
R="/home/user/ASD/maestro_clasificador"; sys.path.insert(0,R+"/src")
from generar_salida import generar_orden_notas, generar_csv
from orden_builder import formato_decimal as fd
M="EAZZZ"
# (cod, desc, u, fob, neto, bruto)
B=[("60314H","ESCOBA DE PLASTICO CON MANGO",5400,4212.00,2430.00,2880.00),
   ("60712H","ESCOBA DE PLASTICO CON MANGO",8268,8185.32,5029.70,5718.70),
   ("60217 B W","ESCOBA DE PLASTICO ANCHA CON MANGO",3612,3178.56,1775.90,2076.90),
   ("60134H","SECADOR DE PISO CON MANGO",3360,3427.20,1260.00,1540.00)]
P=[("60095","DESTAPADOR SOPAPA DE PLASTICO CON MANGO",2400,1152.00,690.00,740.00)]
assert sum(x[2] for x in B+P)==23040 and round(sum(x[3] for x in B+P),2)==20155.08
assert round(sum(x[4] for x in B+P),2)==11185.60 and round(sum(x[5] for x in B+P),2)==12955.60
s=lambda L,i: round(sum(x[i] for x in L),2)
filas=[dict(zip("ABCDEFGHIJKLMNO",["N","9603.90.00.000A","SIN ACUERDO",f"LOS DEMAS EN {s(B,2):.0f} UNIDAD DETALLADO EN SUBITEM","07",fd(s(B,3)),str(int(s(B,2))),str(int(s(B,2))),fd(s(B,5)),"2","720","720",fd(s(B,4)),"ML",M]))]
for c,d,u,f,n,b in B: filas.append(dict(zip("ABCDEFGHIJKLMNO",[str(u),fd(f),"ML",M,f"{d} COD {c}",str(u)]+[""]*9)))
c,d,u,f,n,b=P[0]
filas.append(dict(zip("ABCDEFGHIJKLMNO",["N","3924.90.00.000C","SIN ACUERDO",f"LOS DEMAS EN {u} UNIDAD {d} COD {c}","07",fd(f),str(u),str(u),fd(b),"2","720","720",fd(n),"ML",M])))
notas=["OPERACION: NILCOS S.R.L. (RUC 80021884-1) - GUANGDONG EAZZZ CLEANING PRODUCTS CO.,LTD (Panyu, Guangzhou, China). Commercial invoice HK26350 del 23/10/2026, FOB SHENZHEN, USD 20.155,08 (deposito 6.082,56 + saldo 14.072,52, T/T). 5 lineas, 23.040 unidades, 1.820 cajas. Origen China 720.",
"HBL ASSNZA02578 (Masterline Logistics, job SNZSE261000576, Shenzhen 30/10/2026): SAO PAULO EXPRESS V.2642W, Shekou -> Asuncion, MSDU6637064 40HC precinto FJ29240692, FCL CY/CY, 1.820 ctns, PB 12.955,60 kg, 67,82 m3, FREIGHT COLLECT.",
"FLETE: factura Masterline 001-001-0017215 (28/12/2026) FLETE MARITIMO/FLUVIAL EXENTO USD 7.150,00. SEGURO: factura Masterline 001-001-0017280 (29/12/2026) SEGURO/INSURANCE USD 55,00.",
"PESOS por linea de la packing list (neto 11.185,60 / bruto 12.955,60). Marca EAZZZ (proveedor, sin marca en factura).",
"NCM: escobas y secador de piso (squeegee) 9603.90.00 (Nota Expl. 96.03 incluye escobas de plastico y rasquetas de caucho/plastico); destapador sopapa de plastico 3924.90.00 (articulo de higiene/domestico de plastico; si la ventosa es de caucho iria en 4016.99.90). Confianza ALTA escobas / MEDIA sopapa."]
os.chdir(R+"/salidas"); out="ORDEN_NOTAS_NILCOS_EAZZZ_HK26350"
generar_orden_notas(filas,notas,out+".xlsx"); generar_csv(filas,out+".csv")
