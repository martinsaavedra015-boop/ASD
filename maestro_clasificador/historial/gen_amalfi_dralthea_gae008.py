# Grupo Amalfi EAS / The Pure Lab (Dr.Althea) - Invoice GAE008 (30/11/2026), FCA, aereo AWB 001-3513 8176 / HAWB GGLL11031
import sys,os
R="/home/user/ASD/maestro_clasificador"; sys.path.insert(0,R+"/src")
from generar_salida import generar_orden_notas, generar_csv
filas=[dict(zip("ABCDEFGHIJKLMNO",["N","3304.99.10.000P","SIN ACUERDO",
 "CREMAS DE BELLEZA Y CREMAS NUTRITIVAS LOCIONES TONICAS EN 2000 UNIDAD DR ALTHEA 345 RELIEF CREAM 50ML COD 8809447256221",
 "07","19640,00","2000","2000","178,00","2","728","728","154,00","ML","DR.ALTHEA"]))]
notas=["OPERACION: GRUPO AMALFI EAS - THE PURE LAB CO., LTD (Seul, Corea). Invoice GAE008 del 30/11/2026, FCA, pago TT 100 % (CONTADO). 1 linea: Dr.Althea 345 Relief Cream 50 ml, 2.000 u x USD 9,82 = USD 19.640,00. HS 3304.99.10. Origen Corea del Sur 728.",
"PACKING LIST: 1 pallet, 50 cajas x 40 u, neto 154,00 kg (0,077 kg/u), bruto 178,00 kg (linea dice 180, total y guia 178), 0,643 m3.",
"GUIA AEREA: AWB 001-3513 8176 / HAWB GGLL11031, Incheon -> Tokio -> Los Angeles -> Asuncion, 11/12/2026, 1 bulto, 178 kg, freight collect.",
"FLETE: factura del agente 001-001-0018246 (22/12/2026, UL57418) flete aereo importacion EXENTO USD 2.622,00 = FLETE A DECLARAR. Factura 001-001-0018247: gastos en origen exentos USD 80 (FACTURA APARTE del flete -> NO se declaran) + gastos locales gravados 155 (no van).",
"SEGURO: no hay poliza -> 1 % FOB = USD 196,40.",
"Clasificacion igual a GAE007 (Dr.Althea cremas 3304.99.10.000P). Requiere DINAVISA (cosmetico): AUTODINAVISA= pendiente. Marca DR.ALTHEA."]
os.chdir(R+"/salidas"); out="ORDEN_NOTAS_AMALFI_DRALTHEA_GAE008"
generar_orden_notas(filas,notas,out+".xlsx"); generar_csv(filas,out+".csv")
