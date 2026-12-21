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

obj = session.file.put('D:/Programs/python/Snowpark/contracts.csv', '@TEST.MY_STAGES.MY_INTERNAL_STAGE')

session.sql('list @TEST.MY_STAGES.MY_INTERNAL_STAGE').show()

contracts_data = session.read.options(
    {
        'INFER_SCHEMA' : True, 
        'format_name':'test.file_formats.customer_csv_parse_header'
    }
).csv('@TEST.MY_STAGES.MY_INTERNAL_STAGE/contracts.csv.gz')

contracts_data.show()
contracts_data.columns
len(contracts_data.columns)


#################################### JSON DATA

session.file.put(r'D:\\Programs\\python\\Snowpark\\orders.json', '@test.my_stages.json_stage')

session.sql('list @test.my_stages.json_stage').show()

orders_data = session.read.options({
    'format_name' : 'test.file_formats.csv_format'
}).json('@test.my_stages.json_stage/orders.json.gz')

orders_data.show()

orders_data.select_expr('$1:AMOUNT, $1:CATEGORY').show()