# Reglas aprendidas con el usuario (OBLIGATORIAS en todas las sesiones)

Usuario: despachante SAAVEDRA NIELSEN MARTIN IGNACIO (RUC 40376770),
trabaja en espanol, sistema KITAPP 2.0 (DNIT). Todo lo de este archivo fue
corregido o aclarado por el usuario: NO volver a preguntarlo ni repetir el
error. "Revisa todo antes de enviarme": validar cada archivo antes de mandarlo.

## 1. CSV / XLSX del ORDEN

- Sin fila de titulos, sin BOM, sin comillas, ASCII (sin tildes ni n con tilde).
  Hoja ORDEN del XLSX igual (sin encabezado, celdas texto).
- Correr `python3 src/validar_csv.py salidas/<archivo>.csv` antes de entregar.
- Cantidad decimal en la descripcion con coma: `EN 24475,20 KILOGRAMO`.
- Pesos bruto y neto SIEMPRE cargados; si no vienen por item, prorratear.
  La suma de brutos debe ser EXACTA al bruto de la guia/BL (el sistema
  rechaza "peso bultos 759 <> items 759,73"). Bruto nunca menor que neto.
  Si el bruto de la guia/CRT tiene 3 decimales (ej. 12.225,937), la suma de items debe dar esos 3
  decimales: poner el ajuste con 3 decimales en el item mayor (ej. 8260,337); KITAPP rechazo
  "BULTOS 12.225,937 ES DIFERENTE AL TOTAL DECLARADO EN LOS ITEM 12.225,94" (Atenas 597, 22/12/2026).
- Un item por NCM (no separar por factura ni por certificado). Varios
  certificados/facturas en el mismo item: `CERTIFICADORIGEN=A / B / C`.
  Facturas "entre barras": `4493/4494/4495`.
- EXCEPCION: si la autorizacion DINAVISA NO esta agrupada por partida, un item
  por cada linea de la DINAVISA. NUNCA ponerlas como subitems ("no puede ser
  sub item").
  PERO: si las lineas DINAVISA son de la MISMA partida y el MISMO registro (ej. Agubaby D26015,
  DINAVISA 5217216: 4 talles de panales 9619.00.00.100, registro 004707-01-DM), el usuario
  pidio UN ITEM con SUBITEMS (uno por linea/talle).
  CORREGIDO 18/12/2026 (Bilal BTI2026000000169): si la DINAVISA y/o la LPI MIC traen UNA
  AUTORIZACION POR LINEA (DNV5217113-001..-005, MIC5226048-001..-005) -> UN ITEM POR LINEA
  ("ahi esta por item... habia sido"), cada item con SU autorizacion:
  item n -> AUTODINAVISA=DNV5217113-00n2026 / AUTORIZALPIDOMI=MIC5226048-00n2026.
  Solo se agrupa en 1 item con subitems cuando hay UNA sola autorizacion para todas las lineas
  (ej. Agubaby D26015).
- Tipo de item: N normal; **M materia prima** (programas de produccion /
  maquila, ej. Dulce Hogar PPA 9920); G cuando corresponda.
- Materia prima: UN item por cada solicitud de liberacion de MP. Flete y
  seguro se prorratean por FOB. Seguro estimado 1 % del FOB si no hay poliza.
- Si hay certificado de origen MERCOSUR/ACE: acuerdo `MERCOSUR` (o el ACE). Valores validos
  habituales: MERCOSUR, MERCOCHILE, MERCOPERU, MERCOBOLIVIA, SIN ACUERDO. REGLA DEL USUARIO:
  "tener en cuenta el AC del C.O." -> el acuerdo del item es SIEMPRE el que figura en el
  certificado, PERO el CSV de KITAPP SOLO acepta MERCOSUR, MERCOCHILE, MERCOPERU, MERCOBOLIVIA,
  SIN ACUERDO: `ACE 74` da "ERROR AL VALIDAR ARCHIVO CSV ACUERDO INVALIDO" (despacho 573).
  CO bajo ACE 74 (automotriz PY-BR, ej. remolque Farias e Klein FK 137) -> en el CSV
  `SIN ACUERDO` (decision del usuario); igual pasar en el chat CERTIFICADORIGEN=<nro del CO>.
  Lista de acuerdos del item en KITAPP (codigo - descripcion): `AAP.CE 74` (AAP.CE NRO. 74 CON
  BRASIL), `ALADI-PAR4` (ALADI PAR 4), MERCOBOLIVIA (ACE 36), MERCOCHILE (ACE 35), MERCOPERU
  (ACE 58), MERCOSUR (AR-BR-PY-UY ACE 18), SIN ACUERDO. Para CO del ACE 74: elegir a mano
  `AAP.CE 74` en el item despues de subir el CSV (o probar ese codigo en el CSV, no confirmado).
- El certificado de origen manda; si el CO trae otra partida, mantener la del
  CO salvo error grave (avisar).
- Marca: la que figura en el producto/documento (ej. "FARIAS E KLEIN",
  "DR.ALTHEA"); ML marca libre por defecto.
  Si la marca NO figura en ningun documento, se pone el PROVEEDOR
  (exportador/fabricante) como marca, nunca "SIN MARCA" (ej. Cosbe BTB 200.01
  -> SHEIKHAN SPORTS).
  Un nombre de producto/grado (ej. "JADE CZ-328" en PET de Complast) NO es marca:
  va en la descripcion y la marca es el proveedor (TRICON DRY CHEMICALS).
- El NCM sale de lo que ES el producto, no de que permiso pide (avisar si el
  usuario lo cambia para evitar un permiso, ej. INTN).
- Productos electricos (ej. aspiradora nasal electrica) se clasifican como
  aparato electrico/bomba, no como articulo manual.
- Facturas comerciales mandan sobre el despacho provisorio (origen por
  linea, incoterm, fecha).
- Un despacho "unificado" lleva SOLO las facturas que el usuario indica
  (ej. Roenav: Friesenfeld + Alkar, NRF NO). ACTUALIZADO 21/12/2026: Friesenfeld finalmente
  vino SOLO (no se unifico) -> ORDEN_NOTAS_ROENAV_FRIESENFELD_SOLO (sus 23 items del unificado);
  flete agente = maritimo + terrestre exento (342,56), seguro 55.

- Factura CFR/CIF (flete y/o seguro incluidos en el precio): en el CSV va el FOB =
  valor factura - flete (- seguro si CIF); el flete/seguro se declaran aparte en caratula.
  Si no hay importe de flete en los documentos, pedirlo (Complast/Tricon 555042, 15/12/2026).

- Factura en GUARANIES (aunque traiga el equivalente en EUR/USD): el FOB se declara en
  guaranies, la divisa de la factura (JCDecaux 9000150062: PYG 6.598.026). TODO en guaranies:
  flete y seguro tambien convertidos a Gs con la cotizacion del dia.
- CPT/CFR/CIF: SIEMPRE restar un flete (real o ESTIMADO) al FOB, aunque el flete real supere
  el valor de la factura (JCDecaux CPT: flete estimado 20 % del CPT).
  - EXCEPCION confirmada (JCDecaux 9000149931, reposicion sin valor comercial, "value for customs
    only"): el usuario indico declarar FOB = VALOR TOTAL DE LA FACTURA, FLETE = el de la GUIA
    (weight charge convertido a la cotizacion del dia) y SEGURO = 1 % del FOB.

## 2. Sufijos y subfijos

- Sufijos/subfijos se pasan EN EL CHAT, nunca dentro del CSV.
- Formato de entrega: tabla por item con sufijos del item + subfijos.
- Cosmeticos 3304.99.10: NA01 cremas de belleza, NA02 cremas nutritivas,
  NA03 lociones tonicas, NA00 ninguna. NB envase: 01 rociador, 02 dosificador,
  03 ampollas, 04 potes, 05 pomos (= TUBOS, no existe NB07 en KITAPP), 06 latas, 00. NC00.
  ZA = contenido neto en ml por envase, ZB = envases por caja.
- 3304.99.90: NA05 antisolares (+ NB envase); mascarilla NA00-NB00.
- Sufijos de item 3304: `OPCIO1=ISCPOSICION NO=MUESTRAS OPCIO1=PRODDIVERSOS`
  (el sistema puede mostrar OPCIO2 en ISCPOSICION; es normal).
- 3401.30: `NO=MUESTRAS OPCIO1=PRODDIVERSOS` + documento `AUTORIZALPIDOMI=`
  (LPI del MIC).
- PRODDIVERSOS: OPCIO1 = PARA USO HUMANO (VENTANILLA UNICA DEL IMPORTADOR)
  -> la que va cuando la DINAVISA es por VUI. OPCIO2 = uso humano sistema
  convencional. OPCIO3 = uso VETERINARIO (no usar en cosmeticos).
  OJO (22/12/2026, Nilcos 604): el ORDEN de las opciones del presupuesto PRODDIVERSOS CAMBIA segun la
  partida (3305.90: 1 convencional / 2 veterinaria / 3 VUI; 3401.30: 1 VUI / 2 convencional / 3
  veterinaria). Indicar SIEMPRE por TEXTO: "PARA USO HUMANO (VENTANILLA UNICA DEL IMPORTADOR)" cuando
  la DINAVISA es por VUI; no guiarse por el numero OPCIOx del provisorio.
- Documento DINAVISA en todos los items: `AUTODINAVISA=<nro solicitud>`.
- Champu/acondicionador (Ballerina): NA01 para acondicionadores; ZA/ZB.
- 3924.10: NA01 juegos / NA02 surtidos / NA03 individuales; PA material
  01 PE, 02 PP, 03 melamina, 04 acrilico, 05 PS, 06 PVC, 00 otro.
  Sufijo item `NO=BIBERONES`.
- 3924.90 esponjas de limpieza (Scrub Daddy, poliuretano): NA03 presentados
  individualmente - NB02 otros articulos de uso domestico - PA00 (PU no esta en
  la lista). NA: NA01 juegos/NA02 surtidos/NA03 individual; NB: NB01 utensilios
  domesticos/NB02 otros art. domesticos/NB03 higiene o tocador.
  Scour Daddy (malla sin grano abrasivo) NO va en 6805: queda 3924.90.
- 5514 textiles: ZA ancho cm, ZB g/m2, ZC % sintetico, ZD % algodon.
- 7013.49 (vidrio): sin sufijos.
- 3306.10 pasta dental (Nilcos LUK): subfijos por subitem ZA = contenido neto en
  GRAMOS por envase, ZB = cantidad de envases por caja (unidades / cajas del PL).
- 3401.11.90 JABON DE TOCADOR en barra AUVE (Nilcos/Bilal Sabuncu), segun despacho
  oficializado 26038IC04006072U: sufijos de item `NO=DESECHOSTOXICOS NO=MUESTRAS`;
  documento `AUTORIZALPIDOMI=<LPI MIC>` (+ `AUTODINAVISA=` si hay DINAVISA);
  subfijo por subitem `NA00-NB00-NC00-ZA(gramos 6 dig)-ZB(unid por caja 6 dig)`,
  ej. 125 g x 72 = `NA00-NB00-NC00-ZA(000125)-ZB(000072)`. Descuento "paper
  refundation" como AJUSTE A DEDUCIR.
- 3401.11.90 toallitas humedas (Agubaby): NA06 (papel, guata, fieltro y tela sin
  tejer impregnados de jabon o detergente) - NB00 - NC00 (no moldeados), en cada subitem.
- `NO=AEROPARTES`, `NO=DESECHOSTOXICOS` son respuestas "NO" correctas.

- 6116.10 guantes de punto recubiertos (Cosbe BTB 200.01, guantes de arquero):
  subfijo por subitem PA01=Guantes (opciones KITAPP: PA00 ninguna, PA01 guantes,
  PA02 mitones, PA03 manoplas). 6216.00 probablemente igual (confirmar en KITAPP).
  Luego PB = destinatario: PB01 hombres, PB02 mujeres, PB03 ninas o ninos, PB00
  ninguna. Guantes adulto talles 8-11 -> PA01-PB01; junior talles 4-7 -> PA01-PB03.
  Luego PC = recubrimiento: PC01 caucho, PC02 cuero, PC03 plastico, PC00 ninguna.
  Guantes de arquero (palma de latex = caucho) -> PA01-PB01-PC01.
  Luego ZA = porcentaje del componente mayoritario en peso (valor). Los docs de
  Cosbe no traen composicion: se estimo 60 (latex); pedir composicion al proveedor.

- UNIDAD ESTADISTICA distinta de la declarada: KITAPP convierte y rechaza con
  "La cantidad estadistica no es igual a la cantidad unidad declarada al realizar
  la conversion". 6116.10 (guantes): declarada PAR (08), estadistica UNIDAD (07)
  -> cant. estadistica = pares x 2 (item y subitems). Aplicado tambien a 6216.00.
  7306 (tubos, ej. 7306.30.90 / 7306.90.90): unidad estadistica KG -> cantidad estadistica (col H) =
  PESO NETO del item, y en subitems el kg neto prorrateado (KITAPP: "La cantidad estadistica 82 tiene
  que ser igual al peso neto 1,388.1", Atenas 597). Si no, KITAPP pisa el neto con la cantidad.
  3401.30 (jabon liquido Ballerina): tambien unidad estadistica KG -> cant. estadistica = kg neto
  (item y subitems) (KITAPP "7,800 tiene que ser igual al peso neto 5,850", Nilcos despacho 604).

- Presupuesto KITAPP "PRENDASIAVALREF" (prendas de origen asiatico, valor
  referencial): 6116.10 guantes de arquero -> "GUANTES DE PUNTO, RECUBIERTOS CON
  PLASTICO O CAUCHO" (no LOS DEMAS). Cosbe BTB 200.01, Pakistan.

- 6216.00 guantes no de punto (junior de arquero Cosbe): sufijos NA01 Guantes,
  NB (destinatario; junior -> ninos si existe la opcion), NC = mezcla textil
  (NC01 seda, NC02 poliester, NC03 nylon, NC04 rayon, NC05 algodon, NC06 lana,
  NC07 pelo fino, NC08 lino, NC09 acetato, NC03 con plastico, NC00 ninguna):
  sin opcion caucho -> NC02 poliester (dorso textil tipico).
  NB03 ninos (junior). ND = recubrimiento: ND01 caucho, ND02 cuero, ND00 ninguna
  -> ND01 (palma latex). Completo: NA01-NB03-NC02-ND01.

- 3701.30.21 planchas de aluminio para CTP (Grafica Paraguaya / Lumila A713): ZA = placas
  por caja (50), ZB = longitud en mm (745), ZC = anchura en mm (605).

## 3. Identificadores de aduana

Estan en `cache/identificadores_aprendidos.json` (versionado). Si el
usuario pasa un identificador, guardarlo ahi. No adivinar letras: si no esta,
preguntar (ej. 8544.20.00 es .000M, NO X).

## 4. Codigos de pais

USA 400, China 720, Corea del Sur 728, Brasil 508, Chile 512, Espana 011,
Portugal 010, India 664, Taiwan 736, Turquia 052, Nueva Zelanda 804,
Rumania 066, Alemania 004, Colombia 480.

## 5. Estimacion de tasas (planilla `plantillas/ESTIMAR_TASA_ANNP.xlsx`)

- CDE (ANNP Ciudad del Este): almacenaje por tramo de valor 0,50 % hasta
  USD 20k; 0,475 % hasta 50k; 0,45 % hasta 100k; 0,40 % hasta 200k; 0,35 %
  mas. Servicios = (kg + tara camion: PY 9.600 / BR 16.100) x 2,8 Gs
  + 15.000/dia estacionamiento + 15.000 bascula, redondeo a 100. + Sofia
  31.930 + red bancaria ~5.800. IVA 10 %. Si va a deposito sin camion en
  recinto, servicios varios ~2.200 (caso Farias real 611.830).
- CDE dato real 14/12/2026 (Olier/Artany 26005IC04033426R, V.I. Gs 320.130.389 = USD 50.784,
  26.720 kg, DEPOSITO A, camion TRIN PY): factura ANNP 002-001-0366692 Gs 1.665.569 IVA incl.
  (gravado 1.514.154 + IVA 151.415). Almacenaje 0,45 % = 1.440.587 -> resto 73.567 (Sofia/red
  37.666 + servicios ~35.900): NO se cobro el servicio por kg de camion. La formula con camion
  (1.770.948) sobreestimo 6 %: si la carga va a DEPOSITO, estimar sin el (kg+tara) x 2,8.
- ENC (Encarnacion): almacenaje 0,425 % tramo 50-100k; servicios t x 2.000
  + 20.000 acceso remolque + 20.000 bascula + 20.000/dia + 20.000
  estacionamiento remolque. Sin Sofia. IVA 10 %.
- AERO (DINAC): 1,3 % del valor imponible primeros 10 dias + USD 1/m3;
  IVA 10 % sobre tasa + comision CDAP 19.299 sin IVA (calibrado Atenas 231.116).
  Dato real 17/12/2026 JCDecaux 26002IC04034561P (VI 7.046.510, 1 bulto 295 kg / 518 kg cobrables,
  DINAC C3): TASA IMPORTACION 97.950 (1,39 % VI) + SERVICIOS VARIOS 236.669 (~Gs 800/kg bruto)
  + IVA 33.462 + CDAP 19.035 = Gs 387.116. Carga pesada: sumar SERVICIOS VARIOS por kg
  (la formula 1,3 % + USD 1/m3 subestimo: 141.485).
- PUERTO SEGURO FLUVIAL (Villeta), dato real 02/12/2026 (Ambiental 19111M, 1x40HC):
  tasa import fluvial FCL 1.499.155 + manipuleo 139.871 + PBIP 153.859 + bascula
  139.871 + enlace Sofia 104.904 = Gs 2.037.660 IVA incluido (cotiz. 6.357,79).
- PUERTO SEGURO FLUVIAL dato real 15/12/2026 (Nilcos, 9 contenedores FCL, factura
  001-001-0091998): por contenedor tasa import 840.043 + manipuleo 140.007 + PBIP
  154.008 + bascula 140.007 = 1.274.065; + enlace Sofia 105.005 una vez. Total
  11.571.590 IVA incl. (vs 1.499.155 de tasa en el 40HC de Ambiental: la tasa
  varia por contenedor/tamano; usar ~1,27-1,93 M por contenedor segun tamano).
- PUERTO SEGURO FLUVIAL datos reales 16/12/2026 Ambiental 1x40HC c/u: 64055 (IC04-19844C,
  TRHU5669493) Gs 1.684.783; 63169 (IC04-19847F, CAAU5269326) Gs 1.793.229. Fijos por
  contenedor manipuleo 140.007 + PBIP 154.008 + bascula 140.007 + Sofia 105.005 = 539.027;
  la tasa import varia (1.145.756 / 1.254.202): parece ligada al valor de la carga.
- PUERTO SEGURO TERRESTRE (Solucion Logistica, Mariano R. Alonso), dato real 17/12/2026 (Cosbe BTB200-01,
  BL FSA-0182695, LCL a deposito): T.P. import LCL 1.732.500 + gate out 660.000 + bascula 75.000 +
  desconsolidacion a deposito 866.250 + estibas en deposito 791.250 = Gs 4.125.000 IVA incl.
  Fotocopias AEA sucursal Pto. Seguro Terrestre: Gs 42.000 (84 copias x 500).
- PUERTO SEGURO FLUVIAL, datos reales 17/12/2026 (cotiz. 6.278,11): tarifas FIJAS EN USD (IVA incl.):
  tasa import FCL USD 132,00 (Gs 828.711) + manipuleo USD 22,00 (138.118) + PBIP USD 24,20 (151.930)
  + bascula/VGM USD 22,00 (138.118) POR CONTENEDOR + enlace Sofia USD 16,50 (103.589) POR DESPACHO.
  1 cont (Nilcos LMZ UETU6906123, PSF 0092560) = Gs 1.360.466; 3 cont (Nilcos PSF 0092568) = 3.874.220.
- CAACUPE-MI (puerto privado Asuncion), dato real 03/12/2026 (Complast 558360, 2 contenedores,
  50.564 kg, valor imponible Gs 377.321.274): tasa portuaria Gs 2.445.601 por contenedor IVA incl.
  (bascula, manipuleo, PBIP, EIR, cierre y periodo de contenedor en 0). Total 4.891.202; si el
  importador es agente de retencion se descuenta retencion IVA 70 % (311.258) -> a pagar 4.579.944.
- CANON (mandato electronico) = 2,5 jornales = Gs 292.692 por despacho (dato de
  liquidaciones 2026). "Canon + tasa" = 292.692 + tasa ANNP estimada.
- El usuario lo quiere SOLO para estimar.

- Factura de flete del agente (ej. PLS): los GASTOS en columna EXENTA (gastos en
  origen) van como AJUSTE A INCLUIR, no sumados al flete. Flete = SOLO los fletes
  de la columna EXENTA (maritimo + terrestre exento). Todo lo GRAVADO (flete
  terrestre gravado, gastos locales) NO va. (Cosbe BTB 200.01: flete 590,62 +
  ajuste a incluir 300,00.)

## 6. Planillas modelo (`plantillas/`)

- Excel del usuario se cerro ("encontro un problema") con xlsx grabados por openpyxl y por
  LibreOffice. Para la planilla DINAVISA usar `src/planilla_dinavisa_xml.py` (edita el XML del
  modelo del usuario, misma estructura que su Excel).
- DINAVISA: el usuario usa el formato CORTO `plantillas/PLANILLA_DINAVISA_CORTA_MILENA.xlsx`
  (Hoja1, encabezado fila 4: B NCM, C RS, D VENCIMIENTO, E DESCRIPCION, F descripcion+medida,
  G FABRICANTE, H PAIS, I ACLARACION, J CANT CAJAS, K UNIDADES, L NETO, M BRUTO, N FOB; totales =SUM).
  Nilcos/MILENA (Fujian Time and Tianhe): 9619.00.00.900D, toallas RS 004704-01-DM, protectores
  004702-01-DM (vencen 18/01/2027), pais 720, protector 155mm de factura se declara 160MM.
  004702 (cert. 22/08/2025 + notif. 29/08 y 12/12/2025) cubre 160MM/180MM en bolsas de 8, 15, 20 y 30
  (y Black 15/20/30). 004704 notif. 02/05/2025: toallas 160 sin alas, 220 ultrafina, 240 normal y
  clasica, 290 nocturna, 350 ultrafina nocturna. En la VUI, protectores SIEMPRE con 004702.
  Una linea por item de factura; kilos de la lista de empaque. Junto con la planilla pasar los PDF
  separados en carpeta por embarque: `01. FACTURA <nro>.pdf`, `02. LISTA DE EMPAQUE.pdf`, `03. BL <nro>.pdf`.
- LPI MIC, liberacion de MP (una
  solicitud por partida de MP; produccion = metros / consumo por unidad que da
  el usuario, ej. 1,38 m/u), estimacion de tasas.
- LPI ACERO = LICENCIA PREVIA DE IMPORTACION de PRODUCTOS SIDERURGICOS (NO decir "automatica", usuario 22/12/2026), Res. MIC N° 892/2011
  (NCM 7306.30 y 7306.61): requiere inscripcion previa en el Registro de Importadores de productos
  siderurgicos (renovacion anual); una licencia por operacion, validez 30 dias corridos; la aprueba el
  Viceministro de Comercio. Requisitos Art. 5: formulario de solicitud LPI en duplicado, constancia de
  inscripcion, copia autenticada de factura, datos del importador (razon social, actividad, RUC,
  direccion, locales de venta/depositos, telefono, correo), del producto (marca, origen/procedencia,
  volumen y valor por origen, NCM), del exportador, informe tecnico (ensayo) del pais de origen y copia
  legalizada del certificado de origen.
  Informe tecnico: el usuario lo pide al INTN con nota (generador
  `historial/gen_nota_intn_informe_atenas.py`). FORMATO SIMPLE (pedido del usuario): al Presidente del
  INTN, Ref. solicitud de Informe Tecnico, un parrafo (para LPI Res. 892/2011) y SOLO mercaderia, NCM,
  cantidad y kilo neto del item que pide LPI (+ origen/fabricante/factura en una linea); sin subitems.
- NOTA AL MIC (LPI) = formato del MODELO del usuario (nota Man Pizzo cables 08/07/2026), Times 12,
  para membrete del importador: "Asuncion, <fecha>." / SU EXCELENCIA SEÑOR / MINISTRO DE INDUSTRIA Y
  COMERCIO / E. S. D. / De nuestra consideracion. / UN parrafo: "Tengo el agrado de dirigirme a Ud., con
  la intencion de solicitar por donde corresponda la LICENCIA PREVIA de importacion para la firma
  <IMPORTADOR> para el desaduanamiento de <N> unidades de <mercaderia>, amparado por la factura comercial
  Nro: <factura>, ingresados ante la Administracion de Aduana de <ADUANA>, tramitada mediante la
  Solicitud VUI N° <nro>." (+ citar Res. MIC 892/2011, RUC, NCM, origen, kg neto y FOB dentro del
  mismo parrafo) / saludo / firma SOLO del
  importador. SIN tablas, SIN adjuntos, SIN despachante, SIN "automatica". Generador:
  historial/gen_nota_mic_lpi_acero_atenas.py.
- `AUTOLPIACERO=` lleva el NUMERO DE SOLICITUD VUI de siderurgicos (formato 26VUISOLxxxxxxxX, ej.
  Atenas 597: AUTOLPIACERO=26VUISOL0114245T).
- NOTA AL MIC para LPI de ACERO (documento `AUTOLPIACERO=` en el item; ej. Atenas/Elecon 928379,
  7306.30.90 electroductos): generador `historial/gen_nota_mic_lpi_acero_atenas.py` (DOCX + PDF, 1 hoja):
  destinatario Ministro de Industria y Comercio, Ref. LPI productos de acero NCM, importador + despachante,
  tabla de datos (proveedor, factura, origen, NCM, incoterm, CRT, DU-E, despacho, cant., kg, FOB, acuerdo),
  detalle por subitem (cant., kg neto prorrateado por FOB, FOB), adjuntos y firmas importador/despachante.

## 7. PDFs y fotos

- Fotos de comprobantes -> PDF A4 estilo CamScanner con
  `src/escanear_foto.py` (recorte de 4 esquinas, fondo blanco, alto contraste).
- Nombre del archivo EXACTO como lo pide el usuario (ej. "FACTURA DE
  FOTOCOPIAS.pdf", "FACTURA DE TASA PORTUARIA.pdf"), uno por documento
  ("por separado"), en una carpeta por operacion.
- "Unificar expediente": un solo PDF en el orden indicado, sin las
  liquidaciones si el usuario lo dice.

## 8. Verificacion de provisorios

Comparar contra factura/CO/guia: FOB, flete, seguro, bultos, bruto, neto,
NCM, cantidades, origen, acuerdo, marca, sufijos, documentos a presentar
(AUTODINAVISA, AUTORIZALPIDOMI, CERTIFICADORIGEN) y condicion de pago
("TT in advance" = contado/anticipado; credito solo si hay plazo).

## 9. Historial

- `historial/`: todos los ORDEN CSV entregados (referencia de clasificacion
  por proveedor). `cache/ncm_confirmados.json` incluye cada item y subitem
  entregado con su NCM: buscar ahi primero.
- Descuentos de la factura (ej. Agromilker/Alvorada -225): declarar el FOB bruto de la factura
  en el CSV y el descuento como AJUSTE A DEDUCIR en la caratula (no prorratearlo en el precio).

## Material promocional / accesorios sin valor (Mileto INV2059404, 14/12/2026)
- Material promocional o accesorios que vienen a USD 0 junto con la mercaderia
  principal (logos, carteles, kits de muestras, folletos, cubiertas): NO van como
  item aparte. Se mencionan en la descripcion del subitem principal al que
  acompañan (ej. "SPA ... CON CUBIERTA ... Y MATERIAL PROMOCIONAL LOGO 5 CARTELES
  ...") y su valor va incluido en el de ese item. Sus kilos van dentro del peso.
- Mercaderia PRINCIPAL a USD 0 en factura (ej. spa ENVOY "showroom support"):
  SI estimar valor referencial = MSRP x relacion precio factura/MSRP de modelos
  de la misma factura; explicar en NOTAS (corregido por el usuario 14/12/2026).
- Cubiertas (covers) a USD 0: sin valor, dentro de la descripcion del spa.
- ACTUALIZADO 18/12/2026 (Mileto INV2059404, usuario): MATERIAL PROMOCIONAL (logo, carteles,
  kits de muestras) y FOLLETOS a USD 0 SI se DESGLOSAN como subitems/items propios con valor
  referencial USD 50 POR ARTICULO (linea de factura), cada uno en su NCM (logo espuma 3926.40.00,
  carteles/kits 3926.90.90, folletos 4911.10.90). Spa a USD 0 (Envoy): valor indicado por el
  usuario USD 4.930,00 (no el calculo MSRP).

- 9019.10.00 spas/jacuzzis/swim spa (Mileto Hot Spring/Endless Pools): presupuesto PRODDIVERSOS
  del item -> "EXCLUSIVAMENTE BANHERAS DE HIDROMASAJE" (opciones KITAPP: estimuladores sexuales /
  hidro masajeadora de pies / banheras de hidromasaje / los demas).
- 3926.90.90 subfijo por subitem NA = material: NA01 polietileno, NA02 polipropileno, NA03 PVC,
  NA04 silicona, NA05 acrilicos, NA06 fluorados, NA07 poliamidas, NA08 poliester, NA09
  policarbonato, NA00 ninguna. Mileto: escalones spa NA01 (polimero rigido, resina no confirmada;
  HDPE/PP es lo habitual), carteles y kits de muestras (materiales mixtos/no informados) NA00.
- Mercaderia a USD 0 en factura declarada con valor referencial (spa Envoy, promocionales,
  folletos): agregar al final de la descripcion "MERCADERIA SIN VALOR COMERCIAL" (usuario 18/12/2026).
- 7306.30: KITAPP RECHAZA 7306.30.00.000J ("la posicion arancelaria no es correcta", Atenas/Elecon
  928379, 18/12/2026). El arancel del cache (2022) esta desactualizado en esta partida: usar
  7306.30.90.000X (descripcion "LOS DEMAS"). Electroductos de acero galvanizado -> 7306.30.90.
  ACTUALIZADO 22/12/2026: el usuario pidio armar el despacho SEGUN EL CERTIFICADO DE ORIGEN (Elecon CO
  BR082A18260302208600): electroducto 2 1/2 (COD 19410) 7306.30.90.000X; 1/2 a 2 pulg 7306.90.90.000G
  (ORDEN_NOTAS_ATENAS_ELECON_928379_V2_CO). Si el CO trae otra NCM que la nuestra, preguntar/advertir;
  la LPI acero (Res. 892/2011) queda solo para lo que vaya en 7306.30 / 7306.61.

- FLETE TERRESTRE CON CRT (confirmado 18/12/2026, Olier Solar OL2026.3CDE / Toro OL2026.3CDE-TB):
  se declara el flete y el seguro del CRT (campo 15, gastos a pagar por el destinatario),
  convertidos a la moneda de la factura con la cotizacion del dia. NO se usa la factura de
  flete local (ej. TRINSA 001-004-0000046, parte exenta) cuando hay CRT con flete.
  EXCEPCION confirmada 22/12/2026 (Atenas/Elecon 597): con factura del AGENTE de carga (Aludra
  001-002-0001292, flete Guarulhos-Asuncion 2.725 = exenta 1.993,90 + gravada 731,10) el usuario
  declara la parte EXENTA (1.993,90), no el flete del CRT (2.043,75).
  PERO Nilcos/Ballerina CRT SCL43426 (22/12/2026, Chile, transportista Latino America que emite el
  CRT y la factura 3995 de 1.950 exento + 715 gravado): el usuario confirmo "EL FLETE ESTA BIEN DEL CRT"
  -> USD 2.600 (CRT). Regla: si el CRT trae flete, usar el CRT; la excepcion de Atenas fue con factura
  de un AGENTE/forwarder (Aludra). Ante la duda, preguntar.
- Gastos exentos del agente (despacho/liberacion, etc.) van como AJUSTE A INCLUIR SOLO cuando estan
  en la MISMA factura que el flete. En factura aparte (ej. Aludra 0001293, USD 250) NO se declaran.
- TERPORT VILLETA, dato real 18/12/2026 (Nilcos, despacho 7875J, 1x40 FULL MRSU9470399, factura
  002-011-0018212, cotiz. 6.380): tasas portuarias PORCENTUAL 40 import USD 175,82 + enlace Sofia
  USD 16,50 + PBIP/ISPS USD 24,20 + VGM USD 22,00 = USD 238,52 (IVA incl.) = Gs 1.521.758.
  Fotocopias FJE (Villeta) 001-001-0043011: Gs 58.000 (116 copias x 500).
- PUERTO SEGURO TERRESTRE (Solucion Logistica), dato real 21/12/2026 (Grafica Paraguaya, Papirus
  186-26, camion FCL desde CDE, factura 001-001-0058224): 101-T.P.Import FCL Normal Gs 1.651.003 +
  901-Servicio de Bascula Gs 150.000 = Gs 1.801.003 (IVA 10% incl.).
  Fotocopias AEA (Pto. Seguro Terrestre) 020-001-0025062: Gs 36.000 (72 copias x 500).
- PUERTO SEGURO FLUVIAL (Villeta), dato real 21/12/2026 (Complast, despacho 20282N, 1x40HC
  TGBU7256540, factura 001-001-0092996, cotiz. 6.241,03): tasa import fluvial FCL Gs 1.382.962 +
  manipuleo 137.303 + PBIP 151.033 + bascula/VGM 137.303 + enlace Sofia 102.977 = Gs 1.911.578.
  Mismo dia, Mileto (despacho 20245M, 1x40HC MIEU3535592, PSF 001-001-0092979): tasa import FCL
  Gs 3.003.422 (mayor por valor) + mismos servicios + verificacion visual 171.628 + precinto PSF
  102.977 = Gs 3.806.643. Fotocopias MM (Villeta): Complast Gs 36.000, Mileto Gs 52.000.
- 4810.29.90 subfijo PA (presentacion): PA01 bobinas, PA02 hojas, PA03 tiras, PA00 ninguna.
  Papel/carton "ENRESMADO" (en resmas, hojas con ancho x largo) = PA02 EN HOJAS
  (Grafica Paraguaya / Papirus 186-26, ambos subitems). Luego pide ZA = GRAMAJE en g/m2:
  valor numerico del gramaje de la factura (Vitaplus 295 GRM -> ZA=295).

## Camiones de Chile (Nilcos/Ballerina y otros) - aduana (usuario 22/12/2026)
- El paso de Falcon (Clorinda/Puerto Falcon) esta CERRADO: todos los camiones entran por ENCARNACION
  y hacen el despacho en ENCARNACION (aduana 007). En la solicitud DINAVISA la aduana de ingreso debe ser
  ENCARNACION y el medio de transporte TERRESTRE (no Empedril, no aereo). Si una DINAVISA dice otra aduana,
  avisar para rectificar.

## Nota al INTN (informe tecnico para LPI siderurgicos) - formato firmado por el usuario (Atenas 928379, 22/12/2026)
- Membrete del importador, Arial 11: fecha / Señor / Presidente / INTN / Presente / Ref.: Solicitud de Informe Tecnico – <mercaderia>.
  Parrafo: "<IMPORTADOR>, RUC ..., se dirige respetuosamente a Usted a fin de solicitar la emision del Informe Tecnico
  correspondiente a la siguiente mercaderia, requerido para la Licencia Previa de Importacion de Productos Siderurgicos
  (Resolucion MIC N° 892/2011):" + tabla Mercaderia / NCM / Cantidad / Peso neto (solo el item LPI) + linea
  "Origen – Fabricante – Factura N° ... del ..." + saludo + firma SOLO del importador (sin despachante).
  Generador: historial/gen_nota_intn_informe_atenas_502284.py. Nota MIC: gen_nota_mic_lpi_acero_atenas_502284.py.

## CO parcial (Olier/Linea Brasil LB 3732, 23/12/2026)
- Todo lo que ampara el CO va con acuerdo (MERCOSUR + CERTIFICADORIGEN); las lineas que el CO no ampara
  (ej. repuestos/accesorios) van en items aparte SIN ACUERDO. Confirmado por el usuario.
- Accesorios de muebles: tornillos (73.18) y herrajes de metal (83.02) salen del Cap. 94 (Nota 1 d);
  partes de cuero identificables para el mueble -> 9403.99.

## Amalfi / PARKET INC (marcas MIXSOON y TTVV) - antecedentes DINAVISA (28/12/2026)
- Fabricante en DINAVISA = PARKET INC; marca MIXSOON (facturas MS_PY_GAE_xxx) o TTVV (TV_PY_GAE_xxx).
  Formato: presentacion UNIDAD, aclaracion = contenido (50ML, 30ML, 35G), una linea por producto.
- 26DNVPDN0100342M (19/11/2026, MS_PY_GAE_009): Tinted Moisturizer 3304.99.10 HCNSO-012111-01 vence
  22/09/2031; Soondy Esencia Centella 30ML 3304.99.90 en tramite 25261-2026; Bean Collagen Hydrogel Mask
  35G 3304.99.90 HC-015726-01 vence 30/10/2031.
- 26DNVPDN0106755D (01/12/2026, TV_PY_GAE_002, TTVV): toner HCNSO-010405-01, cleanser 3401.30
  HCNSO-010406-01, daily mask HCNSO-010404-01, cream HCNSO-010403-01 (vencen 14/07/2031); serum
  HC-015828-01, SPF50 HC-015839-01 (vencen 12/11/2031).
- Planilla DINAVISA de Amalfi/mixsoon: usar el formato del usuario PLANILLA_MS_PY_GAE_007_260904.xlsx
  (Hoja1, fila 3: P.A, R.S., VENCIMIENTO, DESCRIPCION, FABRICANTE, MARCA, ACLARACION=1, PRESENTACION=contenido,
  UNIDADES, P. TOTAL, P. NETO, P. BRUTO; una fila por linea de factura; totales =SUM; debajo FOC en negativo y
  total a pagar). R.S. y vencimiento "-" si no hay registro. Generador: historial/gen_planilla_ms_amalfi_gae008.py
  (edita el XML del modelo).
- Registros Amalfi conocidos (28/12/2026): MIXSOON CENTELLA ASIATICA CLEANSING FOAM HCNSO-008599-01 vence
  07/04/2031 (INTN informe MEDI 251/2026). KOOSWALLA TEA TREE ESSENCE (Guangdong Kangwei p/ Guangzhou Kooswalla),
  vencen 20/08/2031: argan oil HCNSO-011166-01, hair mask -011167-01, shampoo -011168-01, conditioner -011169-01,
  purifying shampoo -011170-01. En tramite: 25261-2026 MIXSOON SOONDY esencia centella; 22847-2026 DR.ALTHEA
  green tea fresh sunscreen.
- Licencia previa MIC (cosmeticos tensoactivos 3401.30 de Amalfi): DINAVISA FOR-DGV-040 "Solicitud de dictamen
  para licencia previa MIC" (modelo del usuario, datos importador/factura/fecha + tabla nombre comercial/registro).
  Generador historial/gen_dictamen_mic_parket_gae008.py. Adjuntos: registro, INTN, habilitacion, libre venta,
  responsables, BPF, MADES/licencia ambiental.
- Planilla Amalfi/mixsoon: formato vigente = PLANILLA1.xlsx del usuario (28/12/2026), reemplaza al de GAE_007:
  B NCM | C DESCRIPCION (de factura) | D R.S | E VENCIMIENTO | F NOMBRE (nombre del registro) | G FABRICANTE |
  H MARCA | I UNID | J P. TOTAL | K P. NETO | L P. BRUTO; encabezado fila 4; totales =SUM, FOC negativo y total.
  Generador historial/gen_planilla1_ms_amalfi_gae008.py.
- NCM y registros MIXSOON segun PLANILLA1 del usuario (mandan): Eye Patch 3304.99.90 en tramite 24120-2026;
  Bean Cleansing Oil 3304.99.90 (NO 3401.30, no lleva licencia previa MIC) HCNSO-008600-01 07/04/2031;
  Bean Essence 3304.99.90 HCNSO-008601-01 07/04/2031; Glacier HA Serum 3304.99.10 HCNSO-008604-01 07/04/2031;
  Soybean Milk Serum 3304.99.90 HC-015109-01 16/06/2031; Bean Sun Serum 50ML 3304.99.90 HC-014934-01 17/04/2031;
  Centella Cleansing Foam 3401.30 HCNSO-008599-01 07/04/2031 (unico en el dictamen MIC). Sin registro: Bean Cream, Centella Toner.
- Antecedente 26DNVPDN0108292B (autorizada 09/12/2026, MS_PY_GAE_010_261022B, aerop. Pettirossi, guia GGLL9887):
  MIXSOON COLLAGEN GLASS SKIN MASK / MASCARILLA DE COLAGENO PARA PIEL DE CRISTAL 80ML, 3304.99.90,
  HCNSO-013365-01 vence 01/12/2031. En Documentos de la VUI cada registro va como NOTA con su numero.
- Antecedente DR.ALTHEA 26DNVPDN0107197E (autorizada 10/12/2026, GAE007, fabricante THE PURE LAB CO., LTD, marca
  DR. ALTHEA, guia GGLL10801): 345 Relief Serum 30ML 3304.99.10 HC-015727-01 vence 31/10/2031; 345 Relief Cream
  Mist 100ML 3304.99.10 HC-015091-01 09/06/2031; Pure Grinding Cleansing Balm 50ML 3401.30 HCNSO-008605-01
  07/04/2031; Pore Refresh Grinding Cleansing Balm 50ML 3401.30 HCNSO-008602-01 07/04/2031; 147 Barrier Cream
  50ML 3304.99.10 HCNSO-008598-01 07/04/2031; PDRN Reju 5000 Cream 20G 3304.99.10 HCNSO-008782-01 17/04/2031;
  Green Tea Fresh Sunscreen 45ML 3304.99.90 HC-015740-01 05/11/2031 (ya no en tramite 22847-2026).
  345 Relief Cream 50ML (GAE008) NO esta en estos registros.
- Olier / PAULA E OLIVEIRA MOVEIS (Tocantins MG): sillas/banquetas madera tapizadas 9401.61.00.000V MERCOSUR,
  1 item con subitems; factura 108232 (archivo LNP-458-26), FCA, reales; CRT TRIN con flete/seguro USD -> a reales.
  Marca = PAULA OLIVEIRA (proveedor). Generador historial/gen_olier_paula_oliveira_108232.py (args: factura PL USD BRL).
- JCDecaux: el flete puede venir en FACTURA APARTE de JCDecaux France (ej. 9010039452 del 16/12/2026,
  "Transport costs", EUR 1.400 = PYG 10.047.448 al cambio de la factura 7.176,7484, ref. a la factura de
  mercaderia 9000150062). Esa factura MANDA sobre la guia: FLETE = su total en PYG; FOB = total de la
  factura de mercaderia (CPT); seguro 1 % FOB. Provisorio 260000000612 asi (29/12/2026).
- BL de EFECTOS PERSONALES / mudanza (antecedente usuario 30/12/2026, TCNU8687809 40HC, 295 packages):
  descripcion "<N> PACKAGES / PERSONAL EFFECTS / (EFECTOS PERSONALES) / HS-CODE: 99050000". Usar HS 9905.00
  (no 9403, que es muebles), el mismo en el campo HS y en el texto.
- EFECTOS PERSONALES USADOS (inmigrante, equipaje no acompanado) - antecedente expediente DNIT 26000162456X
  (Empedril, 2026, TCNU8687809, 295 bultos 7.800 kg):
  NO se hace despacho con ORDEN/NCM, se tramita
  ENTREGA POR EXPEDIENTE (EQNAC). Pasos: 1) nota a la Administracion de Aduana (mesa de entrada) firmada por
  el importador casual + despachante pidiendo "ENTREGA DE EFECTOS PERSONALES Y DEL HOGAR USADOS" con bultos,
  kg brutos, consignatario, pasaporte, carnet de admision (temporaria/permanente), registro de entrada y BL;
  2) Registro/Resguardo informan; 3) DGFA -> Planeamiento Operativo (D.P.O.) controla documentos;
  4) Orden de servicio DFA -> verificacion fisica (informe C.V.A./I.V.E.P.); 5) resolucion autoriza entrega
  (Art. 225 Ley 2422/04, Art. 291 Dto 4672/05 - equipaje no acompanado, Res. DNA 570/10, Circ. DNA 18/14,
  Ley 7143/23). Adjuntos: cedula paraguaya autenticada o pasaporte, carnet de admision de Migraciones,
  conocimiento maritimo, constancia de inscripcion como IMPORTADOR OCASIONAL (DNIT), compromiso de
  devolucion de contenedor ante la agencia maritima. BL: "PERSONAL EFFECTS (EFECTOS PERSONALES) HS 99050000".
- PUERTO SEGURO FLUVIAL, dato real 30/12/2026 (Nilcos/Eazzz HK26350, despacho 20837T, 1x40HC MSDU6637064,
  cotiz. 6.293,65): factura 001-001-0094038 = tasa import fluvial FCL 830.762 + manipuleo 138.460 + PBIP 152.306
  + bascula 138.460 + enlace Sofia 103.845 = Gs 1.363.833 IVA incl. Fotocopias (MM, Pto. Seguro) Gs 36.000.
