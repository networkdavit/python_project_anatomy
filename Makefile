.PHONY: run test install

install:
	python -m pip install -e .
	python -m pip install -r requirements.txt

run:
	python -m threat_report data/sample_logs.csv

test:
	pytest
