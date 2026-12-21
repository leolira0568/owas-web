"""Prepara el modelo FATLS (Akhavanfar et al., 2023) que descarga OWAS Web y lo empaqueta en un ZIP.

Parte de P2_APP1_IK.osim y P2_APP1_SO.osim (https://simtk.org/projects/handloadinterac). La cinemática, las masas y
los músculos no cambian: los archivos pasan al formato de OpenSim 4, se hacen visibles los músculos y la geometría, que
el original oculta en parte, y se añade el aviso de la licencia. El ZIP lleva solo la geometría que usa el modelo.

- FATLS_OWAS_movimiento.osim: con las vértebras acopladas, para cargar el .mot y para Inverse Kinematics.
- FATLS_OWAS_fuerzas.osim: sin esas restricciones, para Static Optimization y Joint Reaction.

Uso: python modelo_fatls.py <carpeta con los .osim> <Geometry del modelo> <Geometry de OpenSim> ModeloFATLS_OWAS.zip
"""
import pathlib
import sys
import tempfile
import xml.etree.ElementTree as ET
import zipfile

import opensim as osim

LICENCIA = pathlib.Path(__file__).resolve().parent.parent / 'vendor/opensim/LICENSE-fatls'
ARCHIVOS = {'P2_APP1_IK.osim': 'FATLS_OWAS_movimiento', 'P2_APP1_SO.osim': 'FATLS_OWAS_fuerzas'}
LEAME = """Modelo FATLS para OWAS Web

Modelo de columna toracolumbar completamente articulada, de Akhavanfar, Mir-Orefice, Uchida y Graham (2023),
con 552 músculos en el tronco, el cuello y los hombros. Las piernas y los antebrazos no tienen músculos.
Está escalado a un participante de su estudio (80,6 kg): escálelo a cada persona antes de calcular fuerzas.

FATLS_OWAS_movimiento.osim   vértebras acopladas: para ver el .mot de OWAS Web e Inverse Kinematics
FATLS_OWAS_fuerzas.osim      sin esas restricciones: para Static Optimization y Joint Reaction

1. Descomprima el ZIP y deje la carpeta Geometry junto a los .osim.
2. En OpenSim: File > Open Model con FATLS_OWAS_movimiento.osim.
3. File > Load Motion con el .mot descargado de OWAS Web.

Cambios respecto al original: formato de OpenSim 4 y músculos y geometría visibles. La cinemática, las masas y los
músculos son los mismos. Original: https://simtk.org/projects/handloadinterac

Cite: Akhavanfar, M., Mir-Orefice, A., Uchida, T. K., & Graham, R. B. (2024). An enhanced spine model validated for
simulating dynamic lifting tasks in OpenSim. Annals of Biomedical Engineering, 52, 259-269.
https://doi.org/10.1007/s10439-023-03368-x
"""


def main():
    origen, *carpetas, salida = map(pathlib.Path, sys.argv[1:])
    osim.Logger.setLevelString('error')
    aviso = '<!-- ' + LICENCIA.read_text(encoding='utf-8').replace('--', '-') + '-->\n'
    mallas = set()
    with zipfile.ZipFile(salida, 'w', zipfile.ZIP_DEFLATED, compresslevel=9) as z, tempfile.TemporaryDirectory() as tmp:
        for archivo, nombre in ARCHIVOS.items():
            modelo = osim.Model(str(origen / archivo))
            modelo.initSystem()
            modelo.setName(nombre)
            ruta = pathlib.Path(tmp) / f'{nombre}.osim'
            modelo.printToXML(str(ruta))
            raiz = ET.parse(ruta).getroot()
            visibles = 0
            for etiqueta in ('Mesh', 'GeometryPath'):
                for e in raiz.iter(etiqueta):
                    v = e.find('Appearance/visible')
                    if v is not None and v.text.strip() == 'false':
                        v.text = 'true'
                        visibles += 1
            mallas |= {e.text.strip() for e in raiz.iter('mesh_file') if e.text and e.text.strip()}
            texto = ET.tostring(raiz, encoding='unicode')
            z.writestr(f'ModeloFATLS/{nombre}.osim', '<?xml version="1.0" encoding="UTF-8" ?>\n' + aviso + texto)
            print(f'{nombre}: {visibles} elementos pasan a ser visibles')
        for m in sorted(mallas):
            ruta = next((c / m for c in carpetas if (c / m).exists()), None)
            if ruta is None:
                raise SystemExit(f'No se encontró la geometría {m}')
            z.write(ruta, f'ModeloFATLS/Geometry/{m}')
        z.write(LICENCIA, 'ModeloFATLS/LICENSE.txt')
        z.writestr('ModeloFATLS/LEAME.txt', LEAME.replace('\n', '\r\n').encode('utf-8-sig'))
    print(f'{salida}: {len(mallas)} mallas, {salida.stat().st_size / 1e6:.1f} MB')


if __name__ == '__main__':
    main()
