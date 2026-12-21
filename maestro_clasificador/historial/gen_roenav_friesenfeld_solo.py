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
num=lambda s: float(s.replace(",","."))
fob=sum(num(it[0][5]) for it in fr); pb=sum(num(it[0][8]) for it in fr); pn=sum(num(it[0][12]) for it in fr)
print(len(fr),"items", round(fob,2), round(pb,2), round(pn,2))
notas=[f"OPERACION: ROENAV - factura FRIESENFELD SOLA (el despacho unificado Friesenfeld + Alkar NO se hizo; Alkar va aparte). Items y NCM tomados del ORDEN unificado ya entregado (ROENAV_UNIFICADO_FRIESENFELD_ALKAR). {len(fr)} items, FOB USD {fob:.2f}, bruto {pb:.2f} / neto {pn:.2f} kg (pesos del prorrateo del unificado: VERIFICAR contra el registro).",
"FLETE: factura ROENAV / agente 001-001-0054264 (18/12/2026, USD, cambio 6.280,92, carpeta PY83984, guia SGUYMVD089665, Hamburg -> Montevideo, maritimo-terrestre, FOB, 2,61 unidades): flete maritimo 234,90 + flete terrestre EXENTO 107,66 = FLETE A DECLARAR USD 342,56. Flete terrestre gravado 35,89 NO va. SEGURO USD 55,00 (factura del agente).",
"Factura 001-001-0054265 Gs 1.100.000 'Servicio integral de gestion portuaria y almacenaje' (gasto local, no va al valor)."]
nom="ORDEN_NOTAS_ROENAV_FRIESENFELD_SOLO"
os.chdir("/home/user/ASD/maestro_clasificador/salidas")
print(generar_orden_notas(filas,notas,nom+".xlsx")); print(generar_csv(filas,nom+".csv"))
