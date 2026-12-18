import sys,os
sys.path.insert(0, "/home/user/ASD/maestro_clasificador/src")
from procesar_factura import procesar_factura
from generar_salida import generar_orden_notas, generar_csv
from orden_builder import formato_decimal as fd
R=[("9401.61.00","SOFA NUVOLE 4092 3L","211502813","14018",1,2995.00,87,85),
("9401.41.00","SOFA CAMA DUOMO 2705 1L C BR DIR/1L C BR ESQ EXP","211562572","9236",4,7272.00,456,440),
("9401.41.00","SOFA CAMA DUOMO 2705 1L C BR DIR/1L C BR ESQ EXP","211562572","9235",4,7272.00,456,440),
("9401.41.00","SOFA CAMA DUOMO 2705 1L C BR DIR/1L C BR ESQ EXP","211562572","9237",4,7272.00,456,440),
("9401.61.00","POLTRONA MODENA GIRATORIA 4120 1L","211522816","9244",1,924.00,35,33),
("9401.61.00","POLTRONA ESTHER 3800 C/BASE","211512771","9244",1,1209.00,33,31),
("9401.61.00","SOFA AWAY 3196 1L C BR DIR/1L C BR ESQ","211662656","9248",1,1868.00,104,100),
("9401.61.00","SOFA AWAY 3196 1L C BR DIR/1L C BR ESQ","211662656","12074",1,2030.00,104,100),
("9401.61.00","SOFA AWAY 3195 1L C BR DIR/1L S BR/1L C BR ESQ","211742656","9237",1,1848.00,144,138),
("9401.61.00","SOFA AWAY 3195 1L C BR DIR/1L S BR/1L C BR ESQ","211742656","9236",1,1848.00,144,138),
("9401.61.00","SOFA SANTINO 4025 1L DIR/1L S BR/1L ESQ/PUFF","211872799","9237",1,4713.00,117,109),
("9401.61.00","SOFA PROENCA 2955 1L C BR ESQ/RECAMIER DIR","212522619","12093",1,3078.00,105,101),
("9401.61.00","SOFA TOSCANA 2546 1L C BR ESQ/RECAMIER DIR","212412560","9247",1,3081.00,94,90),
("9401.61.00","SOFA VIENA 4075 1L C BR DIR/1L C BR ESQ","211682811","12093",1,3348.00,112,108),
("9401.61.00","SOFA TOSCANA 2545 1L DIR/RECAMIER ESQ","211972560","9247",1,2977.00,88,84),
("9401.61.00","SOFA NICE 3837 1L C BR DIR/REC ESQ","211692775","12076",1,3600.00,104,100),
("9401.61.00","SOFA NICE 3836 1L C BR DIR/RECAMIER ESQ","211712775","12093",1,3552.00,100,96),
("9401.61.00","SOFA NICE 3838 1L C BR DIR/RECAMIER ESQ","211652775","12076",1,3705.00,108,104),
("9401.61.00","SOFA DOMO 4056 1L C BR DIR/1L C BR ESQ","211682808","12083",1,2936.00,96,92),
("9401.41.00","SOFA CAMA GRECIA 4146 1L C BR DIR/1L C BR ESQ","211682818","9237",2,5012.00,216,208),
("9401.61.00","SOFA LOTUS 3620 2L C BR DIR/CHES ESQ","211542725","9250",1,2991.00,90,86),
("9401.61.00","SOFA THERA 4165 1L C BR DIR/1L C BR ESQ","211702820","9251",1,1608.00,68,64),
("9401.61.00","POLTRONA MODENA GIRATORIA 4120 1L","211522816","18008",1,1075.00,35,33),
("9401.61.00","POLTRONA MODENA GIRATORIA 4120 1L","211522816","12077",1,967.00,35,33),
("9401.61.00","POLTRONA LILLE 3470 1L","211502701","12093",1,2150.00,67,65)]
assert round(sum(x[5] for x in R),2)==79331.00 and sum(x[4] for x in R)==35
assert sum(x[6] for x in R)==3454 and sum(x[7] for x in R)==3318
G={}
for x in R: t=G.setdefault(x[0],[0,0,0,0]); t[0]+=x[5]; t[1]+=x[6]; t[2]+=x[7]; t[3]+=x[4]
print(G)
assert round(G["9401.41.00"][0],2)==26828 and G["9401.41.00"][3]==14 and round(G["9401.61.00"][0],2)==52503 and G["9401.61.00"][3]==21
ls=[dict(codigo_ncm=x[0],descripcion_factura=f"{x[1]} COLOR {x[3]} REF {x[2]}",cantidad=x[4],fob=x[5],unidad_texto_factura="UNIDAD",pais_origen="508",pais_procedencia="508",nombre_marca="SOLAR",peso_bruto=fd(G[x[0]][1]),peso_neto=fd(G[x[0]][2])) for x in R]
filas,nt=procesar_factura(ls,acuerdo="MERCOSUR")
notas=["OPERACION: factura comercial OL2026.3CDE del 04/12/2026 de SOLAR MOVEIS LTDA (Arapongas PR, CNPJ 19.278.207/0003-12) a OLIER S.A. (RUC 80026692-7, Ciudad del Este). FCA Arapongas PR, al contado, rodoviario, transportista GINSA. Total FCA R$ 79.331,00 (moneda REAL). Declaran madera EUCALYPTUS GRANDIS.",
"LISTA DE EMBALAJE: 35 unidades, 68 paquetes, 64,870 m3, neto 3.318,000 kg, bruto 3.454,000 kg (pesos por NCM = suma de la lista: 9401.41 PB 1.584 / PN 1.528; 9401.61 PB 1.870 / PN 1.790).",
"CERTIFICADO DE ORIGEN MERCOSUR digital BR015A18260204399800 (FEDERASUL, 07/12/2026): 9401.41.00 14 Un R$ 26.828,00 (DJO 3184422472) y 9401.61.00 21 Un R$ 52.503,00 (DJO 2109040582), norma A. Coincide con la factura. CERTIFICADORIGEN=BR015A18260204399800.",
"CRT BR.1972.13173 (GINSA, Foz do Iguacu, 12/11/2026, Arapongas PR -> Ciudad del Este, aduanas Cascavel / CDE): 68 volumenes, PB 3.454 / PN 3.318 kg, 64,870 m3, valor R$ 79.331,00, DU-E 26BR002246804-6, despachante WGP. Gastos a pagar por el destinatario: FLETE Arapongas-Cascavel USD 400,00 + Cascavel-CDE USD 360,00 = USD 760,00; SEGURO USD 30,00; total USD 790,00. A cotizacion 18/12 (1 USD = R$ 5,7251): flete R$ 4.351,09, seguro R$ 171,75.",
"OBS: el CRT figura remitente CNPJ 19.278.207/0006-65 y Rua Guaratinga 623 (factura/CO: 0003-12, 505) - misma empresa, otra filial.",
"FACTURA DE FLETE TRINSA 001-004-0000046 ('Flete Solar OL2026'): total Gs 6.400.000, exentas Gs 4.602.440 (= R$ 4.196,63 a 1.096,70), gravado 1.797.560.",
"Marca: la factura no indica marca -> se declara el proveedor SOLAR. Origen y procedencia BRASIL 508."]+nt
nom="ORDEN_NOTAS_OLIER_SOLAR_OL2026_3CDE"
os.chdir("/home/user/ASD/maestro_clasificador/salidas")
print(generar_orden_notas(filas,notas,nom+".xlsx")); print(generar_csv(filas,nom+".csv"))
