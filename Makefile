.PHONY: dev test check

dev:
	python3 dev_server.py

test:
	python3 -m unittest discover -s tests

check: test
	python3 scripts/check_assets.py
	python3 -m compileall -q avatar avatar_app api
