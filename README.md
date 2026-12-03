# ¿Fue el bono demográfico la gran variable del milagro chino?

Entre 1980 y 2015 la proporción de chinos en edad de trabajar subió como en pocos países de la historia, al mismo tiempo que el producto por habitante crecía a tasas inéditas. La literatura no se pone de acuerdo sobre cuánto de ese crecimiento se debe a la demografía: las estimaciones van de un tercio o más a casi nada, según el método.

Este repositorio estima qué parte del crecimiento por habitante de China se debe al cambio en su estructura de edades, con una identificación que no dependa de suponer la respuesta, y lleva el resultado a una pregunta para América Latina: cuánto del bono de Colombia se convirtió en crecimiento.

**Estado:** en construcción. Es el código de un documento de trabajo en preparación; todavía no hay resultados.

## La pregunta y por qué sigue abierta

| Trabajo | Método | Qué encuentra |
| --- | --- | --- |
| Bloom y Williamson (1998), *World Bank Economic Review* | Regresión de crecimiento entre países, 1965-1990 | La transición demográfica explica entre un tercio y la mitad del crecimiento del Este de Asia |
| Cai y Lu (2016), *Asia & the Pacific Policy Studies* | Contabilidad con función de producción | El bono aporta cerca de una cuarta parte del crecimiento de China en tres décadas |
| Ashraf, Weil y Wilde (2013), *Population and Development Review* | Simulación calibrada con estimaciones micro | Efectos mucho menores que los de las regresiones entre países |
| Meng (2023), IZA DP 16207 | Descomposición de la oferta de trabajo | La caída de la participación laboral compensó casi todo el aumento de la población en edad de trabajar |
| Zélity (2025), *Macroeconomic Dynamics* | Generaciones traslapadas, 101 países | La estructura de edades explica en promedio 9,5 % del crecimiento durante el bono |
| Hendy (2025), Reserve Bank of Australia | Panel de provincias con estructura de edades predicha | Usa el instrumento para el envejecimiento desde 1990, no para el bono, y no ajusta la migración |

Nadie ha estimado el bono chino del periodo 1982-2010 con un instrumento demográfico por provincia que resuelva la migración interna.

## Cómo se va a responder

1. **Contabilidad.** El producto por persona se separa en producto por trabajador, participación laboral y peso de la población de 15 a 64 años. Da el techo de lo que el bono pudo aportar, para China y Colombia.
2. **Panel de países.** Crecimiento sobre el cambio en el peso de la edad de trabajar, instrumentado con los nacimientos de 15 a 20 años antes, con interacciones que muestren qué condiciones convierten el bono en crecimiento.
3. **Provincias de China.** La población en edad de trabajar de 1990, 2000 y 2010 se predice con las cohortes del censo de 1982, envejecidas con la supervivencia nacional. En 1982 el hukou todavía frenaba casi toda la migración interna, así que el predictor no contiene a los migrantes que el crecimiento atrajo después.
4. **Reconciliación.** Se añaden uno por uno los canales (participación, educación, migración) para explicar la distancia entre las estimaciones de la literatura.
5. **Contrafactual.** China con la trayectoria demográfica de Colombia y Colombia con la de China.

El plan de análisis de la capa provincial se registra con fecha en este repositorio antes de estimarla.

## Datos

Todos gratuitos; el detalle, las licencias y lo que no se redistribuye están en [DATA.md](DATA.md).

- Naciones Unidas, World Population Prospects 2024: estructura de edades por país.
- Penn World Table 11.0: producto, capital, empleo y capital humano por país.
- IPUMS Internacional: muestras de los censos de China de 1982, 1990 y 2000 (los microdatos no se publican aquí).
- Oficina Nacional de Estadística de China: tabulados censales por provincia y anuarios con el PIB provincial.
- Luces nocturnas, como medida de actividad independiente de las cifras oficiales.

## Lo que este proyecto no hace

- **No evalúa la política de hijo único.** Mide el efecto de la estructura de edades, venga de donde venga.
- **No mide el segundo bono** (el ahorro para la vejez), salvo como canal en el panel de países.
- **No pronostica el envejecimiento.** Mira hacia atrás, 1982-2010.
- **No construye una serie alternativa del PIB chino.** Usa las cifras oficiales y las contrasta con luces nocturnas.
- **No recomienda políticas para Colombia.** El contrafactual mide magnitudes.
- **No cubre Hong Kong, Macao ni Taiwán**, que no están en los censos continentales.

## Referencias

- Ashraf, Q., Weil, D. y Wilde, J. (2013). The Effect of Fertility Reduction on Economic Growth. *Population and Development Review*, 39(1), 97-130.
- Bloom, D. y Williamson, J. (1998). Demographic Transitions and Economic Miracles in Emerging Asia. *World Bank Economic Review*, 12(3), 419-455.
- Cai, F. y Lu, Y. (2016). Take-off, Persistence and Sustainability: The Demographic Factor in Chinese Growth. *Asia & the Pacific Policy Studies*, 3(2), 203-225.
- Hendy, P. (2025). Ageing and Economic Growth in China. Reserve Bank of Australia, Research Discussion Paper 2025-08.
- Meng, X. (2023). China's 40 Years Demographic Dividend and Labor Supply: The Quantity Myth. IZA Discussion Paper 16207.
- Zélity, B. (2025). Estimating the growth effect of the demographic dividend. *Macroeconomic Dynamics*, 29.
