.PHONY: ingest run test eval eval-live

run eval-live:
	@python -m "not implemented"

eval:
	python -m eval.run_eval

ingest:
	python -m app.ingestion.run

test:
	python -m unittest discover -s tests -v
