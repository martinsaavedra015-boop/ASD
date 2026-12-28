# ROENAV - ALKAR SOLO (facturas RI 26007779 espejos + RI 26007780 iluminacion), items del ORDEN unificado
import sys,os
sys.path.insert(0,"/home/user/ASD/maestro_clasificador/src")
from generar_salida import generar_orden_notas, generar_csv
H="/home/user/ASD/maestro_clasificador/historial/ORDEN_NOTAS_ROENAV_UNIFICADO_FRIESENFELD_ALKAR.csv"
rows=[l.rstrip("\r\n").split(";") for l in open(H,encoding="utf-8") if l.strip()]
items=[];cur=None
for r in rows:
    if r[0]=="N": cur=[r]; items.append(cur)
    else: cur.append(r)
al=[it for it in items if it[0][14]=="ALKAR"]
L="ABCDEFGHIJKLMNO"
filas=[dict(zip(L,(r+[""]*15)[:15])) for it in al for r in it]
num=lambda s: float(s.replace(",","."))
its=[f for f in filas if f["A"]=="N"]
# bruto a facturas: 51 (espejos) + 422 (iluminacion) = 473
mx=max(its,key=lambda f: num(f["I"])); mx["I"]=f"{num(mx['I'])+(473-round(sum(num(f['I']) for f in its),2)):.2f}".replace(".",",")
fob=sum(num(f["F"]) for f in its); pb=sum(num(f["I"]) for f in its); pn=sum(num(f["M"]) for f in its)
assert abs(fob-7011.47)<.01 and abs(pb-473)<.01 and abs(pn-380)<.01, (fob,pb,pn)
print(len(al),"items",round(fob,2),round(pb,2),round(pn,2))
notas=["OPERACION: ROENAV (IMPORT ROENAV S.A., RUC 80025153-9) - ALKAR AUTOMOTIVE S.A.U. SOLO (Friesenfeld fue aparte). Items y NCM del ORDEN unificado ya entregado. 8 items, FOB EUR 7.011,47, bruto 473 / neto 380 kg, 10 bultos (3 CTNS + 6 PALLET + 1 CTN).",
"FACTURA RI 26007779 (13/10/2026, albaran 6376186 ESPEJOS): EUR 1.494,57, FOB BILBAO, origen PORTUGAL (010), H.S. 7009.10, 3 CTNS, PB 51 / PN 48 kg -> items 7009.10.00 y 8708.29.99 (carcasas). Vence 12/11/2026, transferencia (A CREDITO).",
"FACTURA RI 26007780 (13/10/2026, albaran 6376185 ILUMINACION): EUR 5.516,90, FOB BILBAO, origen TAIWAN (736), H.S. 8512.20, 7 bultos (6 PALLET + 1 CTN), PB 422 / PN 332 kg -> items 8512. Procedencia ESPANA (011). Vence 12/11/2026 (A CREDITO).",
"FLETE: factura ROENAV/agente 001-001-0054732 (28/12/2026, USD, carpeta PY84010, guia BCMVD2610009, Barcelona -> Montevideo, maritimo-terrestre, FOB, 7,12 unidades): flete maritimo 569,60 + flete terrestre EXENTO 293,70 = FLETE USD 863,30; terrestre gravado 97,90 NO va. SEGURO USD 50,00. En EUR (cotiz. 23/12/2026 USD 6.196,04 / EUR 6.633,48; actualizar al dia): flete EUR 806,37, seguro EUR 46,70.",
"Marca ALKAR (fabricante); repuestos NO originales (aftermarket), las marcas de vehiculos solo indican aplicacion."]
nom="ORDEN_NOTAS_ROENAV_ALKAR_SOLO"
os.chdir("/home/user/ASD/maestro_clasificador/salidas")
generar_orden_notas(filas,notas,nom+".xlsx"); generar_csv(filas,nom+".csv")
