# Atenas Energia / Elecon - Fatura 502284 (07/12/2026), CRT BR-3592-00073 (Rayo, 18/12/2026)
# Clasificacion = misma que 928379 V2 (segun CO anterior): 19410 (2 1/2") 7306.30.90.000X; 1/2"-2" 7306.90.90.000G
# Pesos por linea del ROMANEIO (columnas BRUTO/LIQUIDO invertidas en el romaneio: neto = la menor, CRT PN 27.022,69)
import sys,os
R="/home/user/ASD/maestro_clasificador"; sys.path.insert(0,R+"/src")
from generar_salida import generar_orden_notas, generar_csv
from orden_builder import formato_decimal as fd
E="ELECTRODUCTO TUBO DE ACERO GALVANIZADO PESADO {} CON ROSCA NPT COD {}"
C="CURVA DE ACERO GALVANIZADO NBR5597 {} X 90 GRADOS CON ROSCA NPT COD {}"
A="ABRAZADERA TIPO D CON TORNILLO DE ACERO GALVANIZADO {} COD {}"
# (ncm, cant, fob, neto, bruto, desc)
L=[("7307.19.20",2,31.32,9,9.45,C.format("2 1/2 PULG","20913")),
("7307.19.20",2,18.98,5.4,5.67,C.format("2 PULG","20911")),
("7307.19.20",5,31.75,9,9.45,C.format("1 1/2 PULG","20909")),
("7307.19.20",3,14.61,3.3,3.465,C.format("1 1/4 PULG","20907")),
("7307.19.20",7,17.99,4.69,4.9245,C.format("1 PULG","20905")),
("7307.19.20",3,5.34,1.2,1.26,C.format("3/4 PULG","20903")),
("7306.30.90",189,8057.07,3591,3770.55,"ELECTRODUCTO TUBO DE ACERO GALVANIZADO NBR5597 2 1/2 PULG CON ROSCA NPT COD 19410"),
("7306.90.90",798,5314.68,2593.5,2723.175,E.format("1/2 PULG","19350")),
("7306.90.90",1407,11762.52,4924.5,5170.725,E.format("3/4 PULG","19360")),
("7306.90.90",394,4716.18,2190.64,2300.172,E.format("1 PULG","19370")),
("7306.90.90",331,6874.87,3210.7,3371.235,E.format("1 1/2 PULG","19380")),
("7306.90.90",919,14759.14,6616.8,6947.64,E.format("1 1/4 PULG","19375")),
("7306.90.90",96,2651.52,1248,1310.4,E.format("2 PULG","19400")),
("7326.19.00",189,313.74,75.6,79.38,"MANO FRANCESA SOPORTE DE ACERO GALVANIZADO SIMPLE 200 MM COD 495537EXP"),
("7326.19.00",52,188.76,45.76,48.048,"MANO FRANCESA SOPORTE DE ACERO GALVANIZADO SIMPLE 400 MM COD 495579EXP"),
("7326.19.00",87,1220.61,306.24,321.552,"MANO FRANCESA SOPORTE DE ACERO GALVANIZADO REFORZADA 800 MM COD 495561EXP"),
("7326.19.00",154,3880.80,1524.785,1601.024,"PERFIL CANAL DE ACERO GALVANIZADO PERFORADO 38 X 38 X 6 M COD 141548EXP"),
("7326.19.00",6195,4336.50,398.9574,418.9014,"CHUMBADOR ANCLAJE DE ACERO GALVANIZADO CB 3/8 X 2 1/2 PULG COD 225721EXP"),
("7326.90.90",1190,333.20,28.56,29.988,A.format("1/2 PULG","225717")),
("7326.90.90",2100,1134.00,79.8,83.79,A.format("3/4 PULG PESADA","225495")),
("7326.90.90",595,339.15,20.23,21.2415,A.format("1 PULG PESADA","227142")),
("7326.90.90",490,431.20,29.4,30.87,A.format("1 1/2 PULG PESADA","225488")),
("7326.90.90",1365,1201.20,76.44,80.262,A.format("1 1/4 PULG PESADA","225462")),
("7326.90.90",140,127.40,12.04,12.642,A.format("2 PULG PESADA","225477")),
("7326.90.90",245,289.10,17.15,18.0075,A.format("2 1/2 PULG PESADA","227213"))]
assert sum(l[1] for l in L)==16958 and abs(sum(l[2] for l in L)-68051.63)<.01
assert abs(sum(l[3] for l in L)-27022.69)<.01 and abs(sum(l[4] for l in L)-28373.82)<.01
IT=[("7307.19.20","7307.19.20.000B","DE ACERO",False),("7306.30.90","7306.30.90.000X","LOS DEMAS",True),
    ("7306.90.90","7306.90.90.000G","LOS DEMAS",True),("7326.19.00","7326.19.00.000E","LAS DEMAS",False),("7326.90.90","7326.90.90.000Y","LAS DEMAS",False)]
cab=[]; 
for ncm,cod,txt,kg in IT:
    x=[l for l in L if l[0]==ncm]; q=sum(l[1] for l in x)
    cab.append([ncm,cod,txt,kg,x,q,round(sum(l[2] for l in x),2),round(sum(l[3] for l in x),2),round(sum(l[4] for l in x),2)])
d=round(28373.82-sum(c[8] for c in cab),2); max(cab,key=lambda c:c[8])[8]+=d
d=round(27022.69-sum(c[7] for c in cab),2); max(cab,key=lambda c:c[7])[7]+=d
filas=[]
for ncm,cod,txt,kg,x,q,fob,ne,br in cab:
    est=fd(ne) if kg else str(q)
    desc=f"{txt} EN {q} UNIDAD {x[0][5]}" if len(x)==1 else f"{txt} EN {q} UNIDAD DETALLADO EN SUBITEM"
    filas.append(dict(zip("ABCDEFGHIJKLMNO",["N",cod,"MERCOSUR",desc,"07",fd(fob),str(q),est,fd(br),"2","508","508",fd(ne),"ML","ELECON"])))
    if len(x)>1:
        for l in x:
            filas.append(dict(zip("ABCDEFGHIJKLMNO",[str(l[1]),fd(l[2]),"ML","ELECON",l[5],fd(l[3]) if kg else str(l[1])]+[""]*9)))
notas=["OPERACION: ATENAS ENERGIA S.A. (RUC 80040465-3) - ELECON INDUSTRIA E COMERCIO LTDA (Guarulhos SP, Brasil). Fatura 502284 del 07/12/2026, EXW Sao Paulo, pago 100 % anticipado (CONTADO). 25 lineas, 16.958 unidades, USD 68.051,63. Origen Brasil 508.",
"CRT BR-3592-00073 (Rayo Transporte S.R.L., Guarulhos 18/12/2026): 115 volumenes, PB 28.373,82 / PN 27.022,69 kg, EXW USD 68.051,63. Flete destinatario: Guarulhos-Ciudad del Este 1.575,00 + Ciudad del Este-Asuncion 525,00 = USD 2.100,00. Aduanas: Multilog Foz / ANNP Ciudad del Este. DU-E: no figura en el CRT (pendiente).",
"FLETE A DECLARAR: USD 2.100,00 del CRT (regla: CRT con flete). Si llega factura del AGENTE (ej. Aludra) con flete, ver excepcion Atenas 597 (parte exenta). SEGURO: 1 % FOB = USD 680,52 (criterio Atenas 597) salvo poliza.",
"CLASIFICACION (igual a Atenas 928379 V2 segun CO): electroducto 2 1/2 COD 19410 en 7306.30.90.000X; electroductos 1/2 a 2 pulg en 7306.90.90.000G; curvas 7307.19.20.000B; mano francesa/canal/chumbador 7326.19.00.000E; abrazaderas 7326.90.90.000Y. Factura con las mismas NCM.",
"7306: unidad estadistica KG -> cantidad estadistica = kg neto (item y subitems). LPI ACERO (Res. MIC 892/2011): item 7306.30.90 (189 u, 3.591 kg neto, FOB 8.057,07) -> solicitud VUI siderurgicos 26VUISOL0115207S (AUTOLPIACERO=26VUISOL0115207S en item 7306.30.90).",
"PESOS: por linea del romaneio (pedido 502284), columnas PESO BRUTO / PESO LIQUIDO invertidas en el romaneio (neto = menor). Totales ajustados a CRT.",
"CERTIFICADO DE ORIGEN MERCOSUR: pendiente -> CERTIFICADORIGEN en todos los items (si el CO trae otra NCM, avisar)."]
os.chdir(R+"/salidas"); out="ORDEN_NOTAS_ATENAS_ELECON_502284"
generar_orden_notas(filas,notas,out+".xlsx"); generar_csv(filas,out+".csv")
