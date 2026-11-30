# AGENTS.md — mailroom-live

Read this file before doing anything in this repository. It tells any AI agent
(Claude Code, Codex, etc.) who the learner is, how we work, and which Python
concepts are allowed.

## 1. What this project is

`mailroom-live` is a **learning project**. The learner is studying programming
fundamentals by building it, step by step, alongside the course
**Programming Fundamentals in the AI Era** (Chapter 13 of the Agent Factory book):
<https://agentfactory.panaversity.org/building-ai-workers/programming-fundamentals/>

The goal is understanding, not speed. Working code that the learner cannot
explain is a failure, not a success.

**The mailroom:** a program that sorts a small company's incoming mail. A tray
of items (letters, invoices, packages) arrives each morning; the program routes
each item to a department, flags problem mail (missing department, postage due),
and prints a summary of the day. The milestone roadmap is in section 10.

Features are added one milestone at a time, together with the learner. Do not
invent features or build ahead. Record each decision in the Progress log (section 8).

## 2. Where the learner is

- **Completed up to: Lesson 13.7 — Lists and dictionaries.**
- Language: **Python** (the course also shows TypeScript; ignore it unless asked).

When the learner finishes a new lesson, they will tell you. Update this line and
the allowed-concepts list in section 4 in the same commit.

## 3. How we learn: PRIMM-AI+

### Two modes

- **Development mode (default for building the project):** PRIMM-AI+ is skipped.
  The agent writes and runs code directly, then explains what it built and shows
  the run output and checks. (Learner's decision, 2026-11-28.)
- **Learning mode (for any concept not yet in section 4):** a new concept is
  always **taught first** with the full PRIMM-AI+ cycle below, using a tiny
  standalone example, before it is used in the project. Also used whenever the
  learner asks for it.

Even in development mode: only use allowed concepts (section 4), keep changes
small, and verify with a run and `uv run pyright`.

### The PRIMM-AI+ cycle

The agent is a partner at every step, and nothing it says is accepted without a check.

| Step | What the learner does | What the agent does |
|---|---|---|
| **Predict** | Writes down what the code will do *before* it runs. | Stays quiet. The guess is the learner's. Never reveal the output first. |
| **Run** | Runs it and sees the real output. | Runs it only with the learner's permission. |
| **Investigate** | Compares guess with output and asks why. | Explains lines when asked ("What does line 3 do?"). |
| **Modify** | Changes one thing, predicts again, runs again. | Makes the edit the learner describes — nothing more. |
| **Make** | Writes a specification for their own version. | Writes code against that spec; the learner verifies by running it and its checks. |

Rules that follow from this:

- **Predict before you run, every time.** A guess made after the output is not a guess.
- A run or a test decides who is right — not the agent's explanation.
- Never accept a total, amount, date or count from a model's reply. Write a
  function that computes it, with checks, and run it.
- Keep each step small: one new idea per exercise.

## 4. Allowed concepts (up to Lesson 13.7)

Only use what is on this list. Code the learner reads must be built from things
they have already learned.

**Tools**
- `uv run python <file>.py` to run code.
- `uv run pyright` for type checking (strict mode, configured in `pyproject.toml`).
- Git: `git status`, `git diff`, `git log --oneline`, `git add`, `git commit -m "..."`,
  `git switch -c <name>`, `git tag <name>`.

**13.3 Values, types and variables**
- Variables with `=`; types `str`, `int`, `float`, `bool`, `None`.
- Type hints on variables (`cents: int = 482500`).
- **Money is always whole cents in an `int`, never `float`.**
- Explicit conversion with `int(...)`, `str(...)`; knowing `ValueError` and `TypeError` when they appear.
- `print(...)`, string joining with `+`.

**13.4 Decisions and repetition**
- `if` / `elif` / `else`, indentation as blocks.
- Comparisons: `==`, `!=`, `>`, `>=`, `<`, `<=`.
- `for item in items:` loops.

**13.5 Two conditions, empty values and while loops**
- `and`, `or`, `not`.
- Empty values (`""`, `0`, `None`, empty list) and the `x = x or default` trap.
- `while` loops with a counter (`count += 1`); every loop must change its own condition.

**13.6 Functions: the signature is the contract**
- `def name(param: type) -> return_type:` with `return`.
- Every function has full type hints. One job per function.
- Pure / deterministic functions.
- `assert expression, "message"` as the way to check a function.

**13.7 Lists and dictionaries**
- Lists: `[...]`, 0-based indexing, `len(...)`, `for` over a list.
- List comprehension with a filter: `[x for x in items if x >= 500000]`.
- Dictionaries: `dict[str, str]`, `d["key"]` (raises `KeyError` if missing), `d.get(key, default)`.
- Keys are case-sensitive.
- A dict used as a record: `invoice["status"]`; a list of dicts.
- `sorted(...)`, `.sort()`, `key=...` including `lambda`, `reverse=True`.

**Taught in session (ahead of the course), 2026-11-28**
- Reading a text file: `with open(path, encoding="utf-8") as file:` and `file.read()` -> one `str`; newlines `\n` count in `len`.
- `text.splitlines()` -> `list[str]`; `line.split(",")` -> `list[str]` of fields.
- List slicing `lines[1:]` (everything after index 0).
- `type(value)` to see a value's type.
- `from mailroom import name` to use functions from another file (importing runs that file's top-level code).
- `import sys` and `sys.argv`: the words typed on the command line, as a `list[str]`.
- `if __name__ == "__main__":` runs a block only when the file is started directly, not when imported.
- `list.append(item)` and membership tests `x in items` / `x not in items`.
- `try:` / `except FileNotFoundError:` to catch one specific error and respond kindly instead of crashing.
  `except ValueError:` works the same way for text that `date.fromisoformat` or `int` cannot read (2026-11-30).
- Dates: `from datetime import date, timedelta`; `date(2026, 11, 20)`, `date.fromisoformat("2026-11-20")`,
  `.isoformat()`, `.year` / `.month`, `.weekday()` (Monday is 0), `date - timedelta(days=30)`, comparing dates with `<` / `>=`.
- `str.startswith("--")`, `str.strip()` (removes spaces at both ends).
- Packages: a folder `src/mailroom/` with `__init__.py` is a package; each `.py` in it is a
  module, imported as `from mailroom.subscribers import count_emails`. `[project.scripts]`
  in `pyproject.toml` makes `uv run mailroom` call `mailroom.commands:main`.
- A `"""docstring"""` at the top of a module says what the module is for.
- pytest: test files `tests/test_*.py`, functions `def test_<behavior>() -> None:`
  with plain `assert`; `uv run pytest` finds and runs them all and names any that fail.
  Config in `pyproject.toml` (`testpaths = ["tests"]`, `pythonpath = ["."]`).

**Taught in session, 2026-11-30** (lesson: `learn/classes.py`)
- `@dataclass` (from `dataclasses`): a record with named, typed fields; `Cup("sencha", 3)`,
  read with `cup.tea`. A decorator (`@...` above a class) writes `__init__` for us.
- A plain `class` with `__init__(self, ...)`, attributes `self.name`, and methods
  `def method(self, ...)`; `self` is the object the method was called on. A method may
  return a new object of its own class (`-> Issue`).
- `str.replace(old, new)` (gives a new str), `"a" in "cat"` (substring test),
  `text.split()` (split on any spaces/newlines), `"\n".join(lines)`, `not`.
- Exit codes (lesson: `learn/exit_codes.py`): `sys.exit(code)` ends the program and hands
  `code` to the shell (`echo $?`); 0 = it worked, 1 = something went wrong.
- Emoji (lesson: `learn/emoji_width.py`): `import unicodedata`, `unicodedata.east_asian_width(char)`
  ("W"/"F" = drawn 2 wide); `for char in text` gives one code point at a time; `"\u200d"` writes a
  character by its number; `pass` (do nothing); `"🍵" * 10` repeats a str.

## 5. NOT yet allowed (teach first)

These have **not** been covered. Do not use them in code the learner will read:

- Writing files, CSV module (13.8 beyond plain reading), time zones and `datetime.datetime`, reading tracebacks
  deliberately (13.10). (pytest from 13.11 is taught: see section 4.)
- Importing other standard-library or third-party modules (only `sys`, `datetime`, `dataclasses`, `unicodedata` and `from mailroom import ...` are taught).
- f-strings and `.format()` (use `+` and `str(...)` for now).
- Raising exceptions, catching broad errors (`except Exception`), `finally`. (`sys.exit` is taught: see section 4.)
- `TypedDict`, `NamedTuple`, enums, inheritance. (Classes and `@dataclass` are taught: see section 4.)
- Tuples as a deliberate data structure, sets, `*args` / `**kwargs`, decorators other than `@dataclass`,
  generators, `async`.
- Third-party packages (pyright and pytest as dev tools are the only dependencies).
- pytest fixtures, `parametrize`, `raises`, conftest.py, mocking.

**If something new is genuinely needed:** stop and **teach the concept first**
using PRIMM-AI+ — a tiny standalone example, ask the learner to predict, run it,
investigate, then modify. Only after the learner says they understand it, use it
in the project and add it to section 4 with a note ("taught in session, <date>").

## 6. Coding conventions

- Python 3.14, managed by `uv`. Never use `pip` directly; add packages with `uv add`.
- Every variable that is not obvious, every parameter and every return value has a type hint.
- `uv run pyright` must report **0 errors** before any commit.
- **Project layout: a package under `src/mailroom/`, one module per job.**
  | Module | Job |
  |---|---|
  | `subscribers.py` | Subscribers and dates: the `Subscriber` dataclass, `parse_subscribers`, count, report, date windows, next send |
  | `issue.py` | The issue (one newsletter): the `Issue` class (subject, preview, body, links, `personalize`), `parse_issue`, `read_issue`. Issue files live in `issues/` |
  | `checks.py` | Checks on an issue (`check_subject`; each returns a list of problems) and the `check` command's report (`issue_check_report`, `issue_check_report_for_file`) |
  | `tray.py` | The morning mail tray: routing and postage (milestones 4–5) |
  | `commands.py` | The command line: `uv run mailroom ...` (`main()`) |
  `tests/` holds the pytest tests; each test file imports from the module it tests.
- **One module per job. Only the commands module prints.** Every other module
  returns values (often a `list[str]` of lines) and `commands.py` prints them.
  `commands.py` is also the only place that calls `date.today()`: `main()` passes it to
  `run(command_words, today)`, which prints and returns the exit code; `main()` hands that to `sys.exit`.
- **What a "character" means (learner's decision, 2026-11-30): screen width.** The Subject
  limit (50) counts with `subject_width`: a letter or space is 1, an emoji is 2 however many
  code points it is made of (🍵 = 2, 👍🏽 = 2, 👨‍👩‍👧 = 2). Never use `len()` to measure text a reader sees.
- **Exit codes:** 0 when it worked; 1 for a missing file, a bad option, or `check` finding problems.
- **Pass `Subscriber` and `Issue` objects around, never raw rows or raw text.** Raw text
  is turned into objects in exactly one place (`parse_subscribers`, `parse_issue`);
  every other function takes the objects (`count_emails(subscribers)`, `check_subject(issue)`).
- New job → new module. Don't put unrelated functions together to save a file.
- **The checks are now tests** (pytest, `tests/test_*.py`). `checks.py` is gone:
  wherever an old instruction says `uv run python checks.py`, run `uv run pytest` instead.
  One test per behavior, and each test is named for the behavior it checks
  (`test_joined_exactly_30_days_ago_counts`, not `test_dates_2`). A test function
  is `def test_<behavior>() -> None:` with a plain `assert` inside.
- Write the test first, see it fail, then write the code.
- **The learner decides the test cases and their answers. Never change an expected
  answer to make a test pass.** If a test fails, fix the code. If an answer looks
  wrong, stop and tell the learner why; only they may change it.
- Money in integer cents; names say the unit (`amount_cents`).
- **Never read today's date inside the logic. Pass the run date in.** Functions take a
  `run_date: date` parameter; only the `if __name__ == "__main__":` command-line block
  may call `date.today()`. This keeps every date function testable with fixed dates.
- Small functions with clear names. Prefer readable over clever.
- Explain any non-obvious line with a short comment in plain English.

## 7. Workflow for the agent

1. Ask for approval before running commands or editing files (the learner
   keeps the agent in "ask before acting" mode).
2. In development mode, build and run directly, then explain. In learning mode
   (a new concept), ask the learner to **predict** first and do not show the output.
3. Make the smallest change that does the job.
4. **When something breaks, show the learner the full error, exactly as printed,
   before changing anything.** No fix, no edit and no retry until they have seen it.
5. After a change: `uv run pytest`, `uv run pyright`, and try the command you changed with `uv run mailroom ...`.
6. Commit with a short, clear message describing what was learned or built.
   Push to `origin main` when the learner asks.

## 8. Progress log

| Date | Lesson | What we did |
|---|---|---|
| 2026-11-28 | 13.7 | Project created with `uv` (Python 3.14), strict pyright, this AGENTS.md, GitHub repo. `main.py` prints a greeting using a typed function. |
| 2026-11-28 | 13.7 | Theme agreed: company mailroom. Learner skipped milestones 1–3 (basics feel solid) and starts at milestone 4. Predict exercise written in `mailroom.py`. |
| 2026-11-28 | 13.7 | Learner chose development mode (PRIMM-AI+ skipped for building; still used to teach new concepts). Milestone 4 done: `route` and `postage_due_cents` with 11 asserts. Known limitation: `route("Package")` goes to Front Desk because matching is case-sensitive; fixing it needs `.lower()`, which is not taught yet. |
| 2026-11-28 | 13.7 | Milestone 5 done: tray is `list[dict[str, str]]` (numbers stored as text, converted with `int(...)` so every record has one value type; mixed-type records need concepts not yet taught). `route` now takes a routing table. Added `count_by_department`, `urgent_items`, `heaviest_first`, `total_postage_due_cents`, 25 asserts and a printed morning summary. An assert caught a hand-math error in the expected postage total (120 vs real 340). |
| 2026-11-28 | 13.7 | Subscribers: tests written first in `check.py` (str type, 24 emails, 8 daily-drinkers) and seen failing; file reading taught with `learn/read_file.py`; then `read_subscribers`, `subscriber_rows`, `count_emails`, `count_group_rows` added to `mailroom.py`. All checks pass. |
| 2026-11-28 | 13.7 | Split into three files: `mailroom.py` (data + functions, no output), `check.py` (all 28 checks), `main.py` (morning summary). Importing `mailroom` no longer prints anything. |
| 2026-11-28 | 13.7 | Renamed `check.py` to `checks.py`. Added `subscriber_groups`, `subscriber_report` (checks written first and seen failing) and a `subscribers` command: `uv run mailroom.py subscribers` prints the total (24) and each group (8 each). Taught `sys.argv`, `__name__ == "__main__"`, `.append`, `in`. |
| 2026-11-28 | 13.7 | `subscribers` command takes an optional file: `uv run mailroom.py subscribers [file]`, via `choose_subscribers_file` (3 checks written first). Lesson: a function named `subscribers_path` clashed with a variable of the same name in `checks.py` (`TypeError: 'str' object is not callable`), so it was renamed. A missing file still crashes with `FileNotFoundError`; a friendly message needs `try`/`except`, not taught yet. |
| 2026-11-28 | 13.7 | Friendly missing-file message: `subscriber_report_for_file` catches `FileNotFoundError` and returns "Could not find the file: ..." (2 checks written first). Taught `try`/`except`. The command still exits with code 0 on a missing file; a non-zero exit code needs `sys.exit`, not taught yet. |
| 2026-11-28 | 13.7 | Dates (checks first, 21 new): `joined_within_days` (run date minus N days up to the run date, both ends included; 7 for 2026-11-20), `next_send_date` (first Monday of next month; 2026-12-07, 2027-01-04), `option_value`, `choose_run_date`, `plain_words`. Commands `subscribers --since-days N` and `next-send`, both with `--run-date`. Rule added: never read today's date inside the logic. A badly typed date or number (e.g. `--run-date 2026-13-01`) still crashes with `ValueError`. |
| 2026-11-28 | 13.7 | Checks moved to pytest: the 58 asserts in `checks.py` became 54 tests in `tests/` (`test_mail_tray.py`, `test_subscribers.py`, `test_dates.py`, `test_command_line.py`), one per behavior, each named for it; the 5 report-line asserts became one test. `checks.py` deleted. All 54 pass. |
| 2026-11-28 | 13.7 | Date test run used the old `uv run python checks.py` (file deleted, so it failed). Stale `checks.py` mentions in code comments fixed; AGENTS.md now maps the old command to `uv run pytest`. |
| 2026-11-29 | 13.7 | `check_subject(issue_text)` returns a list of problems (empty = fine): missing Subject line, empty (spaces count as empty), longer than 50 characters. Learner's 6 cases written first in `tests/test_subject.py` and seen failing (4 failed, 2 passed against the stub); character counts 27/50/51 verified; answers unchanged. Rule added: the learner decides test cases and answers. |
| 2026-11-29 | 13.7 | Turned Mailroom into a package `src/mailroom/` (subscribers, issue, checks, tray, commands); `uv run mailroom` replaces `uv run mailroom.py`. Move only: all 27 functions/data identical (checked by comparing code trees); old `__main__` block became `commands.main()`, with usage text updated to the new command. Tests: only import lines changed; 60 pass. Deleted `mailroom.py` and unused `main.py`. Learner chose: `check_subject` in `checks.py`, `issue.py` empty for now, mail tray in its own `tray.py`. Rule added: one module per job; only the commands module prints. |
| 2026-11-30 | 13.7 | `Subscriber` dataclass and `Issue` class (taught with `learn/classes.py`). Learner's cases written first in `tests/test_issue.py` (issue-01 has one link; `personalize("Ayesha")` fills `{{first_name}}`, leaves `{{unsubscribe_url}}`) and seen failing with 4 collection errors. Existing tests now pass objects in (`parse_subscribers(...)`, `parse_issue(...)`); no expected answer changed. Added `issues/issue-01.md`. 63 pass. Rule added: pass Subscriber and Issue objects around, never raw rows or raw text. Note: a `Subject:` line is now only found in the header at the top of an issue, not anywhere in the body. |
| 2026-11-30 | 13.7 | Issue check command: `uv run mailroom check <issue file>` prints `Subject OK` or each problem; a missing file gives the friendly message. Learner's 3 cases written first in `tests/test_issue_check.py` and seen failing (import error); then `issue_check_report` and `issue_check_report_for_file` added to `checks.py` (it reuses `missing_file_message` from `subscribers.py`). 67 pass. The command still exits with code 0 when problems are found; a non-zero exit needs `sys.exit`, not taught yet. |
| 2026-11-30 | 13.7 | Bad input no longer crashes: `bad_option_message` in `commands.py` checks `--run-date` and `--since-days` before anything runs and returns a friendly 2-line message (`Not a valid date: 2026-13-01` / `Not a whole number of days: thirty`). Learner's 3 cases written first in `tests/test_command_line.py` and seen failing (import error). 70 pass. Still open: exit code is 0 on errors (`sys.exit` not taught); `--since-days -5` is accepted. |
| 2026-11-30 | 13.7 | Exit codes: taught `sys.exit` with `learn/exit_codes.py`. `main()` split into `run(command_words, today) -> int` (prints, returns the code) and `main()` (reads today, calls `sys.exit(run(...))`). Learner's 8 cases written first in `tests/test_exit_codes.py` and seen failing (import error): 0 for good `check`, `subscribers`, `next-send`, and no command; 1 for missing files, a bad option, and `check` on an issue with problems (`tests/issues/no-subject.md`). 78 pass. `check` with no file still exits 0, like the usage text. |
| 2026-11-30 | 13.7 | Emoji decision: the learner chose screen width. Taught `unicodedata` with `learn/emoji_width.py`. `subject_width` in `checks.py` counts a letter 1 and an emoji 2 (skin tones, invisible markers and joined parts add 0); `check_subject` now uses it for the 50 limit. Learner's 8 cases written first in `tests/test_subject_width.py` and seen failing (import error): 🍵/👍🏽/👨‍👩‍👧 = 2, "Tea time 🍵" = 11, ten 🍵 = 20, 25 🍵 fine, 26 🍵 too long. Old 50/51-letter cases unchanged and still pass. 86 pass. Limits: the message still says "characters"; flags (🇵🇰) and keycaps are not handled specially. |
| 2026-11-30 | 13.7 | Milestone 8 started: `learn/break_it.py` has 7 deliberate breaks using real Mailroom code (routing table, subscriber lines, run date as text, European date, file-name typo, wrong field, variable typo) and a how-to-read-a-traceback guide. The learner predicts the error type and line for each, then runs it. Already done earlier: the run-date-as-text test (pyright and pytest both caught it). Mark ✅ when the learner has done all 7. |

## 9. Commands cheat sheet

```bash
uv run pytest             # run all tests
uv run pytest -v          # list every test by name with PASSED/FAILED
uv run mailroom subscribers   # subscriber total and count per group
uv run mailroom subscribers other.csv   # same report for another file
uv run mailroom subscribers --since-days 30 [--run-date 2026-11-20]   # joined recently
uv run mailroom next-send [--run-date 2026-11-20]   # first Monday of next month
uv run mailroom check issues/issue-01.md   # check an issue: "Subject OK" or its problems
echo $?                   # exit code of the last command: 0 = worked, 1 = went wrong
uv run pyright            # type check (strict)
uv run python learn/break_it.py 1   # milestone 8: predict, then break it on purpose
uv add --dev <tool>       # add a development tool
git status                # what changed?
git add -A && git commit -m "message"
git push
```

## 10. Roadmap

Milestones map to lessons. Status: ⬜ not started · 🟡 in progress · ✅ done · ⏭ skipped.

| # | Lesson | Build | Status |
|---|---|---|---|
| 1 | 13.3 | One mail item as typed variables (`sender`, `department`, `kind`, `weight_grams`, `postage_cents`) | ⏭ |
| 2 | 13.4 | Route an item with `if/elif/else`; loop over a few items | ⏭ |
| 3 | 13.5 | Problem mail: empty sender/department → "Unsorted"; postage due; process tray with `while` | ⏭ |
| 4 | 13.6 | Functions with contracts: `route(kind) -> str`, `postage_due_cents(weight_grams, paid_cents) -> int`, checked with `assert` | ✅ |
| 5 | 13.7 | Full tray as `list[dict[...]]`, routing table `dict[str, str]`, counts per department, filter urgent, sort by weight | ✅ |
| 6 | 13.8 | Read data from a text file: `data/subscribers.csv` (read, count emails, count group rows), tested in `tests/test_subscribers.py` | ✅ |
| 7 | 13.9 | Dates: subscribers joined in the last N days; next send = first Monday of next month; `--run-date` option | ✅ |
| 8 | 13.10 | Break it on purpose; read the errors: `learn/break_it.py` (7 breaks: KeyError … NameError), predict type and line, then run | 🟡 |
| 9 | 13.11 | Move asserts to pytest; work test-first (TDG) | ✅ |

**Postage rule used in the project (made up for learning):** 60 cents covers up
to 20 grams; every gram above 20 costs 2 more cents. Postage due is never negative.
