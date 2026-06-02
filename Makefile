# Simple Makefile for common tasks
.PHONY: run test install-dev

run:
	python run_etl.py

install-dev:
	pip install --upgrade pip
	pip install -r requirements.txt
	pip install -r requirements-dev.txt

test:
	pytest -q
