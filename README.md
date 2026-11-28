# mailroom-live

A learning project for programming fundamentals, built lesson by lesson with the
PRIMM-AI+ method from the [Agent Factory programming fundamentals track](https://agentfactory.panaversity.org/building-ai-workers/programming-fundamentals/).

See [AGENTS.md](AGENTS.md) for the learning rules, allowed concepts and progress log.

```bash
uv run python main.py   # morning mailroom summary
uv run python checks.py # all checks
uv run mailroom.py subscribers  # subscriber counts
uv run mailroom.py subscribers other.csv  # counts for another file
uv run mailroom.py subscribers --since-days 30 --run-date 2026-11-20
uv run mailroom.py next-send --run-date 2026-11-20
uv run pyright          # type check (strict)
```
