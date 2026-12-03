"""Genera la planilla DINAVISA corta editando el XML del modelo del usuario
(plantillas/PLANILLA_DINAVISA_CORTA_MILENA.xlsx), sin openpyxl ni LibreOffice:
los xlsx regrabados por esas herramientas hicieron cerrar el Excel del usuario.

filas: lista de dict con ncm, rs, venc_serial (46405 = 18/01/2027), desc, desc2,
fabricante, pais, aclaracion, cajas, unidades, neto, bruto, fob.
"""
import re
import zipfile
from xml.sax.saxutils import escape

HEAD = ["NCM", "RS", "VENCIMIENTO", "DESCRIPCION", "FABRICANTE", "PAIS", "ACLARACION",
        "CANT CAJAS", "UNIDADES", "PESO NETO", "PESO BRUTO", "FOB"]
HEAD_COLS = "BCDEGHIJKLMN"


def _num(x):
    return repr(round(float(x), 2)).rstrip("0").rstrip(".") if isinstance(x, float) else str(x)


def generar(modelo, salida, filas):
    zin = zipfile.ZipFile(modelo)
    sst, idx = [], {}

    def s(t):
        if t not in idx:
            idx[t] = len(sst)
            sst.append(t)
        return idx[t]

    def cs(ref, t):
        return f'<c r="{ref}" t="s"><v>{s(t)}</v></c>'

    def cn(ref, v, style=""):
        return f'<c r="{ref}"{style}><v>{_num(v)}</v></c>'

    rows = ['<row r="4" spans="2:14" x14ac:dyDescent="0.25">' +
            "".join(cs(f"{c}4", h) for c, h in zip(HEAD_COLS, HEAD)) + "</row>"]
    for i, f in enumerate(filas):
        r = 5 + i
        rows.append(
            f'<row r="{r}" spans="2:14" x14ac:dyDescent="0.25">'
            + cs(f"B{r}", f["ncm"]) + cs(f"C{r}", f["rs"])
            + cn(f"D{r}", f.get("venc_serial", 46405), ' s="1"')
            + cs(f"E{r}", f["desc"]) + cs(f"F{r}", f["desc2"]) + cs(f"G{r}", f["fabricante"])
            + cn(f"H{r}", f["pais"]) + cs(f"I{r}", f["aclaracion"])
            + cn(f"J{r}", f["cajas"]) + cn(f"K{r}", f["unidades"])
            + cn(f"L{r}", f["neto"]) + cn(f"M{r}", f["bruto"]) + cn(f"N{r}", f["fob"])
            + "</row>")
    t = 5 + len(filas)
    tot = {"J": sum(f["cajas"] for f in filas), "K": sum(f["unidades"] for f in filas),
           "L": round(sum(f["neto"] for f in filas), 2), "M": round(sum(f["bruto"] for f in filas), 2),
           "N": round(sum(f["fob"] for f in filas), 2)}
    rows.append(f'<row r="{t}" spans="2:14" x14ac:dyDescent="0.25">' + "".join(
        f'<c r="{c}{t}"><f>SUM({c}5:{c}{t-1})</f><v>{_num(v)}</v></c>' for c, v in tot.items()) + "</row>")

    sheet = zin.read("xl/worksheets/sheet1.xml").decode("utf-8")
    sheet = re.sub(r"<sheetData>.*</sheetData>", "<sheetData>" + "".join(rows) + "</sheetData>", sheet, flags=re.S)
    sheet = re.sub(r'<dimension ref="[^"]*"/>', f'<dimension ref="B4:N{t}"/>', sheet)
    sheet = re.sub(r'<selection activeCell="[^"]*" sqref="[^"]*"/>', '<selection activeCell="B5" sqref="B5"/>', sheet)
    count = sum(len(re.findall(r't="s"', x)) for x in rows)
    sst_xml = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n'
               f'<sst xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main" count="{count}" '
               f'uniqueCount="{len(sst)}">' + "".join(f"<si><t>{escape(x)}</t></si>" for x in sst) + "</sst>")
    calc = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n'
            '<calcChain xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main">'
            + "".join(f'<c r="{c}{t}" i="1"/>' for c in "JKLMN") + "</calcChain>")
    with zipfile.ZipFile(salida, "w", zipfile.ZIP_DEFLATED) as zout:
        for item in zin.infolist():
            data = zin.read(item.filename)
            if item.filename == "xl/worksheets/sheet1.xml":
                data = sheet.encode("utf-8")
            elif item.filename == "xl/sharedStrings.xml":
                data = sst_xml.encode("utf-8")
            elif item.filename == "xl/calcChain.xml":
                data = calc.encode("utf-8")
            zout.writestr(item, data)
    return tot
