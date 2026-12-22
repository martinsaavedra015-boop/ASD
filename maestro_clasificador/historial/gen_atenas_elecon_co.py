# Atenas/Elecon 928379: agrega CO MERCOSUR BR082A18260302208600 a las notas (filas sin cambio)
import sys,os,csv,openpyxl
R="/home/user/ASD/maestro_clasificador"; sys.path.insert(0,R+"/src")
from generar_salida import generar_orden_notas, generar_csv
base=R+"/historial/ORDEN_NOTAS_ATENAS_ELECON_928379"
filas=[dict(zip("ABCDEFGHIJKLMNO",r)) for r in csv.reader(open(base+".csv"),delimiter=";")]
notas=[r[1] for r in openpyxl.load_workbook(base+".xlsx").worksheets[1].iter_rows(min_row=2,values_only=True) if r[1]]
notas=[n for n in notas if not n.startswith("ACUERDO MERCOSUR")]
notas.insert(3,"ACUERDO MERCOSUR: CERTIFICADO DE ORIGEN DIGITAL BR082A18260302208600 (FECOMERCIO PR, 27/11/2026, factura 928379, 25 lineas = todas las de la factura, norma de origen A). Documento en los 4 items: CERTIFICADORIGEN=BR082A18260302208600. El CO pone 7306.90.90 en 6 lineas de electroductos y 7306.30.90 en la de 2 1/2 (igual que la factura); en el despacho van todos en 7306.30.90.000X. Importador en el CO: Avda. Madame Lynch 627 c/ Antolin Irala, Asuncion.")
os.chdir(R+"/salidas")
generar_orden_notas(filas,notas,"ORDEN_NOTAS_ATENAS_ELECON_928379.xlsx")
generar_csv(filas,"ORDEN_NOTAS_ATENAS_ELECON_928379.csv")
