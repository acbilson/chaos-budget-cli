# chaos-budget-cli

A small interactive Python CLI for cleaning up Beancount journal transactions marked with unknown accounts.

The package installs a `journal_cli` command. When run, it scans a journal for postings such as `Expenses:Unknown`, lets you navigate between unknown transactions, add account matching rules, apply rules across the journal, and save the updated journal.

## Install locally

From the repo root:

```bash
cd /Users/alexbilson/source/chaos-budget-cli

python3 -m venv venv
source venv/bin/activate

pip install -e .
```

You can also use the included `Justfile` shortcut:

```bash
just install
```

That runs:

```bash
pip3 install -e .
```

The project currently has no declared third-party Python dependencies.

## Run

After installing:

```bash
journal_cli
```

Or run it directly without installing:

```bash
python3 -m journal_cli
```

When the CLI starts, it prompts:

```text
Enter the journal file path (defaults to journal.beancount):
```

Press Enter to use the repo's `journal.beancount`, or enter another `.beancount` file path.

## CLI controls

Once a journal is loaded, the CLI displays the current unknown transaction and accepts these commands:

```text
n: next transaction
p: previous transaction
a: add a new account rule
r: run all rules
s: save journal
q: quit
```

## Local file behavior

`account_rules.json` is read from and written to the current working directory. To use the rules file included in this repo, run the CLI from:

```bash
/Users/alexbilson/source/chaos-budget-cli
```

The default journal path, `journal.beancount`, is also resolved relative to the current working directory.

## Smoke test

To confirm the CLI starts and can read the default journal:

```bash
printf '\nq\n' | python3 -m journal_cli
```

This accepts the default journal path and immediately quits after the first prompt.
