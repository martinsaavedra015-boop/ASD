import sys,os
sys.path.insert(0,"/home/user/ASD/maestro_clasificador/src")
from generar_salida import generar_orden_notas, generar_csv
H="/home/user/ASD/maestro_clasificador/historial/ORDEN_NOTAS_ROENAV_UNIFICADO_FRIESENFELD_ALKAR.csv"
rows=[l.rstrip("\n").split(";") for l in open(H,encoding="utf-8") if l.strip()]
items=[];cur=None
for r in rows:
    if r[0]=="N": cur=[r]; items.append(cur)
    else: cur.append(r)
fr=[it for it in items if it[0][14]=="FRIESENFELD"]
L="ABCDEFGHIJKLMNO"
filas=[dict(zip(L,(r+[""]*15)[:15])) for it in fr for r in it]
# ajuste bruto al BL SGUYMVD089665 (292 kg): restar diferencia al item de mayor bruto
its=[f for f in filas if f["A"]=="N"]; tot=sum(float(f["I"].replace(",",".")) for f in its)
mx=max(its,key=lambda f: float(f["I"].replace(",",".")))
mx["I"]=f"{float(mx['I'].replace(',','.'))-(round(tot,2)-292):.2f}".replace(".",",")
# neto ajustado a la factura 9486 (78,57 + 143,77 = 222,34 kg)
totn=sum(float(f["M"].replace(",",".")) for f in its)
mx["M"]=f"{float(mx['M'].replace(',','.'))-(round(totn,2)-222.34):.2f}".replace(".",",")
num=lambda s: float(s.replace(",","."))
fob=sum(num(it[0][5]) for it in fr); pb=sum(num(f["I"]) for f in filas if f["A"]=="N"); pn=sum(num(f["M"]) for f in filas if f["A"]=="N")
print(len(fr),"items", round(fob,2), round(pb,2), round(pn,2))
notas=[f"OPERACION: ROENAV - factura FRIESENFELD SOLA (el despacho unificado Friesenfeld + Alkar NO se hizo; Alkar va aparte). Items y NCM tomados del ORDEN unificado ya entregado (ROENAV_UNIFICADO_FRIESENFELD_ALKAR). {len(fr)} items, FOB USD {fob:.2f}, bruto {pb:.2f} / neto {pn:.2f} kg (pesos del prorrateo del unificado; bruto ajustado a 292 kg del BL).",
"BL SGUYMVD089665 (Jauser, 31/10/2026, ANDROUSA 371S, Hamburg -> Montevideo -> Asuncion, maritimo-terrestre, freight collect): 2 pallets, 292 kg, 2,611 m3, marcas IMPORT ROENAV S.A. 108826 No. 1/2 y 2/2, automotive charge air hose, NCM 391739 400932 841480 401699 842129.",
"FACTURA COMERCIAL FRIESENFELD 9486 del 24/09/2026 (firmada): 92 lineas, total EUR 7.856,56 (= FOB del ORDEN), FOB Hamburg, pago 60 dias fecha factura (A CREDITO). Entregas 108826 (11/09) y 108883 (21/09) combinadas. Packing: pallet 1 neto 78,57 / bruto 112 kg; pallet 2 neto 143,77 / bruto 180 kg -> neto 222,34 / bruto 292 kg (= BL). MONEDA EUR.",
"FLETE: factura ROENAV / agente 001-001-0054264 (18/12/2026, USD, cambio 6.280,92, carpeta PY83984, guia SGUYMVD089665, Hamburg -> Montevideo, maritimo-terrestre, FOB, 2,61 unidades): flete maritimo 234,90 + flete terrestre EXENTO 107,66 = FLETE A DECLARAR USD 342,56 = EUR 320,93. Flete terrestre gravado 35,89 NO va. SEGURO USD 55,00 = EUR 51,53 (factura del agente). Cotizacion 21/12: USD 6.241,03 / EUR 6.661,67.",
"Factura 001-001-0054265 Gs 1.100.000 'Servicio integral de gestion portuaria y almacenaje' (gasto local, no va al valor)."]
nom="ORDEN_NOTAS_ROENAV_FRIESENFELD_SOLO"
os.chdir("/home/user/ASD/maestro_clasificador/salidas")
print(generar_orden_notas(filas,notas,nom+".xlsx")); print(generar_csv(filas,nom+".csv"))
