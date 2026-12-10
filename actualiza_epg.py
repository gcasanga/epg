import xml.etree.ElementTree as ET
from datetime import datetime, timedelta, timezone
import os
import sys

# Directorio de trabajo
os.chdir(os.path.dirname(os.path.abspath(__file__)))

def actualizar():
    output = 'dummy.xml'
    source = output if os.path.exists(output) else 'tu_archivo.xml'

    if not os.path.exists(source):
        print(f"Error: No se encuentra el archivo XML origen ({source})", file=sys.stderr)
        sys.exit(1)

    tree = ET.parse(source)
    root = tree.getroot()

    # Fechas (35 días de margen para cubrir meses de 31 días sin huecos)
    current_date = datetime.now(timezone.utc)
    formatted_start = current_date.strftime("%Y%m%d%H%M%S %z")
    future_date = current_date + timedelta(days=35)
    formatted_stop = future_date.strftime("%Y%m%d%H%M%S %z")

    # Actualizar programa
    for program in root.iter('programme'):
        program.set('start', formatted_start)
        program.set('stop', formatted_stop)

    # Guardar directamente como dummy.xml
    tree.write(output, encoding='utf-8', xml_declaration=True)
    print(f"Generado {output} exitosamente ({formatted_start} -> {formatted_stop}).")

if __name__ == "__main__":
    actualizar()
