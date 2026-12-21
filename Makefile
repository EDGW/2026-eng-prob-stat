.PHONY: check figures tex pdf pdf-print clean

check:
	python3 scripts/build.py --check

figures:
	python3 scripts/build.py --figures

tex:
	python3 scripts/build.py --tex

pdf:
	python3 scripts/build.py

pdf-print:
	python3 scripts/build.py --no-watermark

clean:
	rm -rf build figures/pdf
