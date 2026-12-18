.PHONY: ingest run test eval eval-live

run:
	@python -m "not implemented"

eval-live:
	python -m eval.generation_eval --mode gemini --split all --live --refresh --output eval/results/generation_live.json

eval:
	python -m eval.run_eval

ingest:
	python -m app.ingestion.run

test:
	python -m unittest discover -s tests -v
