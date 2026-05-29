# Engineering Decisions

## Standard-library first

The first public release uses Python's standard library to keep setup friction low for recruiters. The structure leaves clear extension points for Pandas, FastAPI, SQLAlchemy, and PostgreSQL.

## Reports before inserts

The project prioritizes data quality reports before database writes. That mirrors real migrations, where understanding data quality is safer than pushing bad records into production tables.
