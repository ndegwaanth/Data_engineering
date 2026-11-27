#!/usr/bin/env python
# coding: utf-8

# In[13]:


import pandas as pd
import numpy as np
import click
from pathlib import Path


# In[14]:


path = Path("data") / "DATEWISE-AUG-NOV-CRATES.xlsx"
df = pd.read_excel(path)
df.head()


# In[15]:


df.info()


# In[17]:


from sqlalchemy import create_engine
from tqdm.auto import tqdm


# In[ ]:


import click
import pandas as pd
from sqlalchemy import create_engine
from tqdm import tqdm

@click.command()
@click.option('--pg-user', default='anthony', help='Postgres user')
@click.option('--pg-pass', default='sucess', help='PostgreSQL password')
@click.option('--pg-host', default='localhost', help='PostgreSQL host')
@click.option('--pg-port', default=5432, type=int, help='PostgreSQL port')
@click.option('--pg-db', default='crates', help='PostgreSQL database name')
@click.option('--pg-target-table', default='august-crates', help='Target table')
@click.option('--path', required=True, help='Path to the Excel file')
def run(pg_user, pg_pass, pg_host, pg_port, pg_db, pg_target_table, path):
    # Database Connection using Click variables
    conn_str = f'postgresql+psycopg://{pg_user}:{pg_pass}@{pg_host}:{pg_port}/{pg_db}'
    engine = create_engine(conn_str)

    # Load the Excel file (read_excel does not support chunksize natively)
    df = pd.read_excel(path)

    # Getting the DDL schema
    print(f"Getting the SQL schema created for {pg_target_table} table")
    print("=" * 70)
    print(
        pd.io.sql.get_schema(
            df,
            name=pg_target_table,
            con=engine
        )
    )
    print("=" * 70)

    # Creating the table
    print(f"Creating the table: {pg_target_table}")
    print("=" * 70)
    df.head(n=0).to_sql(
        name=pg_target_table,
        con=engine,
        if_exists='replace',
        index=False
    )
    print("=" * 70)

    # Ingesting dataset into Postgres in manual chunks
    print(f"Ingesting dataset into {pg_target_table} in the {pg_db} database")
    print("=" * 70)
    chunksize = 1000
    for i in tqdm(range(0, len(df), chunksize)):
        df_chunk = df.iloc[i:i + chunksize]
        df_chunk.to_sql(
            name=pg_target_table,
            con=engine,
            if_exists='append',
            index=False
        )
        print(f"Successfully inserted chunk of size: {len(df_chunk)}")

if __name__ == '__main__':
    run()

