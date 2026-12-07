# %% [markdown]
# # CosmoLab: parámetros cosmológicos con supernovas de tipo Ia — PLANTILLA
#
# Astrofísica y Cosmología · Grado en Física · UCLM
#
# Esta plantilla sigue el orden del guion (`guion/guion_cosmolab.pdf`). Tiene la
# carga de los datos, las constantes y el esqueleto de las funciones con su
# documentación. **Las funciones están sin hacer**: donde pone `TODO` tienes que
# escribir tú el código. Las ecuaciones citadas, como "ec. (9)", son las del guion.
#
# Cómo usarla:
# - En Jupyter, abre `cosmolab_plantilla.ipynb` (mismo contenido, por celdas).
# - En VS Code o Spyder, abre este fichero: cada `# %%` es una celda.
# - Desde la terminal: `python cosmolab_plantilla.py` (se detendrá en la primera
#   función que falte por programar).
#
# Consejo: haz una copia con tu nombre (p. ej. `cosmolab_garcia.py`) y trabaja en
# ella, para que `git pull` no choque con tus cambios.

# %%
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path
from scipy.integrate import quad
from scipy.optimize import minimize_scalar, minimize, brentq

# Carpeta de este fichero (o la carpeta actual, si es un cuaderno)
try:
    AQUI = Path(__file__).resolve().parent
except NameError:
    AQUI = Path.cwd()

# Los datos están en ../datos (estructura del repositorio) o junto al código
DATOS = next(d for d in (AQUI.parent / "datos", AQUI) if (d / "sh0es_data.txt").exists())
FIGS = AQUI / "figuras"
FIGS.mkdir(exist_ok=True)

# %% [markdown]
# ## Constantes
#
# - `C_LUZ_H`: c/H0 en Mpc para h = 1, es decir, H0^-1 = 2997.9 h^-1 Mpc (con c = 1).
# - Valores de Planck 2018 que pide comparar el guion.
# - Umbrales de Δχ² para 1σ, 2σ, 3σ y 4σ (apartado 3.7 del guion).

# %%
C_LUZ_H = 2997.9
H_PLANCK, SH_PLANCK = 0.6727, 0.0060
OM_PLANCK, SOM_PLANCK = 0.315, 0.007
W_PLANCK, SW_PLANCK = -1.03, 0.03

DCHI2_1P = [1, 4, 9, 16]                 # un parámetro
DCHI2_2P = [2.30, 6.18, 11.83, 19.33]    # dos parámetros

# %% [markdown]
# ## Parte I. Módulo de distancia (apartado 4.1 del guion)
#
# ### Cuestión I.1: H0·d_L(z)
#
# - E(z) = H(z)/H0, ec. (6): con materia Ω_M, curvatura Ω_k y energía oscura de
#   ecuación de estado w constante, Ω_DE = 1 − Ω_M − Ω_k.
# - d_L, ec. (9): H0·d_L = (1+z)·S_k(χ), con χ = ∫₀^z dx / E(x) en unidades de c/H0.
#   En un universo plano (Ω_k = 0), S_k(χ) = χ.
#
# Usa `scipy.integrate.quad` para la integral. La función debe aceptar un número
# o un vector de redshifts y devolver un array del mismo tamaño.

# %%
def E(x, Om, w=-1.0, Ok=0.0):
    """Parámetro de Hubble normalizado E(x) = H(x)/H0, ec. (6) del guion.

    Parámetros
    ----------
    x  : float o array, redshift.
    Om : densidad de materia Ω_M.
    w  : ecuación de estado de la energía oscura (w = -1: constante cosmológica).
    Ok : densidad de curvatura Ω_k (0 en un universo plano; solo para el apartado opcional).

    Devuelve E(x), del mismo tamaño que x.
    """
    # TODO: escribe E(x) usando Ω_DE = 1 - Om - Ok
    raise NotImplementedError("Programa E(x, Om, w, Ok)")


def H0dL(z, Om, w=-1.0, Ok=0.0):
    """H0·d_L(z) en unidades de c = 1 (adimensional), ec. (9) del guion.

    Parámetros
    ----------
    z  : float o array de redshifts.
    Om, w, Ok : como en E().

    Devuelve un array con H0·d_L para cada z.
    Pista: recorre los z con un bucle y llama a quad(lambda x: 1/E(x, ...), 0, zi).
    Para el apartado opcional de curvatura, aplica S_k (sinh, identidad o sin).
    """
    z = np.atleast_1d(np.asarray(z, dtype=float))
    # TODO
    raise NotImplementedError("Programa H0dL(z, Om, w, Ok)")


# %% [markdown]
# **Comprobación (cuestión I.1a).** Para el universo de Einstein–de Sitter
# (Ω_M = 1) el guion da el resultado analítico H0·d_L = 2(1+z)(1 − 1/√(1+z)).
# Si tu `H0dL` está bien, las dos columnas coinciden.

# %%
for z in (0.1, 0.5, 0.8, 1.0):
    analitico = 2 * (1 + z) * (1 - 1 / np.sqrt(1 + z))
    print(f"z = {z:3.1f}:  numérico {H0dL(z, 1.0)[0]:.6f}   analítico {analitico:.6f}")

# %% [markdown]
# **Cuestión I.1a.** Representa H0·d_L(z, 0.3, w) para z ∈ (0, 1) y w = −1, −2/3,
# −1/3, junto a Einstein–de Sitter. Guarda la figura en `FIGS`.
#
# **Cuestión I.1b.** Calcula H0·d_L(0.8, 0.3, −1) y H0·d_L(0.8, 0.3, −0.5).

# %%
# TODO: figura de H0·d_L(z) y valores de la cuestión I.1b


# %% [markdown]
# ### Cuestión I.2: módulo de distancia teórico
#
# ec. (13): μ = 5 log10(d_L / Mpc) + 25, con d_L = (2997.9 / h)·H0·d_L en Mpc.

# %%
def mu_th(z, h, Om, w=-1.0, Ok=0.0):
    """Módulo de distancia teórico μ_th(z, h, Ω_M, w), ec. (13) del guion.

    h es la constante de Hubble reducida, H0 = 100 h km/s/Mpc.
    Devuelve un array con μ para cada z.
    """
    # TODO
    raise NotImplementedError("Programa mu_th(z, h, Om, w, Ok)")


# TODO: calcula mu_th(0.8, 0.7, 0.3, -1)


# %% [markdown]
# ### Cuestión I.3: parámetro de deceleración y desarrollo a bajo redshift
#
# - q0 a partir de la ec. (10).
# - Desarrollo de la ec. (11) a primer y a segundo orden en z.
# Compara con el resultado exacto a z = 0.05 y z = 0.15 (error relativo en %).

# %%
def q0_de(Om, w=-1.0):
    """Parámetro de deceleración hoy, q0(Ω_M, w), ec. (10), universo plano."""
    # TODO
    raise NotImplementedError("Programa q0_de(Om, w)")


# TODO: errores relativos de los desarrollos a z = 0.05 y z = 0.15 (y, si quieres, una figura)


# %% [markdown]
# ## Parte II. La función χ² (apartado 4.2 del guion)
#
# ### Cuestión II.1: cargar los datos
#
# `sh0es_data.txt` tiene dos columnas (z y μ) y una línea de cabecera.
# `covariance.gz` es la matriz 277×277; `np.loadtxt` la lee directamente aunque
# esté comprimida.

# %%
zobs, muobs = np.loadtxt(DATOS / "sh0es_data.txt", skiprows=1, unpack=True)
cov = np.loadtxt(DATOS / "covariance.gz")
print(f"{len(zobs)} supernovas, z entre {zobs.min():.4f} y {zobs.max():.4f}; covarianza {cov.shape}")

# Errores de cada supernova (solo para las barras de error de las figuras)
sigma_diag = np.sqrt(np.diag(cov))

# %% [markdown]
# ### Cuestión II.2: χ²(h, Ω_M, w)
#
# ec. (15): χ² = Δᵀ C⁻¹ Δ, con Δᵢ = μ_obs,i − μ_th(zᵢ).
#
# - Invierte C **una sola vez**, aquí, fuera de la función.
# - En Python, `*` multiplica elemento a elemento: el producto de matrices es `@`.

# %%
# TODO: Cinv = ...


def chi2(h, Om, w=-1.0, Ok=0.0):
    """χ²(h, Ω_M, w) con la matriz de covarianza completa, ec. (15) del guion."""
    # TODO
    raise NotImplementedError("Programa chi2(h, Om, w, Ok)")


# TODO: calcula chi2(0.7, 0.3, -1)


# %% [markdown]
# ### Para los barridos: que sea rápido
#
# En la Parte III evaluarás χ² miles de veces. Como h solo desplaza μ en una
# constante (ec. 14), para cada pareja (Ω_M, w) basta con calcular H0·d_L(zᵢ) una
# vez y evaluar después χ² para todos los valores de h. Escribe aquí, si quieres,
# una versión más rápida de `chi2` y comprueba que da lo mismo que la anterior.

# %%
# TODO (recomendado): versión rápida de chi2 para las rejillas


# %% [markdown]
# ## Parte III. Ajuste de parámetros (apartado 4.3 del guion)
#
# ### III.1 Un parámetro: h, con Ω_M = 0.3 y w = −1
#
# 1. Mejor h y χ²_min (por ejemplo, con `minimize_scalar`). ¿Es razonable χ²_min/ν?
# 2. Errores a 1σ por la izquierda y por la derecha: los h donde χ² = χ²_min + 1
#    (por ejemplo, con `brentq`).
# 3. Comparación con Planck 2018 (h = 0.6727 ± 0.0060), con los dos errores.
# 4. Diagrama de Hubble: datos con barras de error, mejor ajuste y Planck, y un
#    panel inferior con los residuos μ_obs − μ_th.
# 5. d_L y distancia comóvil (Mpc) a z = 0.4 para el mejor h.

# %%
# TODO


# %% [markdown]
# ### III.2 Dos parámetros: (h, Ω_M), con w = −1
#
# 1. Mejor (h, Ω_M) (por ejemplo, con `minimize`).
# 2. Contornos de 1, 2, 3 y 4σ: calcula χ² en una rejilla de (h, Ω_M) y dibuja
#    `plt.contourf` / `plt.contour` en χ²_min + DCHI2_2P.
# 3. Errores de h y Ω_M a partir de la región de 1σ.
# 4. Einstein–de Sitter con el h que mejor le ajusta: ¿a cuántas sigmas?
# 5. q0 = (3/2)Ω_M − 1; recta q0 = 0 en el gráfico. ¿Se acelera la expansión?

# %%
# TODO


# %% [markdown]
# ### III.3 Energía oscura: (h, w), con Ω_M = 0.3
#
# 1. Mejor (h, w) y χ²_min.
# 2. Contornos de 1, 2, 3 y 4σ en el plano (h, w).
# 3. Errores de h y de w desde la región de 1σ.
# 4. Comparación con w = −1 y con Planck 2018 (w = −1.03 ± 0.03).
# 5. Región de expansión decelerada, w > −1/[3(1 − Ω_M)], en el gráfico.

# %%
# TODO


# %% [markdown]
# ### III.4 [Opcional] Marginalización analítica de h
#
# Con L = 5 log10 h, χ² = a + 2bL + AL², con A = 1ᵀC⁻¹1 (ver el guion).
# Programa h_m(Ω_M, w) y χ²_m(Ω_M, w) y responde a las cuestiones del guion.

# %%
def chi2_m(Om, w=-1.0, Ok=0.0):
    """χ² minimizado analíticamente en h (marginalización de h), apartado opcional."""
    # TODO
    raise NotImplementedError("Programa chi2_m(Om, w, Ok)")


# TODO: mejor Ω_M y errores; contornos de χ²_m(Ω_M, w); prior de Planck en Ω_M


# %% [markdown]
# ### III.5 [Opcional] Curvatura: (Ω_M, Ω_Λ), con w = −1
#
# Ω_k = 1 − Ω_M − Ω_Λ. Generaliza `H0dL` con S_k (ec. 9) y dibuja los contornos
# en Ω_M ∈ [0, 1.5], Ω_Λ ∈ [−0.5, 2], marginalizando h. Cuidado: para algunas
# combinaciones E(z)² < 0 (no hay Big Bang); descártalas.

# %%
# TODO


# %% [markdown]
# ## Herramienta computacional: Metropolis–Hastings en (h, Ω_M)
#
# Especificaciones del guion (sección "Herramienta Computacional"):
# - Punto inicial, paso (δh, δΩ_M), unos 3·10⁴ pasos.
# - Priors planos: 0.5 < h < 1 y −1 < Ω_M < 2 (fuera, χ² = ∞).
# - Se propone θ' = θ + δ·n (n gaussiano) y se acepta con probabilidad
#   min{1, exp[−(χ²(θ') − χ²(θ))/2]}. Si se rechaza, se repite el punto actual.
# - Salidas: fracción aceptada (25–50 %), nube de puntos sobre los contornos,
#   histograma de Ω_M y percentiles 16, 50 y 84.

# %%
rng = np.random.default_rng(2026)   # semilla: mismos resultados cada vez

# TODO: la cadena de Markov


# %% [markdown]
# ## Ampliación (opcional)
#
# Velocidades peculiares, desarrollo cosmográfico con (h, q0), calibración de M y
# ajuste solo con la diagonal de C: ver la sección "Ampliación Teórica y Análisis
# Crítico" del guion.

# %%
# TODO
