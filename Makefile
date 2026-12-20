# La Sangre del Silicio — compilación completa
# Uso:  make            -> main.pdf + jugadores.pdf + atrezzo.pdf
#       make main | make jugadores | make atrezzo | make imagenes | make clean
# Requiere XeLaTeX (TeX Live 2023+), Python 3 con Pillow y Google Chrome/Chromium.
# Las portadas usan «remember picture»: hacen falta 3 pasadas de XeLaTeX.
ENGINE ?= xelatex
FLAGS   = -interaction=nonstopmode -halt-on-error -file-line-error
PY     ?= python3
XELATEX = env -u TEXINPUTS $(ENGINE) $(FLAGS)

all: main jugadores atrezzo

imagenes:
	$(PY) tools/prepare_images.py

mapa_costa.tex: tools/mapa.py
	$(PY) tools/mapa.py

main: mapa_costa.tex
	for i in 1 2 3; do $(XELATEX) main.tex > main.build$$i.log || { tail -40 main.build$$i.log; exit 1; }; done
	@pdfinfo main.pdf | grep Pages; ls -lh main.pdf

jugadores:
	for i in 1 2 3; do $(XELATEX) jugadores.tex > jugadores.build$$i.log || { tail -40 jugadores.build$$i.log; exit 1; }; done
	@pdfinfo jugadores.pdf | grep Pages; ls -lh jugadores.pdf

atrezzo:
	$(PY) atrezzo/build_atrezzo.py
	@pdfinfo atrezzo.pdf | grep Pages; ls -lh atrezzo.pdf

clean:
	rm -f *.aux *.log *.out *.toc *.build*.log atrezzo/atrezzo.html
