# demo-vehicles

[![PyPI](https://img.shields.io/pypi/v/demo-vehicles.svg)](https://pypi.org/project/demo-vehicles/)
[![Changelog](https://img.shields.io/github/v/release/topiaruss/demo-vehicles?include_prereleases&label=changelog)](https://github.com/topiaruss/demo-vehicles/releases)
[![Tests](https://github.com/topiaruss/demo-vehicles/workflows/Test/badge.svg)](https://github.com/topiaruss/demo-vehicles/actions?query=workflow%3ATest)
[![License](https://img.shields.io/badge/license-Apache%202.0-blue.svg)](https://github.com/topiaruss/demo-vehicles/blob/main/LICENSE)

Vehicles for the DJP demo project

## Installation

First configure your Django project [to use DJP](https://djp.readthedocs.io/en/latest/installing_plugins.html).

Then install this plugin in the same environment as your Django application.
```bash
pip install demo-vehicles
```
## Usage

Usage instructions go here.

## Development

To set up this plugin locally, first checkout the code. Then create a new virtual environment:
```bash
cd demo-vehicles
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
