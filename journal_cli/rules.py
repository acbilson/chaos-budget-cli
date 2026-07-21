class AccountMatchRule:
    def __init__(self, account: str, payee: str, patterns: list[str]):
        if not account:
            raise ValueError("Account must be provided to add an account match rule.")
        if not payee:
            raise ValueError("Payee must be provided to add an account match rule.")
        if not patterns or len(patterns) == 0:
            raise ValueError("Patterns must be provided to add an account match rule.")

        self.account = account
        self.payee = payee
        self.patterns = patterns

    def __repr__(self):
        return f"AccountMatchRule(account={self.account}, payee={self.payee}, patterns={self.patterns})"

    def to_dict(self):
        return {"account": self.account, "payee": self.payee, "patterns": self.patterns}

    @classmethod
    def from_dict(cls, data: dict):
        return cls(data["account"], data["payee"], data["patterns"])


class AccountRule:
    def __init__(self, account_key: str, matches: list[dict] | None):
        if not account_key:
            raise ValueError("Account key must be provided to add an account rule.")

        self.account_key = account_key
        self.matches = (
            [AccountMatchRule.from_dict(m) for m in matches] if matches else []
        )

    def __repr__(self):
        return (
            f"AccountRule(account_key={self.account_key}, matches={len(self.matches)})"
        )

    def to_dict(self):
        return {
            "account_key": self.account_key,
            "matches": [m.to_dict() for m in self.matches],
        }

    @classmethod
    def from_dict(cls, data: dict):
        return cls(data["account_key"], data["matches"])

    def add_match(self, match: AccountMatchRule):
        self.matches.append(match)
