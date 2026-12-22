# Atenas/Elecon 928379 V2: NCM segun Certificado de Origen BR082A18260302208600 (pedido usuario 22/12/2026)
# Electroducto 2 1/2 (COD 19410) -> 7306.30.90.000X ; electroductos 1/2" a 2" -> 7306.90.90.000G
import sys,os,csv,openpyxl
R="/home/user/ASD/maestro_clasificador"; sys.path.insert(0,R+"/src")
from generar_salida import generar_orden_notas, generar_csv
from orden_builder import formato_decimal as fd
base=R+"/historial/ORDEN_NOTAS_ATENAS_ELECON_928379"
rows=list(csv.reader(open(base+".csv"),delimiter=";"))
F=lambda s: float(s.replace(".","").replace(",",".")) if s.count(",") else float(s)
# localizar item 7306
i0=[k for k,r in enumerate(rows) if r[0]=="N" and r[1].startswith("7306")][0]
i1=next(k for k in range(i0+1,len(rows)) if rows[k][0]=="N")
cab=rows[i0]; subs=rows[i0+1:i1]
s30=[s for s in subs if "19410" in s[4]]; s90=[s for s in subs if "19410" not in s[4]]
fob_t=F(cab[5]); br_t=F(cab[8]); ne_t=F(cab[12])
fob30=sum(F(s[1]) for s in s30); fob90=sum(F(s[1]) for s in s90)
q30=sum(int(s[0]) for s in s30); q90=sum(int(s[0]) for s in s90)
br30=round(br_t*fob30/fob_t,2); ne30=round(ne_t*fob30/fob_t,2)
br90=round(br_t-br30,2); ne90=round(ne_t-ne30,2)
c30=list(cab); c30[1]="7306.30.90.000X"; c30[3]=f"LOS DEMAS EN {q30} UNIDAD {s30[0][4]}"
c30[5]=fd(fob30); c30[6]=c30[7]=str(q30); c30[8]=fd(br30); c30[12]=fd(ne30)
c90=list(cab); c90[1]="7306.90.90.000G"; c90[3]=f"LOS DEMAS EN {q90} UNIDAD DETALLADO EN SUBITEM"
c90[5]=fd(fob90); c90[6]=c90[7]=str(q90); c90[8]=fd(br90); c90[12]=fd(ne90)
# bruto total EXACTO = CRT 12.225,937 (3 decimales; KITAPP rechazo 12.225,94 vs bultos 12.225,937)
BRUTO_CRT=12225.937
otros=sum(F(r[8]) for r in rows if r[0]=="N" and not r[1].startswith("7306"))
br90=round(BRUTO_CRT-otros-br30,3); c90[8]=f"{br90:.3f}".replace(".",",")
# UNIDAD ESTADISTICA de 7306 = KG: cantidad estadistica (col H) = peso neto (KITAPP: "La cantidad
# estadistica 82 tiene que ser igual al peso neto 1,388.1"). Subitems: estadistica = kg neto prorrateado por FOB.
c30[7]=c30[12]; c90[7]=c90[12]
kgs=[round(ne90*F(x[1])/fob90,2) for x in s90]; kgs[-1]=round(ne90-sum(kgs[:-1]),2)
s90=[x[:5]+[fd(k)]+x[6:] for x,k in zip(s90,kgs)]
new=rows[:i0]+[c30]+[c90]+s90+rows[i1:]
filas=[dict(zip("ABCDEFGHIJKLMNO",r)) for r in new]
notas=[r[1] for r in openpyxl.load_workbook(base+".xlsx").worksheets[1].iter_rows(min_row=2,values_only=True) if r[1]]
notas=[n for n in notas if not (n.startswith("CLASIFICACION") or n.startswith("ACUERDO MERCOSUR") or n.startswith("Partida 7306"))]
notas=[n for n in notas if not n.startswith("FLETE A DECLARAR")]
notas.insert(5,"FLETE A DECLARAR = USD 1.993,90 (decision del usuario 22/12/2026): parte EXENTA de la factura del agente ALUDRA S.A. 001-002-0001292 (21/12/2026, flete terrestre Guarulhos-Asuncion USD 2.725,00 = exenta 1.993,90 + gravada 731,10; la gravada no va). Gastos de despacho y liberacion USD 250 exentos en factura APARTE 001-002-0001293: NO van como ajuste (solo si estan en la misma factura que el flete). SEGURO 1 % FOB = USD 293,23. Pago a credito (Aludra).")
notas.insert(2,"CLASIFICACION SEGUN CERTIFICADO DE ORIGEN (pedido del usuario): electroducto 2 1/2 pulg COD 19410 en 7306.30.90.000X (linea 1 del CO, DJO 73063090 20/04/2026); electroductos 1/2 a 2 pulg (COD 19350/19360/19370/19375/19380/19400) en 7306.90.90.000G (lineas 2-7 del CO, DJO 73069090 13/05/2026), igual que la factura. Curvas 7307.19.20, mano francesa/perfil/chumbador 7326.19.00, abrazaderas 7326.90.90 (factura y CO).")
notas.insert(3,"ACUERDO MERCOSUR: CERTIFICADO DE ORIGEN DIGITAL BR082A18260302208600 (FECOMERCIO PR, 27/11/2026, factura 928379, 25 lineas). Todos los items: CERTIFICADORIGEN=BR082A18260302208600. LPI ACERO (Res. MIC 892/2011, NCM 7306.30 y 7306.61): solo el item 7306.30.90 (82 u): AUTOLPIACERO=26VUISOL0114245T (solicitud VUI siderurgicos, 22/12/2026).")
notas.append(f"Partida 7306.30.90.000X: 1 linea (82 u, FOB {fd(fob30)}). Partida 7306.90.90.000G: 6 lineas en un item con 6 subitems (1.694 u, FOB {fd(fob90)}). Pesos del item original prorrateados por FOB: 7306.30.90 bruto {fd(br30)} / neto {fd(ne30)}; 7306.90.90 bruto {fd(br90)} / neto {fd(ne90)}.")
os.chdir(R+"/salidas")
out="ORDEN_NOTAS_ATENAS_ELECON_928379_V2_CO"
generar_orden_notas(filas,notas,out+".xlsx"); generar_csv(filas,out+".csv")
print(q30,fob30,br30,ne30,"|",q90,fob90,br90,ne90)
