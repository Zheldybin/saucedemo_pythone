test:
	pytest -v

smoke:
	pytest -v -m smoke

regression:
	pytest -v -m regression

parallel:
	pytest -v -n auto

rerun:
	pytest -v --reruns 3 --reruns-delay 2