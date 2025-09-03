# demo-properties

[![PyPI](https://img.shields.io/pypi/v/demo-properties.svg)](https://pypi.org/project/demo-properties/)
[![Changelog](https://img.shields.io/github/v/release/topiaruss/demo-properties?include_prereleases&label=changelog)](https://github.com/topiaruss/demo-properties/releases)
[![Tests](https://github.com/topiaruss/demo-properties/workflows/Test/badge.svg)](https://github.com/topiaruss/demo-properties/actions?query=workflow%3ATest)
[![License](https://img.shields.io/badge/license-Apache%202.0-blue.svg)](https://github.com/topiaruss/demo-properties/blob/main/LICENSE)

demo property classes for the DJP demo

## Installation

First configure your Django project [to use DJP](https://djp.readthedocs.io/en/latest/installing_plugins.html).

Then install this plugin in the same environment as your Django application.
```bash
pip install demo-properties
```
## Usage

Usage instructions go here.

## Development

To set up this plugin locally, first checkout the code. Then create a new virtual environment:
```bash
cd demo-properties
python -m venv venv
source venv/bin/activate
```
Now install the dependencies and test dependencies:
```bash
pip install -e '.[test]'
```
To run the tests:
```bash
python -m pytest
```
