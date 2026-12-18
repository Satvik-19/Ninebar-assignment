.PHONY: ingest run test eval eval-live

run eval eval-live:
	@python -m "not implemented"

ingest:
	python -m app.ingestion.run

test:
	python -m unittest discover -s tests -v
