from setuptools import setup

setup(
    name='journal_cli',
    version='1.1.0',
    packages=['journal_cli'],
    author="Alex bilson",
    author_email="acbilson@gmail.com",
    description="A simple CLI to handle journal automata",
    keywords="ledger-cli beancount",
    entry_points={
        'console_scripts': [
            'journal_cli = journal_cli.__main__:main'
        ]
    })
