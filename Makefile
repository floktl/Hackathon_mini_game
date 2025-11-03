# Makefile for Robot Game (Python only)

.PHONY: all clean run dirs

all:
	@echo "Python-only project. Use 'make run' to play."

run:
	@python3 visualize.py --seed $$(date +%s) --delay 0.1

clean:
	rm -rf obj robot a.out __pycache__ *.pyc
