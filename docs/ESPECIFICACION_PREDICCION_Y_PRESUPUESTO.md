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
