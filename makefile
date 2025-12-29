all: run_fixed run_exp

run_fixed:
	python src/simulation/fixed.py

run_exp:
	python src/simulation/exp.py