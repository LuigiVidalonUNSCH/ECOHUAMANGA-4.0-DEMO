# Fuentes y diccionario de datos

## Descargas incluidas

| Archivo | Contenido | Periodo indicado por el nombre |
|---|---|---|
| `generacion_residuos_2014_2024.csv` | Población y generación municipal por UBIGEO | 2014–2024 |
| `composicion_residuos_2019_2024.csv` | Composición de residuos por categorías | 2019–2024 |

Los nombres y periodos anteriores describen los archivos incluidos; no sustituyen la ficha bibliográfica de la entidad que los emitió.

## Campos principales

- `UBIGEO`: identificador territorial; se conserva como texto de seis dígitos.
- `DEPARTAMENTO`, `PROVINCIA`, `DISTRITO`: etiquetas territoriales incluidas en el archivo.
- `PERIODO`: año del registro.
- `POB_TOTAL`: población total registrada.
- `QRESIDUOS_MUN`: generación municipal registrada en el archivo de generación.
- `QRESIDUOS_DOM`: cantidad de residuos domiciliarios usada como denominador del perfil de composición.
- `QRESIDUOS_ALIMENTOS`, `QRESIDUOS_MALEZA`, `QRESIDUOS_OTROS_ORGANICOS`: categorías sumadas para el perfil orgánico.
- Las columnas de papel, cartón, vidrio, plásticos, tetrabrik y metales enumeradas en `app.py` componen el perfil reciclable.

## Nota de transparencia

La aplicación ofrece los archivos CSV originales descargables y un archivo derivado de indicadores de los 16 UBIGEO. Los potenciales y el índice son cálculos de la aplicación, no columnas originales de los CSV.
