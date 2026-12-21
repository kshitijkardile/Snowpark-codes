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

session.sql('CREATE OR REPLACE STAGE TEST.MY_STAGES.MY_INTERNAL_STAGE').show()

session.file.put('D:/Programs/python/Snowpark/customer.csv', '@TEST.MY_STAGES.MY_INTERNAL_STAGE')

customer_csv = session.read.csv('@TEST.MY_STAGES.MY_INTERNAL_STAGE/customer.csv')
session.sql('LIST @TEST.MY_STAGES.MY_INTERNAL_STAGE').show()
customer_csv.show()


# open with file format 
skiped_customer_csv = session.read.option('FORMAT_NAME' , 'test.file_formats.customer_csv_skip_header')\
    .csv('@TEST.MY_STAGES.MY_INTERNAL_STAGE/customer.csv')
skiped_customer_csv.show()

parsed_customer_csv = session.read.option('FORMAT_NAME' , 'test.file_formats.customer_csv_parse_header')\
    .csv('@TEST.MY_STAGES.MY_INTERNAL_STAGE/customer.csv')
parsed_customer_csv.show()

parsed_customer_csv.print_schema()
skiped_customer_csv.print_schema()

