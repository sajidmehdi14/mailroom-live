# mailroom-live

A learning project for programming fundamentals, built lesson by lesson with the
PRIMM-AI+ method from the [Agent Factory programming fundamentals track](https://agentfactory.panaversity.org/building-ai-workers/programming-fundamentals/).

See [AGENTS.md](AGENTS.md) for the learning rules, allowed concepts and progress log.

```bash
uv run pytest           # all tests
uv run mailroom subscribers  # subscriber counts
uv run mailroom subscribers other.csv  # counts for another file
uv run mailroom subscribers --since-days 30 --run-date 2026-11-20
uv run mailroom next-send --run-date 2026-11-20
uv run pyright          # type check (strict)
```
