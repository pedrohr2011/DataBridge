# DataBridge

DataBridge validates, cleans, and prepares messy spreadsheet data for PostgreSQL or Supabase migrations.

## Problem

Operational systems often start in Excel: duplicated customers, inconsistent status labels, empty required fields, and phone numbers in many formats. DataBridge gives a repeatable migration gate before that data reaches a database.

## Demo Flow

```bash
python -m databridge.cli examples/customers.csv --report report.md
```

The command reads a CSV file, validates it against the default customer schema, and writes a Markdown data quality report.

## Architecture

- `schema.py` defines field rules.
- `normalizers.py` standardizes common business fields.
- `validator.py` checks required and unique values.
- `reporter.py` converts validation results into recruiter-readable Markdown.
- `cli.py` provides a practical local workflow.

## Tech Stack

Python 3.14, standard library modules, unittest, CSV fixtures, and a structure that can be extended with Pandas, FastAPI, SQLAlchemy, and PostgreSQL.

## Local Setup

```bash
cd DataBridge
python -m unittest discover -s tests -v
```

## What This Demonstrates

- Data cleaning and validation
- Migration thinking for legacy spreadsheets
- SQL/Supabase-ready data preparation
- Small, testable Python modules
- Technical documentation for business-facing data work

## Roadmap

- Add XLSX support.
- Add PostgreSQL insert adapters.
- Add configurable schema files.
- Add FastAPI upload endpoint.

See also: [Portuguese README](README.pt-BR.md).
