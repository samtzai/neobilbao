# Tema editorial NeoBilbao

Un único `neobilbao-theme.sty` compartido por `neobilbao-ruleset`, `neobilbao-2084` y `neobilbao`
(el mismo fichero en los tres repos; sincronizar copiando `theme/`).

* Motor: **XeLaTeX** (igual que antes). Las fuentes viven en `theme/fonts/` (todas SIL OFL 1.1, con su licencia):
  Source Serif 4 (texto), Chakra Petch (titulares), Barlow Semi Condensed (cajas/tablas) y Share Tech Mono (terminal).
  Compilar siempre desde la raíz del repo (`make`), porque las rutas son relativas.
* Cada libro configura el tema en su `.sty` (acento, cabeceras, pie, metadatos PDF) con `\def\NB...` antes de cargarlo.
* `theme/theme-art.sty` (generado por `python3 theme/gen-chapter-art.py > theme/theme-art.sty`, `make art`)
  asigna a cada capítulo/parte la imagen de su primera `\neofigure` para las aperturas ilustradas.
  Hay que regenerarlo si se reordenan capítulos o cambian las figuras.
* Entornos (misma API que antes): `CajaRegla`, `CajaAmbientacion`, `CajaEjemplo`, `CajaSecreto`, `CajaCinematica`,
  `FichaArquetipo`, `FichaEnemigo`; nuevos: `NBsidebar`, `NBdoscol` (2 columnas), `\NBcover`, `\NBsheetmode`,
  `\NBsheetvitals{color}` (Heridas/Armadura/Vínculo) y `\NBsheetmoves{color}` (2 movimientos) para las fichas.
* Títulos con numeración manual (`\section{1. Foo}`, `\subsection{A. Foo}`) se limpian automáticamente para no duplicar el número.
