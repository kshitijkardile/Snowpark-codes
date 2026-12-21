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

session.sql('LIST @TEST.MY_STAGES.MY_INTERNAL_STAGE').show()

customer_df = session.read.options({'infer_schema': True, 'format_name': 'TEST.FILE_FORMATS.CUSTOMER_CSV_PARSE_HEADER'}).csv('@TEST.MY_STAGES.MY_INTERNAL_STAGE/customer.csv.gz')

customer_df.show()

customer_df.write.mode('truncate').save_as_table('test.public.customer_data_table') #append , truncate, drop 

session.sql('select * from test.public.customer_data_table limit 10').show()

type(customer_df)