import os
import re
import json
from .autocomplete import configure_autocomplete, get_matches
from . import file_io as io
from .constants import DATE_REGEX, UNKNOWN_REGEX, TRANSACTION_PATTERN
from .transactions import Transaction
from .rules import AccountRule, AccountMatchRule


def add_account_rule(
    account_rules: list[AccountRule], transaction: Transaction
) -> tuple[bool, AccountRule]:
    primary_account = transaction.postings[0].account

    # defines autocomplete options
    matches = get_matches(account_rules)
    accounts = list(set([m.account for m in matches]))
    payees = list(set([m.payee for m in matches]))

    completer = configure_autocomplete()

    completer.set_options(accounts)
    account = input(f"What account should replace {primary_account}? ")

    completer.set_options(payees)
    payee = input("Who will be the payee? ")

    # remove autocomplete options for the rest of the inputs
    completer.clear_options()

    transaction_regex = input(
        "What transaction regex should be the match for this account? "
    )
    amount_regex = input(
        "(Optional) What amount regex should be the match for this account? (Press Enter to skip) "
    )

    account_rule = next(
        (r for r in account_rules if r.account_key == primary_account), None
    )
    if account_rule is None:
        account_rule = AccountRule(primary_account, [])
        account_rules.append(account_rule)

    patterns = []
    patterns.append(transaction_regex)
    if amount_regex:
        patterns.append(amount_regex)

    account_rule_index = account_rules.index(account_rule)
    match = AccountMatchRule(account, payee, patterns)
    account_rules[account_rule_index].add_match(match)
    io.save_account_rules(account_rules)

    print(json.dumps(match.to_dict(), indent=2))
    run_all = input("Would you like to run this rule across all transactions? (y/n)")
    return run_all.lower() == "y", AccountRule(primary_account, [match.to_dict()])


def display_lines(lines, current_index, unknown_indices):
    os.system("clear")
    start = max(0, current_index - 1)
    end = min(len(lines), current_index + 4)
    for i, line in enumerate(lines[start:end], start=start):
        if i in unknown_indices:
            print(f"\033[1m{line.strip()}\033[0m")
        else:
            print(line.strip())


def move_next(current_index, unknown_indices):
    current_index_idx = unknown_indices.index(current_index)
    if current_index_idx < len(unknown_indices) - 1:
        current_index = unknown_indices[current_index_idx + 1]
    return current_index


def move_previous(current_index, unknown_indices):
    current_index_idx = unknown_indices.index(current_index)
    if current_index_idx > 0:
        current_index = unknown_indices[current_index_idx - 1]
    return current_index


def run_all_rules(account_rules: list[AccountRule], lines: list[str]):
    new_lines = []
    skip_next = False
    replaced = False
    replaced_lines = 0

    for index, line in enumerate(lines):
        if skip_next:
            skip_next = False
            continue

        if len(lines) == index + 1:
            new_lines.append(line)
            continue

        trans_line = line
        exp_line = lines[index + 1]

        if not DATE_REGEX.match(trans_line) and not UNKNOWN_REGEX.match(exp_line):
            new_lines.append(line)
            continue

        for rule in account_rules:
            replaced, trans_line, exp_line = _replace_lines(
                trans_line, exp_line, rule.matches, rule.account_key
            )
            if replaced:
                new_lines.append(trans_line)
                new_lines.append(exp_line)
                skip_next = True
                replaced_lines += 1
                break

        if not replaced:
            new_lines.append(line)

    print(
        f"original lines: {len(lines)}\nnew lines:\t{len(new_lines)}\nreplaced lines: {replaced_lines}"
    )
    return new_lines

def _does_not_have_payee(line: str) -> bool:
    return TRANSACTION_PATTERN.match(line).groups()[3] is None

def _replace_lines(
        trans_line: str, exp_line: str, account_match_rules: list[AccountMatchRule], account_key: str
) -> tuple[bool, str, str]:
    replaced = False
    for rule in account_match_rules:
        if _has_pattern([trans_line, exp_line], rule.patterns) and _does_not_have_payee(trans_line):
            trans_line = trans_line.replace("!", f'! "{rule.payee}"')
            exp_line = exp_line.replace(account_key, rule.account)
            replaced = True
    return replaced, trans_line, exp_line


# matches all patterns in a list of lines
def _has_pattern(lines: list[str], patterns: list[str]) -> bool:
    matches = 0
    for l in lines:
        for p in patterns:
            if re.match(p, l):
                matches += 1
    return matches == len(patterns)



def save_journal(file_path: str, lines: list[str]):
    with open(file_path, "w") as f:
        f.writelines(lines)
    print(f"Journal saved to {file_path}")
