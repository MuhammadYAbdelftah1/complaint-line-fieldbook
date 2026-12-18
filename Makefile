test:
	python3 -m unittest discover -s tests -v
analyze:
	python3 scripts/analyze.py data/synthetic/signals.csv
