import sys,os
sys.path.insert(0, "/home/user/ASD/maestro_clasificador/src")
from procesar_factura import procesar_factura
from generar_salida import generar_orden_notas, generar_csv
from orden_builder import formato_decimal as fd
STR="8715.00.00"; CS="9401.20.00"; SWG="9401.71.00"; BAS="9403.20.90.000B"
# (factura, codigo, desc, qty, unit, total, lbs, ncm)
R=[("6561409135","2173669","COCHE DE BEBE STROLLER MODES PRAMETTE REDMOND 6DS03RMD",6,175.92,1055.52,147,STR),
("6561409135","2113923","SISTEMA DE VIAJE COCHE CON SILLA PARA AUTO TS SR35 LT LX MODES ELEMENT LX LINO 7DN01LNO",20,208.69,4173.80,792,STR),
("6561409135","2215522","SISTEMA DE VIAJE COCHE CON SILLA PARA AUTO TS SR LX MODES PRAMETTE ONTARIO 7DS05ONT",15,236.24,3543.60,605,STR),
("6561409135","2170910","SISTEMA DE VIAJE COCHE CON SILLA PARA AUTO TS PR SR SF35 LX PREMIER MODES NEST MTW 7EL600MTW",10,380.00,3800.00,423,STR),
("6561409135","2228708","SISTEMA DE VIAJE COCHE CON SILLA PARA AUTO TS SR LT LX MERGE SABLE 2025 7EU00SBB",16,200.00,3200.00,643,STR),
("6561409135","2203031","MOISES CUNA BASSINET SMARTSENSE SOOTHING LUNA 2 9AU100LUN",6,200.00,1200.00,159,BAS),
("6561409135","2216077","SILLA DE BEBE PARA AUTO CAR SEAT EASYTURN 360 CYRAN 8CX00CYY",30,174.00,5220.00,924,CS),
("6561409135","2215481","SILLA DE BEBE PARA AUTO CAR SEAT EXTEND2FIT 3N1 ASHTEN 8AR25AHT",30,144.80,4344.00,752,CS),
("6561409135","2215452","SILLA DE BEBE PARA AUTO CAR SEAT EXTEND2FIT 3N1 CULLEN 8AR25CLQ7",30,144.80,4344.00,752,CS),
("6561409135","2215453","SILLA DE BEBE PARA AUTO CAR SEAT EXTEND2FIT 3N1 TALIA 2024 8AR25TAI7",20,144.80,2896.00,501,CS),
("6561409135","2215325","SILLA DE BEBE PARA AUTO CAR SEAT SLIMFIT3 LX KUNNINGHAM 8BZ22KUN",20,150.00,3000.00,457,CS),
("6561409135","2215328","SILLA DE BEBE PARA AUTO CAR SEAT TURN2ME MANCHESTER 2021 8CF05MHS",30,189.00,5670.00,924,CS),
("6561409135","2186531","ASIENTO ELEVADOR PARA AUTO BOOSTER TURBO 2.0 BACKLESS ANNA 2022 8E119ATY",25,18.28,457.00,133,CS),
("6561409135","2156222","ASIENTO ELEVADOR PARA AUTO BOOSTER NB TURBO LX RIO 8M107ROI",3,33.50,100.50,19,CS),
("6561409135","2184836","MECEDORA COLUMPIO PARA BEBE SWING SMARTSENSE RORI 1AU00RRI",18,199.92,3598.56,403,SWG),
("6561409135","2215486","SILLA DE BEBE PARA AUTO CAR SEAT GRACO 4EVER DLX CHARLIE 2024 8AH405CCX",40,157.50,6300.00,1048,CS),
("6561409136","2173669","COCHE DE BEBE STROLLER MODES PRAMETTE REDMOND 6DS03RMD",6,175.92,1055.52,147,STR),
("6561409136","2113923","SISTEMA DE VIAJE COCHE CON SILLA PARA AUTO TS SR35 LT LX MODES ELEMENT LX LINO 7DN01LNO",8,208.69,1669.52,316,STR),
("6561409136","2170910","SISTEMA DE VIAJE COCHE CON SILLA PARA AUTO TS PR SR SF35 LX PREMIER MODES NEST MTW 7EL600MTW",10,380.00,3800.00,423,STR),
("6561409136","2216077","SILLA DE BEBE PARA AUTO CAR SEAT EASYTURN 360 CYRAN 8CX00CYY",12,174.00,2088.00,369,CS)]
for r in R: assert round(r[3]*r[4],2)==r[5], r
assert round(sum(r[5] for r in R if r[0]=="6561409135"),2)==52902.98
assert round(sum(r[5] for r in R if r[0]=="6561409136"),2)==8613.04
FOB=round(sum(r[5] for r in R),2); LBS=sum(r[6] for r in R); BRUTO=4551.0; NETO_F=0.85
G={}
for r in R: G[r[7]]=G.get(r[7],0)+r[6]
pb={k:round(BRUTO*v/LBS,2) for k,v in G.items()}
ks=list(pb); pb[ks[0]]=round(pb[ks[0]]+BRUTO-sum(pb.values()),2)
pn={k:round(v*NETO_F,2) for k,v in pb.items()}
print(FOB,LBS,pb,pn,sum(pn.values()))
ls=[dict(codigo_ncm=r[7],descripcion_factura=f"{r[2]} COD {r[1]} FACT {r[0]}",cantidad=r[3],fob=r[5],unidad_texto_factura="UNIDAD",pais_origen="720",pais_procedencia="400",nombre_marca="GRACO",peso_bruto=fd(pb[r[7]]),peso_neto=fd(pn[r[7]])) for r in R]
filas,nt=procesar_factura(ls,acuerdo="SIN ACUERDO")
for f in filas:
    if f.get("A")=="N" and f["B"].startswith("9403.20.90") and not f["D"].startswith("LOS DEMAS"): f["D"]="LOS DEMAS "+f["D"]
notas=[f"OPERACION: NEWELL BRANDS DISTRIBUTION LLC (Atlanta GA / Victorville CA) a AMBIENTAL S.A. (RUC 80017147-0). Facturas 6561409135 (USD 52.902,98, 16 lineas) y 6561409136 (USD 8.613,04, 4 lineas) del 28/08/2026, PO JULIO GRACO, sales order 1055866795, shipment 45481463. FOB Origin Collect (EXW Victorville segun HBL), pago NET 60 dias (vence 27/10/2026) -> A CREDITO. Total FOB USD {FOB:,.2f}. Marca GRACO, origen China 720, procedencia USA 400.",
"HBL MIAS00406871 (EMO TRANS / EM Lines, MAERSK OLYMPIC 636S, Long Beach -> Asuncion, embarque 04/09/2026, freight collect, EXW): 1x40HC GCXU5801983 precinto 002458, 355 cartones, 4.511 kg, 67,054 m3. Contenedor CORRECTO = GCXU5801983 (HBL y factura PSF 001-001-0093110 tasa import, despacho 20339Z); facturas y BOL de Graco dicen GCZU5801983 por error. Tasa portuaria PSF Gs 2.112.008, fotocopias MM 0023102 Gs 52.000.",
"PESOS: lista de empaque en LIBRAS por linea (total 9.937 lb; BOL 9.947 lb). Bruto por NCM prorrateado por libras sobre 4.551 kg del REGISTRO de entrada (HBL 4.511; KITAPP marco diferencia 40 kg). NETO ESTIMADO 85 % del bruto (no hay neto en los documentos).",
"FLETE: factura Masterline 001-001-0017124 (21/12/2026): flete maritimo/fluvial EXENTO USD 4.600,00 -> FLETE. Factura 001-001-0017123: gastos EXW en origen EXENTO USD 1.500,00 -> AJUSTE A INCLUIR; gastos locales destino USD 600 gravado NO va. SEGURO: sin poliza -> 1 % FOB.",
"CLASIFICACION: coches y sistemas de viaje (coche + silla de auto, caracter esencial coche, RGI 3b) 8715.00.00; sillas de auto y elevadores booster 9401.20.00; columpio/mecedora SmartSense (asiento con relleno, armazon metalico) 9401.71.00 confianza MEDIA; moises/bassinet SmartSense (mueble de metal, los demas) 9403.20.90.000B confianza MEDIA (KITAPP: 9403.20.10 cocinas, 9403.20.90 los demas)."]+nt
nom="ORDEN_NOTAS_AMBIENTAL_NEWELL_GRACO_6561409135_136"
os.chdir("/home/user/ASD/maestro_clasificador/salidas")
print(generar_orden_notas(filas,notas,nom+".xlsx")); print(generar_csv(filas,nom+".csv"))
