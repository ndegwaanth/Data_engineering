import re

import click
import pandas as pd
from sqlalchemy import create_engine
from tqdm import tqdm


def table_name_for_sheet(base_table, sheet_name):
    sheet_suffix = re.sub(r'[^a-z0-9]+', '_', sheet_name.lower()).strip('_')
    return f'{base_table}_{sheet_suffix}'


@click.command()
@click.option('--pg-user', default='anthony', help='Postgres user')
@click.option('--pg-pass', default='sucess', help='PostgreSQL password')
@click.option('--pg-host', default='localhost', help='PostgreSQL host')
@click.option('--pg-port', default=5432, type=int, help='PostgreSQL port')
@click.option('--pg-db', default='crates', help='PostgreSQL database name')
@click.option('--pg-target-table', default='august-crates', help='Target table')
@click.option(
    '--path',
    required=True,
    type=click.Path(exists=True, dir_okay=False, readable=True),
    help='Path to the Excel file',
)
def run(pg_user, pg_pass, pg_host, pg_port, pg_db, pg_target_table, path):
    # Database Connection using Click variables
    conn_str = f'postgresql+psycopg://{pg_user}:{pg_pass}@{pg_host}:{pg_port}/{pg_db}'
    engine = create_engine(conn_str)

    with pd.ExcelFile(path) as workbook:
        for sheet_name in workbook.sheet_names:
            table_name = table_name_for_sheet(pg_target_table, sheet_name)
            df = pd.read_excel(workbook, sheet_name=sheet_name)

            print(f"Getting the SQL schema created for {table_name} table")
            print("=" * 70)
            print(pd.io.sql.get_schema(df, name=table_name, con=engine))
            print("=" * 70)

            print(f"Creating the table: {table_name}")
            print("=" * 70)
            df.head(n=0).to_sql(
                name=table_name,
                con=engine,
                if_exists='replace',
                index=False
            )
            print("=" * 70)

            print(f"Ingesting dataset into {table_name} in the {pg_db} database")
            print("=" * 70)
            chunksize = 1000
            for i in tqdm(range(0, len(df), chunksize)):
                df_chunk = df.iloc[i:i + chunksize]
                df_chunk.to_sql(
                    name=table_name,
                    con=engine,
                    if_exists='append',
                    index=False
                )
                print(f"Successfully inserted chunk of size: {len(df_chunk)}")

if __name__ == '__main__':
    run()

