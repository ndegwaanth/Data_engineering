#!/usr/bin/env python
# coding: utf-8

# In[7]:


import pandas as pd
import matplotlib as plt
import numpy as np
from pathlib import Path
import warnings

warnings.filterwarnings('ignore')


# In[8]:


path = Path("data") / "yellow_tripdata_2021-01.csv"
df = pd.read_csv(path)
df.head()


# In[9]:


df.dtypes


# In[10]:


df.shape


# In[11]:


# Converting the data types
dtype = {
    "VendorID": "Int64",
    "passenger_count": "Int64",
    "trip_distance": "float64",
    "RatecodeID": "Int64",
    "store_and_fwd_flag": "string",
    "PULocationID": "Int64",
    "DOLocationID": "Int64",
    "payment_type": "Int64",
    "fare_amount": "float64",
    "extra": "float64",
    "mta_tax": "float64",
    "tip_amount": "float64",
    "tolls_amount": "float64",
    "improvement_surcharge": "float64",
    "total_amount": "float64",
    "congestion_surcharge": "float64"
}

parse_dates = [
    "tpep_pickup_datetime",
    "tpep_dropoff_datetime"
]


# In[12]:


df = pd.read_csv(
    path,
    nrows=100,
    dtype=dtype,
    parse_dates=parse_dates
)

df.head()


# In[13]:


df.dtypes


# # Creating a Database Connection

# In[14]:


from sqlalchemy import create_engine
engine = create_engine(
    'postgresql+psycopg://anthony:anthony@localhost:5432/yello_taxi'
)


# # Get The DDL Schema created

# In[15]:


print(pd.io.sql.get_schema(
    df,
    name='yellow_taxi_data',
    con=engine
))


# # Create the table
# * head(n=0) ensure no data is inserted at the moment

# In[16]:


df.head(n=0).to_sql(
    name='yellow_taxi_data',
    con=engine,
    if_exists='replace'
)


# # Ingesting data in Chunk Now

# In[21]:


from tqdm.auto import tqdm

df_iter = pd.read_csv(
    path,
    dtype=dtype,
    parse_dates=parse_dates,
    iterator=True,
    chunksize=100000
)

for df_chunk in tqdm(df_iter):
    df_chunk.to_sql(
        name='yellow_taxi_data',
        con=engine,
        if_exists='append'
    )
    print(f"Successfully Inserted data into the postgres databale with a length of {len(df_chunk)}")

