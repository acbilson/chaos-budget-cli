import os
import json
from .rules import AccountRule


def read_lines(file_path: str) -> list:
    with open(file_path, "r") as file:
        return file.readlines()


def save_account_rules(account_rules: list[AccountRule]):
    with open("account_rules.json", "w+") as f:
        json.dump([r.to_dict() for r in account_rules], f, indent=2)


def load_account_rules() -> list[AccountRule]:
    if not os.path.exists("account_rules.json"):
        return []
    with open("account_rules.json", "r") as f:
        return [AccountRule.from_dict(l) for l in json.load(f)]
