# demo-persons

[![PyPI](https://img.shields.io/pypi/v/demo-persons.svg)](https://pypi.org/project/demo-persons/)
[![Changelog](https://img.shields.io/github/v/release/topiaruss/demo-persons?include_prereleases&label=changelog)](https://github.com/topiaruss/demo-persons/releases)
[![Tests](https://github.com/topiaruss/demo-persons/workflows/Test/badge.svg)](https://github.com/topiaruss/demo-persons/actions?query=workflow%3ATest)
[![License](https://img.shields.io/badge/license-Apache%202.0-blue.svg)](https://github.com/topiaruss/demo-persons/blob/main/LICENSE)

persons for the DJP demo

## Installation

First configure your Django project [to use DJP](https://djp.readthedocs.io/en/latest/installing_plugins.html).

Then install this plugin in the same environment as your Django application.
```bash
pip install demo-persons
```
## Usage

Usage instructions go here.

## Development

To set up this plugin locally, first checkout the code. Then create a new virtual environment:
```bash
cd demo-persons
python -m venv venv
source venv/bin/activate
```
or
```bash
cd demo-persons
uv sync
```
Now install the dependencies and test dependencies:
```bash
pip install -e '.[test]'
```
or
```bash
uv pip install -e '.[test]'
```
To run the tests:
```bash
python -m pytest
```

```bash
uv run pytest
```
