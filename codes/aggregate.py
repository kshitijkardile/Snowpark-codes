from snowflake.snowpark import Session
from snowflake.snowpark.functions import *

connection_parameters = {
    "account": "HRVGSYY-UU67068",
    "user": "KSHITIJKARDILE1998",
    "password": "zm8EK4tU4bW6bp4",
    "role": "ACCOUNTADMIN",
    "warehouse": "COMPUTE_WH",
    "database": "TEST",
    "schema": "PUBLIC"
}

session = Session.builder.configs(connection_parameters).create()

sales_table = session.table('test.public.sales')

sales_table.show()

sales_table.select(
    count('*')
).show()

sales_table.select(
    sum('quantity')
).show()

sales_table.select(
    avg('unit_price')
).show()

# group by function

sales_table.group_by("region").agg(
    sum("quantity").alias("total_quantity")
).show()

sales_table.group_by(
    "REGION",
    "CATEGORY"
).agg(
    sum("QUANTITY").alias("TOTAL_QUANTITY")
).show()

# join table 

country_df = session.table('test.public.countries')
user_addr_df = session.table('test.public.user_address')

country_df.join(
    user_addr_df,
    country_df['country_code'] == user_addr_df['country_code'],
    'inner'
).show()

country_df.join(
    user_addr_df,
    country_df['country_code'] == user_addr_df['country_code'],
    'inner'
).select(
    col('COUNTRY_NAME')
).show()