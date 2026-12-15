# Estado de validación del paquete Streamlit

- Se comprobó que el CSV de generación contiene exactamente los UBIGEO `050101`–`050116` para Huamanga en 2024.
- Se comprobó que el CSV de composición contiene exactamente los mismos 16 UBIGEO para Huamanga en 2024.
- La aplicación vuelve a validar el conjunto exacto al arrancar; si no coincide, se detiene y muestra los códigos faltantes/adicionales.
- La sintaxis de `app.py` se verifica con `python -m py_compile app.py`.
- Los archivos originales de datos se incluyen sin reescritura.

La validación local no equivale a una prueba de despliegue en la cuenta del usuario. Streamlit Cloud debe instalar las dependencias y ejecutar la aplicación después de subir el repositorio.

- Se incorporó la selección anual de pronóstico por distrito, con comparación retrospectiva entre persistencia y tendencia lineal robusta.
- Se incorporó diagnóstico, pronóstico y control para el simulador presupuestario, manteniendo explícitos los supuestos editables y la ausencia de una serie oficial de presupuesto.
- La compilación sintáctica de `app.py` y las pruebas del contrato territorial deben ejecutarse en el entorno de despliegue; no se declara una prueba de despliegue en Streamlit Cloud.
