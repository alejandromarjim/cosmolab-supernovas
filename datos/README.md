# Datos de la práctica

| Fichero | Contenido | Tamaño |
|---|---|---|
| `sh0es_data.txt` | 277 filas y dos columnas: redshift `zHD` y módulo de distancia `mu` (mag). Una línea de cabecera que empieza por `#` | 277 × 2 |
| `covariance.gz` | Matriz de covarianza de los 277 módulos de distancia (errores estadísticos y sistemáticos), en texto y comprimida con gzip, en mag² | 277 × 277 |

## De dónde salen

Son las **277 supernovas de tipo Ia** de la muestra Pantheon+SH0ES que se usan en el ajuste del flujo de Hubble de
SH0ES, con 0.023 < z < 0.15. Proceden de la publicación de datos de Pantheon+SH0ES:
**https://github.com/PantheonPlusSH0ES/DataRelease**

- El redshift es `zHD`, corregido al sistema de referencia del fondo de microondas y por velocidades peculiares.
- El módulo de distancia está calibrado con la escalera de distancias de SH0ES (cefeidas), así que fija la escala
  absoluta y permite medir h.
- La covarianza es la submatriz correspondiente a esas 277 filas (las marcadas con `USED_IN_SH0ES_HF = 1` en
  `Pantheon+SH0ES.dat`) de la matriz completa `Pantheon+SH0ES_STAT+SYS.cov`. Se han comprobado los 277 valores de z y μ
  uno a uno con `sh0es_data.txt`.

Algunas supernovas aparecen dos veces: son la misma explosión observada por dos muestras distintas. Por eso sus medidas
están muy correlacionadas en la matriz de covarianza (mismo z, correlación alta), y por eso **hay que usar la covarianza
completa** y no solo su diagonal.

## Cómo cargarlos

### Python

```python
import numpy as np

zobs, muobs = np.loadtxt("sh0es_data.txt", skiprows=1, unpack=True)
cov = np.loadtxt("covariance.gz")     # numpy descomprime el .gz automáticamente
print(zobs.shape, cov.shape)          # (277,) (277, 277)
```

### MATLAB

```matlab
M = readmatrix('sh0es_data.txt', 'NumHeaderLines', 1);
zobs = M(:,1);  muobs = M(:,2);
gunzip('covariance.gz', tempdir);
C = readmatrix(fullfile(tempdir, 'covariance'), 'FileType', 'text');
size(C)                               % 277 277
```

En GNU Octave, que no tiene `readmatrix`, usa `dlmread('sh0es_data.txt', ' ', 1, 0)` y
`dlmread(fullfile(tempdir, 'covariance'))`.

## Cómo citarlos

Si usas estos datos fuera de la asignatura, cita los artículos originales:

1. D. Scolnic *et al.*, "The Pantheon+ analysis: the full data set and light-curve release", *Astrophys. J.* **938**,
   113 (2022). [doi:10.3847/1538-4357/ac8b7a](https://doi.org/10.3847/1538-4357/ac8b7a)
2. D. Brout *et al.*, "The Pantheon+ analysis: cosmological constraints", *Astrophys. J.* **938**, 110 (2022).
   [doi:10.3847/1538-4357/ac8e04](https://doi.org/10.3847/1538-4357/ac8e04)
3. A. G. Riess *et al.*, "A comprehensive measurement of the local value of the Hubble constant with 1 km/s/Mpc
   uncertainty from the Hubble Space Telescope and the SH0ES team", *Astrophys. J. Lett.* **934**, L7 (2022).
   [doi:10.3847/2041-8213/ac5c5b](https://doi.org/10.3847/2041-8213/ac5c5b)
