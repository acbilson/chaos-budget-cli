import re

# regexs are used for identifying the types of lines
DATE_REGEX = re.compile(r"\d{4}-\d{2}-\d{2}\s[\*!]\s")
POSTING_REGEX = re.compile(r"\s*\w+:\w+")
UNKNOWN_REGEX = re.compile(r"\s*\w*:Unknown\s")

# Patterns are used for parsing lines into objects
TRANSACTION_PATTERN = re.compile(
    r'^(\d{4}-\d{2}-\d{2})\s*([\*!])\s*"([^"]*)"(?:\s*"([^"]*)")?(?:\s*;.*)?$'
)
POSTING_PATTERN = re.compile(r"^\s+([\w:-]*)\s+([\d-]*\.\d{2})\s+([A-Z]{3})*$")
