from pathlib import Path

import duckdb

project_root = Path(__file__).resolve().parents[1]
raw_folder = project_root / "data" / "raw" / "berka-dataset-master"
database_file = project_root / "data" / "bank.duckdb"

expected_rows = {
    "account": 4_500,
    "card": 892,
    "client": 5_369,
    "disp": 5_369,
    "district": 77,
    "loan": 682,
    "order": 6_471,
    "trans": 1_056_320,
}

with duckdb.connect(str(database_file)) as con:
    # Save the eight tables together, once every count passes.
    con.execute("BEGIN TRANSACTION")
    con.execute("CREATE SCHEMA IF NOT EXISTS raw")

    for table_name, expected in expected_rows.items():
        source_file = raw_folder / f"{table_name}.asc"
        table = f'raw."{table_name}"'

        con.execute(
            f"""
            CREATE OR REPLACE TABLE {table} AS
            SELECT *
            FROM read_csv(?, delim=';', header=true, all_varchar=true)
            """,
            [str(source_file)],
        )

        actual = con.execute(f"SELECT COUNT(*) FROM {table}").fetchone()[0]
        if actual != expected:
            raise ValueError(f"{table}: expected {expected:,} rows, found {actual:,}")

        print(f"{table_name:10} {actual:>10,} rows")

    con.execute("COMMIT")
    print("All eight tables saved to data/bank.duckdb")
