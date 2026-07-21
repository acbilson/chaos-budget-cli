import readline
from .rules import AccountRule, AccountMatchRule

class SimpleCompleter:
    def __init__(self):
        self.options = []

    def set_options(self, options):
        self.options = sorted(options)

    def clear_options(self):
        self.options = []

    def complete(self, text, state):
        if state == 0:
            if text:
                self.matches = [s for s in self.options if s and s.startswith(text)]
            else:
                self.matches = self.options[:]

        try:
            return self.matches[state]
        except IndexError:
            return None


def get_matches(account_rules: list[AccountRule]) -> list[AccountMatchRule]:
    return _flatten([rule.matches for rule in account_rules])


def configure_autocomplete() -> SimpleCompleter:
    # allow colon and dash as word delimiters
    delims = readline.get_completer_delims()
    readline.set_completer_delims(delims.replace(':', '').replace('-', ''))

    completer = SimpleCompleter()
    readline.set_completer(completer.complete)
    readline.parse_and_bind("tab: complete")
    return completer


def _flatten(lst):
    return [item for sublist in lst for item in sublist]
