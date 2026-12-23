# Olier S.A. / Gazin Industria de Colchoes - Factura PY 26008 (16/12/2026), CRT BR552204171, CO BR057A18260610394400
# Lista de empaque PY 26008 trae descripciones/cantidades de la PY 26007 (error del proveedor), pero los pesos
# por fila coinciden con los brutos por linea de la factura -> neto por linea tomado de la lista en el mismo orden.
import sys,os
R="/home/user/ASD/maestro_clasificador"; sys.path.insert(0,R+"/src")
from generar_salida import generar_orden_notas, generar_csv
from orden_builder import formato_decimal as fd
# (cant, cod, id, desc, ncm, bruto, neto, fob)
L=[(20,"610483","1053403","COLCHAO GAZIN MOLA FERRARI MOLAS ENSACADAS ALT 400 2030X1930 LINHO PALHA","9404.29",1207.2,1177.2,5909.60),
(40,"600160","1053414","SOMIER UNIVERSAL CONVENCIONAL SUEDE LINHO LISO ALT 310 2030X960 LINHO PALHA","9404.10",900.0,860.0,1249.20),
(12,"610483","1053402","COLCHAO GAZIN MOLA FERRARI MOLAS ENSACADAS ALT 400 1980X1580 LINHO PALHA","9404.29",582.0,564.0,3068.28),
(24,"600160","1053413","SOMIER UNIVERSAL CONVENCIONAL SUEDE LINHO LISO ALT 310 1980X790 LINHO PALHA","9404.10",490.8,475.2,695.28),
(5,"610483","1053403","COLCHAO GAZIN MOLA FERRARI MOLAS ENSACADAS ALT 400 2030X1930 LINHO PALHA","9404.29",301.8,294.3,1477.40),
(10,"600160","1053414","SOMIER UNIVERSAL CONVENCIONAL SUEDE LINHO LISO ALT 310 2030X960 LINHO PALHA","9404.10",225.0,215.0,312.30),
(32,"610483","1053402","COLCHAO GAZIN MOLA FERRARI MOLAS ENSACADAS ALT 400 1980X1580 LINHO PALHA","9404.29",1552.0,1504.0,8182.08),
(64,"600160","1053413","SOMIER UNIVERSAL CONVENCIONAL SUEDE LINHO LISO ALT 310 1980X790 LINHO PALHA","9404.10",1308.8,1267.2,1854.08)]
assert sum(l[0] for l in L)==207 and abs(sum(l[7] for l in L)-22748.22)<.01
assert abs(sum(l[5] for l in L)-6567.6)<.01 and abs(sum(l[6] for l in L)-6356.9)<.01
ITEMS=[("9404.29","9404.29.00.000P","DE OTRAS MATERIAS"),("9404.10","9404.10.00.000T","SOMIERES")]
filas=[]
for ncm,cod,txt in ITEMS:
    x=[l for l in L if l[4]==ncm]; n=sum(l[0] for l in x)
    filas.append(dict(zip("ABCDEFGHIJKLMNO",["N",cod,"MERCOSUR",f"{txt} EN {n} UNIDAD DETALLADO EN SUBITEM","07",fd(sum(l[7] for l in x)),str(n),str(n),
        fd(sum(l[5] for l in x)),"2","508","508",fd(sum(l[6] for l in x)),"ML","GAZIN"])))
    for l in x:
        filas.append(dict(zip("ABCDEFGHIJKLMNO",[str(l[0]),fd(l[7]),"ML","GAZIN",f"{l[3]} {l[1]} {l[2]}",str(l[0])]+[""]*9)))
notas=["OPERACION: OLIER S.A. (RUC 80026692-7, Ciudad del Este) - GAZIN INDUSTRIA DE COLCHOES LTDA (Douradina PR, Brasil). Factura PY 26008 del 16/12/2026, CIP Ciudad del Este: FCA Foz do Iguacu USD 22.748,22 + flete 1.900,00 (2 x 950) + seguro 61,78 = CIP 24.710,00. Pago 15 dias despues del embarque = A CREDITO.",
"VALORES A DECLARAR: FOB (FCA) USD 22.748,22 / FLETE USD 1.900,00 (CRT: frete 1.330 + outros 570) / SEGURO USD 61,78 (CRT y factura).",
"CRT BR552204171 (Alves e Pastorini Transportes, Foz do Iguacu 17/12/2026): 207 volumenes, PB 6.567,60 / PN 6.356,90 kg. MIC/DTA BR552205879 (ADL-7087, 96 vol, 3.180,00 kg) y BR552205878 (AAED-137, 111 vol, 3.387,60 kg). DU-E 26BR002343000-0. Aduana Ciudad del Este.",
"CERTIFICADO DE ORIGEN MERCOSUR BR057A18260610394400 (Fecomercio RS, 18/12/2026): 8 lineas, NCM 9404.10.00 (DJO 999921491) y 9404.29.00 (DJO 999921492), cantidades y valores = factura. CERTIFICADORIGEN=BR057A18260610394400 en ambos items.",
"ATENCION: la factura dice 280 paquetes y la LISTA DE EMPAQUE PY 26008 trae productos/cantidades de la PY 26007 (Cristal, Twins, Jacquard). Bultos reales = 207 (CRT y MICs 96+111 = suma de unidades). Pesos por linea: bruto de la factura; neto de la lista (mismo orden y mismo bruto por fila).",
"Unidad 07 (UNIDAD); cantidad estadistica = unidades. Marca GAZIN."]
os.chdir(R+"/salidas"); out="ORDEN_NOTAS_OLIER_GAZIN_PY26008"
generar_orden_notas(filas,notas,out+".xlsx"); generar_csv(filas,out+".csv")
