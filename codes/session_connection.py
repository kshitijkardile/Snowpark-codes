from snowflake.snowpark import Session
from snowflake.snowpark.functions import col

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

df = session.table("STUDENTS")

df.show()

countries = session.table('test.public.countries')
countries.show()
countries.collect()

countries.select(col('country_code')).show()

session.sql("show tables").collect()

# Applying filter 
customer_table = session.table('snowflake_sample_data.tpch_sf1.customer')
table_filter = customer_table.filter(col('C_MKTSEGMENT') == 'HOUSEHOLD')
table_filter.show()
table_filter.count()

student_updates = session.table('test.public.students')

student_updates.update(
    {'Name' : 'Kshitij'},
    (
        col('student_id') == 101
    )
)

student_updates.show()

