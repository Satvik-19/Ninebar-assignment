.PHONY: ingest run test eval eval-live

run:
	python -m app.cli --serve

eval-live:
	python -m eval.official --split dev --rows B-offline --live --output eval/results/official_dev_boffline_live.json

eval:
	python -m eval.dev_gate

ingest:
	python -m app.ingestion.run

test:
	python -m unittest discover -s tests -v
