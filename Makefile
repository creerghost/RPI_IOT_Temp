PYTHON = python3
PIP = pip
MAIN_FILE = src/main.py
DEPENDENCIES = pandas openpyxl pyserial matplotlib

.PHONY: install run clean fclean

install:
	$(PIP) install $(DEPENDENCIES) --break-system-packages
run:
	$(PYTHON) $(MAIN_FILE)

clean:
	rm -rf __pycache__
	rm -rf src/__pycache__
fclean: clean
	rm -f *.xlsx
