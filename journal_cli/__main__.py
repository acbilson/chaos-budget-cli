from . import operations as ops
from . import file_io as io
from .constants import UNKNOWN_REGEX
from .transactions import get_transaction


def find_unknown_indices(lines):
    unknown_indices = []
    for i, line in enumerate(lines):
        if line.startswith("\n"):
            continue
        if UNKNOWN_REGEX.match(line):
            # sets to previous line since it's the transaction line
            unknown_indices.append(i - 1)
    return unknown_indices


def main():
    file_path = input("Enter the journal file path (defaults to journal.beancount): ")

    if not file_path:
        file_path = "journal.beancount"

    # loads file and account rules into memory
    lines = io.read_lines(file_path)
    account_rules = io.load_account_rules()
    unknown_indices = find_unknown_indices(lines)

    if not unknown_indices:
        print(f"No transaction postings are marked unknown in {file_path}.")
        return

    # start at the first unknown line
    current_index = unknown_indices[-1]
    current_transaction = get_transaction(lines, current_index)
    ops.display_lines(lines, current_index, unknown_indices)

    operations = {
        "n": lambda: ops.move_previous(current_index, unknown_indices),
        "p": lambda: ops.move_next(current_index, unknown_indices),
        "a": lambda: ops.add_account_rule(account_rules, current_transaction),
        "r": lambda: ops.run_all_rules(account_rules, lines),
        "s": lambda: ops.save_journal(file_path, lines),
    }

    while True:
        user_input = input(
            "'n' next transaction, 'p' previous transaction\n'a' add a new account rule, 'r' run all rules\n's' save journal, 'q' to quit: "
        )
        if user_input.lower() == "q":
            break
        elif user_input.lower() in operations:
            if user_input.lower() == "a":
                run_rule, rule = operations[user_input.lower()]()
                if run_rule:
                    lines = ops.run_all_rules([rule], lines)
                # reloads account rules
                account_rules = io.load_account_rules()
            elif user_input.lower() == "r":
                # sets in-memory lines to the new values after running all rules
                lines = operations[user_input.lower()]()
            elif user_input.lower() == "s":
                # saves the journal to the file path
                operations[user_input.lower()]()
            else:
                current_index = operations[user_input.lower()]()
                current_transaction = get_transaction(lines, current_index)
                ops.display_lines(lines, current_index, unknown_indices)
        else:
            print("Invalid input. Please try again.")


if __name__ == "__main__":
    main()
