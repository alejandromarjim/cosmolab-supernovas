# CosmoLab: parámetros cosmológicos con supernovas de tipo Ia

Práctica de laboratorio de la asignatura **Astrofísica y Cosmología** (Grado en Física, Universidad de Castilla-La
Mancha, Toledo). Con 277 supernovas de tipo Ia reales de la muestra **Pantheon+SH0ES** vas a medir la constante de
Hubble, la densidad de materia y la ecuación de estado de la energía oscura, y a comparar tu resultado con el del
satélite Planck: la llamada **tensión de Hubble**.

Aquí está todo lo que necesitas: el guion, la presentación de teoría, los datos y unas plantillas de código en Python
(script y cuaderno Jupyter) y en MATLAB. El material se irá actualizando durante el curso: mira la sección
[Cómo recibir las actualizaciones](#cómo-recibir-las-actualizaciones).

> **¿Es la primera vez que programas algo así?** Empieza por la sesión de introducción, con cinco ejemplos resueltos
> que usan las mismas técnicas que esta práctica:
> **https://github.com/alejandromarjim/intro-programacion-astrofisica**

---

## Qué vas a hacer

1. **Parte I. Módulo de distancia.** Programar la distancia de luminosidad d_L(z) en un universo de Friedmann con
   materia y energía oscura (ecuación de estado w), y con ella el módulo de distancia μ(z). Comprobar el código con el
   caso analítico de Einstein–de Sitter.
2. **Parte II. La función χ².** Cargar los datos y la matriz de covarianza 277×277, y programar χ² con la covarianza
   completa.
3. **Parte III. Ajuste de parámetros.**
   - Un parámetro: h, y comparación con Planck (tensión de Hubble).
   - Dos parámetros: (h, Ω_M) y (h, w), con contornos de confianza de 1 a 4σ. ¿Se acelera la expansión?
   - *Opcional*: marginalización analítica de h, información externa (*priors*) y curvatura.
4. **Herramienta computacional.** Un muestreador de Metropolis–Hastings (MCMC) en (h, Ω_M).
5. **Informe** con estructura de artículo científico, que responda a las cuestiones del guion.

Todos los detalles, las ecuaciones y las instrucciones de entrega están en el guion:
[`guion/guion_cosmolab.pdf`](guion/guion_cosmolab.pdf).

---

## Contenido del repositorio

```
cosmolab-supernovas/
├── guion/
│   ├── guion_cosmolab.pdf     ← EL GUION: léelo primero
│   ├── guion_cosmolab.tex     Fuente LaTeX del guion
│   ├── diagramas/             Esquemas y mapas conceptuales (TikZ) que usa el guion
│   ├── figuras/               Imágenes del guion
│   └── Logos/                 Logotipos de la cabecera
├── presentaciones/
│   ├── CosmoLab_teoria.pptx   Presentación de teoría (49 diapositivas, con animaciones)
│   └── CosmoLab_teoria.pdf    La misma en PDF (las animaciones se ven como imagen fija)
├── datos/
│   ├── sh0es_data.txt         z y μ de las 277 supernovas
│   ├── covariance.gz          Matriz de covarianza 277×277
│   └── README.md              Origen de los datos, cómo cargarlos y cómo citarlos
├── codigo/
│   ├── cosmolab_plantilla.py     Plantilla en Python (celdas "# %%")
│   ├── cosmolab_plantilla.ipynb  La misma plantilla como cuaderno Jupyter
│   └── cosmolab_plantilla.m      Plantilla en MATLAB
├── requirements.txt           Paquetes de Python (para pip)
├── environment.yml            Entorno de conda
├── LICENSE                    Licencia MIT del código
└── LICENSE-CONTENIDOS.md      Licencia CC BY 4.0 de guion y presentación, y créditos de datos e imágenes
```

### Qué es cada cosa

| Fichero | Para qué sirve |
|---|---|
| **`guion/guion_cosmolab.pdf`** | El guion de la práctica (28 páginas): objetivos, material e instrucciones de entrega; fundamento teórico (expansión, ecuaciones de Friedmann, distancias, supernovas Ia y escalera de distancias, estadística con χ², marginalización, MCMC, tensión de Hubble), con imágenes reales, esquemas y mapas conceptuales; el desarrollo de la práctica en tres partes; las cuestiones para el informe; la ampliación opcional y la bibliografía |
| `guion/guion_cosmolab.tex` | Fuente LaTeX, por si quieres ver cómo están escritas las ecuaciones o reutilizar algún esquema en tu informe (CC BY 4.0, citando la fuente). Compila con `pdflatex` (tres pasadas) en TeX Live, MiKTeX u Overleaf; necesita los paquetes `ebgaramond`, `newtxmath`, `pgfplots` y `tikz` |
| **`presentaciones/CosmoLab_teoria.pptx`** | La teoría de la clase: para cada ecuación, una tabla con el significado de cada símbolo y qué hace. Incluye animaciones (expansión, redshift, ajuste por χ², cadenas de Markov) e imágenes del Hubble. Las notas del orador amplían cada diapositiva |
| **`datos/`** | Los datos reales. Ver [`datos/README.md`](datos/README.md) |
| **`codigo/cosmolab_plantilla.*`** | El punto de partida para tu código. Tiene ya hecha la lectura de los datos, las constantes y la comprobación con Einstein–de Sitter, y el esqueleto de cada función con su documentación y la ecuación del guion que la define. **Las funciones están sin programar**: ese es tu trabajo. Puedes usar la plantilla o empezar desde cero |

> **No hay soluciones en este repositorio.** Las plantillas solo te dan la estructura. Usa las comprobaciones del guion
> (por ejemplo, el caso de Einstein–de Sitter) para saber si vas bien.

---

## Instalación

Puedes hacer la práctica en **Python** (recomendado) o en **MATLAB**.

### Python

Necesitas Python 3 (3.9 o posterior) con `numpy`, `scipy` y `matplotlib`, y, si quieres usar cuadernos, Jupyter.

**Opción A (recomendada): Anaconda.** [Anaconda](https://www.anaconda.com/download) ya trae todo. Instálalo y abre
JupyterLab desde *Anaconda Navigator* o escribiendo `jupyter lab` en *Anaconda Prompt*. Si prefieres un entorno
aparte (por ejemplo, con [Miniconda](https://docs.conda.io/en/latest/miniconda.html)), en la carpeta del repositorio:

```bash
conda env create -f environment.yml
conda activate cosmolab
jupyter lab
```

**Opción B: pip.**

```bash
python -m venv .venv
# Windows:      .venv\Scripts\activate
# Linux/macOS:  source .venv/bin/activate
pip install -r requirements.txt
```

**Editores.** [VS Code](https://code.visualstudio.com/) (extensiones *Python* y *Jupyter*) abre tanto el `.ipynb`
como el `.py`, donde cada `# %%` es una celda ejecutable. Spyder, que viene con Anaconda, también ejecuta las celdas
`# %%`.

Comprueba la instalación:

```python
import numpy, scipy, matplotlib
print(numpy.__version__, scipy.__version__, matplotlib.__version__)
```

### MATLAB

MATLAB R2019b o posterior, sin *toolboxes* adicionales (la UCLM tiene licencia de campus para estudiantes). Las
funciones que usarás son `integral`, `fminbnd`, `fminsearch`, `fzero`, `contourf` y `readmatrix`.

**GNU Octave** (gratuito) también sirve, con dos cambios: la plantilla ya lee los datos con `dlmread` si no encuentra
`readmatrix`, pero en Octave las funciones de un script tienen que ir **antes** de usarse. Mueve el bloque
`FUNCIONES LOCALES` al principio del fichero, detrás de una primera línea que contenga solo `1;`.

---

## Cómo descargar el material

- **Sin git**: botón verde **Code → Download ZIP** de esta página. Descomprime el ZIP.
- **Con git** (recomendado):

  ```bash
  git clone https://github.com/alejandromarjim/cosmolab-supernovas.git
  cd cosmolab-supernovas
  ```

### Cómo recibir las actualizaciones

El profesor irá actualizando el repositorio (correcciones del guion, aclaraciones, nuevos materiales). Para traer los
cambios:

```bash
git pull
```

Si descargaste el ZIP, vuelve a descargarlo. Para no perder tu trabajo:

- **No edites la plantilla original**: haz una copia con tu nombre (`cosmolab_garcia.py`, `.ipynb` o `.m`) y trabaja en
  ella. Así `git pull` nunca choca con tus cambios.
- Guarda tus figuras y tu informe fuera de las carpetas del repositorio, o en una carpeta tuya dentro de él.

Los cambios importantes se anunciarán en el campus virtual. Puedes ver qué ha cambiado en la pestaña **Commits** de
esta página.

---

## Cómo empezar

1. Lee el guion hasta el final del fundamento teórico.
2. Abre la plantilla en tu lenguaje:
   - Jupyter: `codigo/cosmolab_plantilla.ipynb` (abre JupyterLab en la carpeta del repositorio, o en `codigo/`).
   - Python en un editor: `codigo/cosmolab_plantilla.py`, ejecutando celda a celda.
   - MATLAB: `codigo/cosmolab_plantilla.m`, sección a sección con **Run Section** (Ctrl + Intro).
3. Ejecuta la primera parte (lectura de datos y constantes). La plantilla busca los datos en `../datos`, así que no la
   saques de la carpeta `codigo/` (o copia también los datos junto a ella).
4. Programa las funciones de la Parte I y ejecuta la comprobación de Einstein–de Sitter: las dos columnas deben
   coincidir antes de seguir.
5. Sigue el guion apartado por apartado. Las figuras se guardan en `codigo/figuras/`.

### Consejos

- **Comprueba antes de seguir.** Cada función nueva, contra un caso que sepas resolver a mano.
- **Invierte la matriz de covarianza una sola vez**, fuera de cualquier bucle.
- **Productos de matrices**: en Python `@` (no `*`); en MATLAB `*`, y elemento a elemento `.*`, `./`, `.^`.
- **Rejillas rápidas**: h solo desplaza μ en una constante; aprovéchalo (el guion explica cómo) para que los barridos
  tarden segundos y no minutos.
- **Dibuja siempre los datos** antes de ajustar, y los residuos después.

---

## Entrega

Se entrega un informe en PDF y el código usado (`.py`, `.ipynb` o `.m`). Las instrucciones completas (estructura del
informe, apartados opcionales, trabajo en parejas y plazos) están al principio del guion. El plazo se anuncia en el
laboratorio y en el campus virtual.

---

## Referencias principales

- B. Ryden, *Introduction to Cosmology*, 2.ª ed., Cambridge University Press (2017).
- D. W. Hogg, "Distance measures in cosmology", [arXiv:astro-ph/9905116](https://arxiv.org/abs/astro-ph/9905116) (1999).
- D. Brout *et al.*, *ApJ* **938**, 110 (2022): el análisis cosmológico de Pantheon+.
- A. G. Riess *et al.*, *ApJL* **934**, L7 (2022): la medida de H₀ de SH0ES.
- Planck Collaboration, *A&A* **641**, A6 (2020): los parámetros cosmológicos de Planck 2018.
- L. Verde, "Statistical methods in cosmology", *Lect. Notes Phys.* **800**, 147 (2010).

La bibliografía completa, con enlaces, está al final del guion.

---

## Licencia

- Código (plantillas): [MIT](LICENSE).
- Guion, presentación, esquemas y mapas conceptuales: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es).
- Los datos son de Pantheon+SH0ES y las imágenes astronómicas de NASA/ESA/Hubble, Chandra y Planck, cada una con su
  licencia y su crédito. Los logotipos de la UCLM son marcas de la universidad.

Detalles en [LICENSE-CONTENIDOS.md](LICENSE-CONTENIDOS.md) y [datos/README.md](datos/README.md).

## Contacto

Dr. Alejandro Martínez Jiménez · Departamento de Física, Universidad de Castilla-La Mancha (Toledo) ·
alejandro.mjimenez@uclm.es

Si encuentras un error en el guion o en las plantillas, abre una *issue* en este repositorio o escríbeme por correo.
