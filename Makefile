.PHONY: ingest run test eval eval-live

ingest run eval eval-live:
	@python -m "not implemented"

test:
	python -m unittest discover -s tests -v
