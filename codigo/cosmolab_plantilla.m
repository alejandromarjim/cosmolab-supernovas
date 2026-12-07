%% CosmoLab: parámetros cosmológicos con supernovas de tipo Ia — PLANTILLA (MATLAB)
% Astrofísica y Cosmología · Grado en Física · UCLM
%
% Esta plantilla sigue el orden del guion (guion/guion_cosmolab.pdf). Tiene la
% carga de los datos, las constantes y el esqueleto de las funciones, que están
% al FINAL del fichero (funciones locales, MATLAB R2019b o posterior). Las
% funciones están sin hacer: donde pone TODO tienes que escribir tú el código.
% Las ecuaciones citadas, como "ec. (9)", son las del guion.
%
% Ejecuta sección a sección con "Run Section" (Ctrl + Intro).
% Consejo: haz una copia con tu nombre (cosmolab_garcia.m) y trabaja en ella.
%
% Recordatorio: en MATLAB * es el producto de matrices; las operaciones elemento
% a elemento llevan punto (.*  ./  .^). Es la fuente de errores más habitual.

clear; close all; clc;
aqui = fileparts(mfilename('fullpath'));
if isempty(aqui), aqui = pwd; end
% Los datos están en ../datos (estructura del repositorio) o junto al código
if isfile(fullfile(aqui, '..', 'datos', 'sh0es_data.txt'))
    datos = fullfile(aqui, '..', 'datos');
else
    datos = aqui;
end
figs = fullfile(aqui, 'figuras');
if ~isfolder(figs), mkdir(figs); end

%% Constantes
c_H = 2997.9;                      % H0^-1 = 2997.9 h^-1 Mpc (c = 1)
h_P = 0.6727;   sh_P = 0.0060;     % Planck 2018
Om_P = 0.315;   sOm_P = 0.007;
w_P = -1.03;    sw_P = 0.03;
dchi2_1p = [1 4 9 16];             % umbrales de 1, 2, 3, 4 sigma (un parámetro)
dchi2_2p = [2.30 6.18 11.83 19.33];% umbrales de 1, 2, 3, 4 sigma (dos parámetros)

%% Parte I. Módulo de distancia (apartado 4.1 del guion)
% Cuestión I.1: programa Ez y H0dL al final del fichero.
%
% Comprobación (cuestión I.1a): para Einstein-de Sitter (Om = 1) el guion da
% H0 dL = 2(1+z)(1 - 1/sqrt(1+z)). Si H0dL está bien, las dos columnas coinciden.
for z = [0.1 0.5 0.8 1.0]
    fprintf('z = %.1f:  numérico %.6f   analítico %.6f\n', z, ...
            H0dL(z, 1, -1, 0), 2*(1+z)*(1 - 1/sqrt(1+z)));
end

% Cuestión I.1a: figura de H0 dL(z, 0.3, w) para w = -1, -2/3, -1/3 y EdS.
% Cuestión I.1b: H0 dL(0.8, 0.3, -1) y H0 dL(0.8, 0.3, -0.5).
% TODO


%% Cuestión I.2: módulo de distancia teórico (ec. 13)
% Programa mu_th al final del fichero y calcula mu_th(0.8, 0.7, 0.3, -1).
% TODO


%% Cuestión I.3: q0 (ec. 10) y desarrollo a bajo redshift (ec. 11)
% Errores relativos de los desarrollos a primer y segundo orden a z = 0.05 y 0.15.
% TODO


%% Parte II. La función chi^2 (apartado 4.2 del guion)
% Cuestión II.1: cargar los datos (sh0es_data.txt: z y mu con una línea de
% cabecera; covariance.gz: matriz 277x277 comprimida).
gunzip(fullfile(datos, 'covariance.gz'), tempdir);
if exist('readmatrix') > 0                     % MATLAB R2019a o posterior
    M = readmatrix(fullfile(datos, 'sh0es_data.txt'), 'NumHeaderLines', 1);
    C = readmatrix(fullfile(tempdir, 'covariance'), 'FileType', 'text');
else                                           % GNU Octave
    M = dlmread(fullfile(datos, 'sh0es_data.txt'), ' ', 1, 0);
    C = dlmread(fullfile(tempdir, 'covariance'));
end
zobs = M(:, 1);  muobs = M(:, 2);
sig_diag = sqrt(diag(C));          % errores de cada supernova (para las figuras)
fprintf('%d supernovas, z entre %.4f y %.4f; covarianza %dx%d\n', ...
        numel(zobs), min(zobs), max(zobs), size(C, 1), size(C, 2));

% Cuestión II.2: chi^2 = Delta' * inv(C) * Delta, ec. (15).
% Invierte C UNA sola vez, aquí. Guarda lo que necesiten las funciones en una
% estructura, por ejemplo:
D.zobs = zobs;  D.muobs = muobs;  D.cH = c_H;
% D.Cinv = ...        % TODO
% Programa chi2 al final del fichero y calcula chi2(0.7, 0.3, -1, 0, D).
% TODO

% Para los barridos: h solo desplaza mu en una constante (ec. 14). Para cada
% pareja (Om, w) basta calcular H0 dL(z_i) una vez y evaluar chi^2 para todos
% los h. Escribe, si quieres, una versión rápida y comprueba que coincide.


%% Parte III.1 Un parámetro: h, con Om = 0.3 y w = -1
% 1. Mejor h y chi2_min (fminbnd).  2. Errores a 1 sigma (fzero en chi2_min + 1).
% 3. Comparación con Planck.  4. Diagrama de Hubble con residuos.
% 5. d_L y distancia comóvil a z = 0.4.
% TODO


%% Parte III.2 Dos parámetros: (h, Om), con w = -1
% Mejor ajuste (fminsearch), contornos de 1-4 sigma en una rejilla (contourf,
% niveles chi2_min + dchi2_2p), errores desde la región de 1 sigma, EdS, q0 = 0.
% TODO


%% Parte III.3 Energía oscura: (h, w), con Om = 0.3
% Mejor ajuste, contornos, errores, comparación con w = -1 y con Planck,
% región de expansión decelerada w > -1/(3(1 - Om)).
% TODO


%% Parte III.4 [Opcional] Marginalización analítica de h
% Con L = 5 log10 h, chi^2 = a + 2 b L + A L^2, con A = 1' * inv(C) * 1.
% TODO


%% Parte III.5 [Opcional] Curvatura: (Om, OL), con w = -1
% Ok = 1 - Om - OL. Generaliza H0dL con S_k (ec. 9). Descarta los modelos con
% E(z)^2 < 0.
% TODO


%% Herramienta computacional: Metropolis-Hastings en (h, Om)
% Priors planos 0.5 < h < 1 y -1 < Om < 2; unos 3e4 pasos; aceptación entre el
% 25 y el 50 %; nube de puntos sobre los contornos; histograma de Om y
% percentiles 16, 50 y 84 (función prctile, o ordenando la cadena con sort).
rng(2026);                         % semilla: mismos resultados cada vez
% TODO


%% Ampliación (opcional)
% Ver la sección "Ampliación Teórica y Análisis Crítico" del guion.
% TODO


%% ===================== FUNCIONES LOCALES =====================
% En un script de MATLAB las funciones van siempre al final del fichero.

function e = Ez(x, Om, w, Ok)
% E(x) = H(x)/H0, ec. (6) del guion. Om: materia; w: ecuación de estado de la
% energía oscura; Ok: curvatura (0 si es plano). Omega_DE = 1 - Om - Ok.
% x puede ser un vector: usa operaciones con punto.
    error('TODO: programa Ez(x, Om, w, Ok)');
end

function d = H0dL(z, Om, w, Ok)
% H0*d_L(z) adimensional (c = 1), ec. (9) del guion: (1+z) * S_k(chi), con
% chi = integral de 0 a z de dx/E(x). Usa integral() para cada z del vector.
% Plano (Ok = 0): S_k(chi) = chi.
    error('TODO: programa H0dL(z, Om, w, Ok)');
end

function m = mu_th(z, h, Om, w, Ok, cH)
% Módulo de distancia teórico, ec. (13): mu = 5 log10(d_L/Mpc) + 25, con
% d_L = (cH/h) * H0dL.
    error('TODO: programa mu_th(z, h, Om, w, Ok, cH)');
end

function c = chi2(h, Om, w, Ok, D)
% chi^2(h, Om, w, Ok) con la matriz de covarianza completa, ec. (15).
% D es la estructura con los datos (D.zobs, D.muobs, D.Cinv, D.cH).
    error('TODO: programa chi2(h, Om, w, Ok, D)');
end
