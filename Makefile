.PHONY: eval smoke test

eval:
	python3 eval/run.py && python3 eval/summarize.py

smoke:
	python3 eval/run.py --limit 2 --runs 1 --out eval/results/smoke.jsonl
	python3 eval/summarize.py --raw eval/results/smoke.jsonl --out eval/results/smoke.md

test:
	python3 -m unittest discover -s eval
