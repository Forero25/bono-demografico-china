# Datos

Ninguna base cruda entra a este repositorio. Las descargas corren en GitHub Actions o en local, y aquí solo quedan el código y las tablas agregadas que produce.

| Fuente | Qué aporta | Licencia o condiciones | ¿Se publica aquí? |
| --- | --- | --- | --- |
| [Naciones Unidas, World Population Prospects 2024](https://population.un.org/wpp/) | Población por edad simple y país desde 1950 | Uso libre con cita | Solo tablas derivadas |
| [Penn World Table 11.0](https://www.rug.nl/ggdc/productivity/pwt/) | PIB, capital, empleo y capital humano por país, 1950-2023 | Uso libre con la cita que pide el Groningen Growth and Development Centre | Solo tablas derivadas |
| [IPUMS Internacional](https://international.ipums.org/) | Muestras de los censos de China de 1982, 1990 y 2000 | Registro gratuito; prohíbe redistribuir los microdatos | No. Solo agregados por provincia y año |
| Oficina Nacional de Estadística de China (NBS) | Tabulados censales por provincia y edad (1990-2020); anuarios con el PIB provincial | Publicación oficial | Solo tablas derivadas |
| Luces nocturnas (DMSP 1992-2013, VIIRS desde 2012) | Actividad independiente de las cifras oficiales | Datos abiertos | Solo agregados por provincia |

## Problemas conocidos

- **Fronteras.** Chongqing se separó de Sichuan en 1997 y Hainan de Guangdong en 1988; se unen para tener provincias comparables en todo el periodo.
- **PIB provincial.** Se revisa después de cada censo económico, y la literatura documenta que los gobiernos locales inflaron cifras (Chen, Chen, Hsieh y Song, 2019). Por eso la estimación se repite con luces nocturnas.
- **Antes de 1982.** La estructura de edades de China anterior al censo de 1982 es una reconstrucción, no una medición.
- **Penn World Table 11.0** cambió los datos de China frente a la versión 10.01; hay que revisar su nota de cambios antes de comparar con trabajos anteriores.

## Citas

- United Nations, Department of Economic and Social Affairs, Population Division (2024). *World Population Prospects 2024*.
- Feenstra, R. C., Inklaar, R. y Timmer, M. P. (2015). The Next Generation of the Penn World Table. *American Economic Review*, 105(10), 3150-3182. Datos: Penn World Table 11.0.
- Minnesota Population Center. *Integrated Public Use Microdata Series, International*. Minneapolis: IPUMS.
