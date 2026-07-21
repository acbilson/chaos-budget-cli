from .constants import TRANSACTION_PATTERN, POSTING_PATTERN, POSTING_REGEX


class Posting:
    def __init__(self, account: str, amount: float, currency: str = "USD"):
        self.account = account
        self.amount = amount
        self.currency = currency

    def to_line(self):
        return f"  {self.account}                {self.amount} {self.currency}"

    @classmethod
    def from_line(cls, line: str):
        match = POSTING_PATTERN.match(line)
        if not match:
            raise ValueError(f"Invalid posting line: {line}")
        parts = match.groups()
        return cls(parts[0], float(parts[1]))


class Transaction:
    def __init__(
        self, date: str, status: str, payee: str | None, desc: str, postings: list[str]
    ):
        self.date = date
        self.status = status
        self.payee = payee
        self.desc = desc
        self.postings = [Posting.from_line(p) for p in postings]

    def to_lines(self):
        optional_payee = f'"{self.payee}"' if self.payee else ""
        return f'{self.date} {self.status} {optional_payee} "{self.desc}"' + "\n".join(
            [p.to_line() for p in self.postings]
        )

    @classmethod
    def from_lines(cls, line: str, postings: list[str]):
        match = TRANSACTION_PATTERN.match(line)
        if not match:
            raise ValueError(f"Invalid posting line: {line}")
        parts = match.groups()
        if parts[3]:
            return cls(parts[0], parts[1], parts[2], parts[3], postings)
        else:
            return cls(parts[0], parts[1], None, parts[2], postings)


def get_transaction(lines, current_index) -> Transaction:
    posting_lines = []
    for line in lines[current_index+1:]:
        if POSTING_REGEX.match(line):
            posting_lines.append(line)
        else:
            break
    return Transaction.from_lines(lines[current_index], posting_lines)
