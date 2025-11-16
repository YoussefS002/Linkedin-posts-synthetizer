.PHONY: install
install:
	pip install -e .
	playwright install-deps
	playwright install


.PHONY: run_bot
run_bot:
	python pkg/telegram_bot.py

.PHONY: clean
clean:
	rm -rf __pycache__ pkg/__pycache__ pkg/data/__pycache__ *.egg-*
