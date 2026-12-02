# ASD

Este repo contiene **Maestro Clasificador**: un pipeline para clasificar
arancelariamente (NCM/MERCOSUR) facturas de exportación y generar los
archivos ORDEN+NOTAS para despachos aduaneros en Paraguay.

Todo el código, datos de referencia y la documentación completa del flujo
están en `maestro_clasificador/`. **Antes de hacer cualquier otra cosa, leer
`maestro_clasificador/README.md` y `maestro_clasificador/REGLAS_APRENDIDAS.md`** — ahí está la arquitectura, el flujo de
uso paso a paso y las reglas de negocio ya confirmadas (no volver a
preguntarlas).

## Correcciones del usuario (NO repetir errores)

- Todas las correcciones acumuladas (sufijos, tasas, codigos de pais,
  planillas, PDFs, DINAVISA, MP) estan en `maestro_clasificador/REGLAS_APRENDIDAS.md`.
  Son obligatorias. Cada nueva aclaracion del usuario se agrega ahi y se
  commitea; los identificadores nuevos van a `cache/identificadores_aprendidos.json`.

- CSV **y hoja ORDEN del XLSX**: **sin fila de titulos/encabezado**, sin BOM
  y sin comillas. Celdas del XLSX como texto
  (la descripcion va `... EN 16 UNIDAD DETALLADO EN SUBITEM`, sin ").
- Peso bruto/neto: **estimar** por item prorrateando los totales de la
  factura (ver README). No dejar en blanco.
- Importaciones de MATERIA PRIMA de un programa de produccion (ej. Dulce Hogar): tipo de item **M** (no N) en la columna A (`procesar_factura(..., tipo_item="M")`).
- Items: UNO POR NCM (no separar por factura ni por certificado de origen);
  la autorizacion DINAVISA va agrupada por partida. Si hay varios certificados
  o facturas, van juntos en el item: CERTIFICADORIGEN=A / B / C.
- Si llegan facturas comerciales, mandan sobre el despacho provisorio
  (origen por linea, incoterm, fecha).

- **Antes de entregar cualquier CSV**, correr
  `python3 maestro_clasificador/src/validar_csv.py salidas/<archivo>.csv`
  y revisar el archivo completo. No entregar si da errores.

## Regla clave de esta sesión

Si el usuario sube una **factura de exportación** (PDF), un **certificado de
origen MERCOSUR**, u otro documento de despacho — no tratarlo como un PDF
genérico ni preguntar "¿qué querés que haga con esto?". Asumir que el pedido
implícito es correr el flujo de `maestro_clasificador`:

1. Extraer las líneas de la factura (código NCM si ya viene, descripción,
   cantidad, unidad, FOB, país de origen, marca).
2. Antes de investigar de cero, revisar `cache/ncm_confirmados.json` vía
   `registro_ncm.buscar_ncm_confirmado` — puede que el producto ya se haya
   clasificado en una sesión anterior.
3. Si no hay NCM confirmado ni viene en la factura, investigar el producto
   (identidad real del proveedor/comprador, actividad económica, web) antes
   de asumir una partida — y marcar la confianza como MEDIA/BAJA si no hay
   certeza, nunca forzar un código sin fundamento.
4. Si llega también un **Certificado de Origen MERCOSUR** u otro documento
   de la misma operación, ese documento manda sobre cualquier suposición
   previa — reclasificar y actualizar `registro_ncm` si corresponde.
5. Procesar con `procesar_factura.procesar_factura(...)` y generar el XLSX
   con `generar_salida.generar_orden_notas(...)` en `salidas/`, y entregar
   el archivo al usuario.

Los archivos de referencia (`data/`) se indexan una sola vez y quedan en
`cache/` — no volver a parsear el Arancel/Notas Explicativas si el cache ya
existe.
