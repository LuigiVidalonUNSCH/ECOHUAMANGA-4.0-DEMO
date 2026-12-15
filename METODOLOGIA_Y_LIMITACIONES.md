# Metodología y limitaciones — ECOHUAMANGA 4.0 Demo

## Archivos de entrada

- `data/generacion_residuos_2014_2024.csv`: registros históricos de población y generación municipal.
- `data/composicion_residuos_2019_2024.csv`: registros históricos de composición por categorías de material.

Los archivos se conservan byte por byte. Se leen con separador `;` y codificación `cp1252`, según su formato de origen.

## Cobertura territorial

La aplicación filtra departamento AYACUCHO, provincia HUAMANGA y valida exactamente el conjunto aprobado de 16 UBIGEO: `050101` a `050116`. La comprobación es por igualdad de conjunto, además de unicidad; no se acepta simplemente cualquier conjunto de 16 códigos.

## Indicadores

- Generación: `QRESIDUOS_MUN` en el último periodo disponible del CSV de generación.
- Población: `POB_TOTAL` del mismo periodo.
- Perfil orgánico: suma de `QRESIDUOS_ALIMENTOS`, `QRESIDUOS_MALEZA` y `QRESIDUOS_OTROS_ORGANICOS` entre 2019 y 2023, dividida entre la suma de `QRESIDUOS_DOM`.
- Perfil reciclable: suma de las categorías de papel, cartón, vidrio, plásticos, tetrabrik y metales definidas en `app.py`, entre 2019 y 2023, dividida entre la suma de `QRESIDUOS_DOM`.
- Potenciales estimados: perfil histórico multiplicado por la generación municipal del último año disponible.
- Índice descriptivo: 60% participación en generación + 20% participación poblacional + 20% participación en potencial combinado estimado.

## Simulador

La asignación es demostrativa y priorizada por el índice, con un tope porcentual de presupuesto por distrito y una capacidad modelada. La capacidad usa como supuestos 20% del potencial orgánico y 15% del potencial reciclable. Los costos por tonelada y la proporción objetivo orgánica son parámetros introducidos por el usuario. No son tarifas oficiales ni tasas de captura observadas.

## Límites

No es un sistema municipal de producción, no se conecta a Supabase, no autentica usuarios, no gestiona reportes ciudadanos, no ofrece rutas reales ni constituye autorización de gasto. El índice no es una clasificación oficial de vulnerabilidad o urgencia. Los potenciales no son pesajes directos del año de referencia.

## Procedencia documental

El paquete no inventa URLs, editor, fecha de publicación ni identificadores de fuentes que no estén incorporados en los archivos disponibles. Para la exposición, se entregan los CSV originales y los datos derivados para permitir inspección y reproducibilidad. La ficha bibliográfica externa debe completarse con el documento de origen oficial si el docente exige una cita formal.


## Predicción anual por distrito (actualización)

La página **Predicción de residuos** permite seleccionar un distrito y un año posterior al último periodo observado. Con los CSV incluidos, el histórico de generación disponible es 2014–2024.

1. **Diagnóstico:** presenta la serie histórica distrital, el último valor observado, la pendiente lineal y observaciones extremas que requieren revisión.
2. **Pronóstico:** compara persistencia (último valor observado) y tendencia lineal robusta mediante validación cronológica de un año adelante para 2022, 2023 y 2024. Selecciona el método con menor error absoluto medio agregado. La tendencia alternativa también se muestra para que el usuario entienda la dirección sugerida por el histórico.
3. **Control del pronóstico:** permite simular una reducción porcentual de la generación mediante prevención y segregación. Es un escenario hipotético, no una reducción observada.

Las observaciones extremas se mantienen en el gráfico y en los archivos originales. La regla de revisión marca valores inferiores al 20% o superiores al 500% de la mediana de los demás años del mismo distrito. Se excluyen únicamente del ajuste lineal, no se borran de los datos. Los intervalos se presentan como orientativos y se amplían con el horizonte; no son intervalos de confianza calibrados.

## Pronóstico y control presupuestario (actualización)

El simulador se organiza en tres partes:

- **Diagnóstico:** el usuario introduce el presupuesto anual disponible, costos unitarios hipotéticos y meta de valorización. El sistema calcula una necesidad de referencia y una brecha estimada.
- **Pronóstico:** suma las proyecciones distritales del año elegido y aplica tasas anuales supuestas de crecimiento del presupuesto e inflación de costos.
- **Control:** compara el escenario base con otro que incorpora prevención de residuos, una tasa de crecimiento presupuestario distinta y una meta de valorización diferente.

No hay en los archivos entregados una serie histórica oficial de presupuesto municipal, costos reales por tonelada, capacidad instalada, flota, planillas ni infraestructura. Por ello, el simulador no afirma conocer el presupuesto requerido oficial ni puede advertir un colapso operativo. Sus alertas se limitan a brechas matemáticas bajo los supuestos ingresados por el usuario.
