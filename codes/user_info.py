from snowflake.snowpark import Session
from snowflake.snowpark.functions import col, flatten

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

session.file.put('D:\\Programs\\python\\Snowpark\\user_info.json', '@TEST.MY_STAGES.JSON_STAGE')

user_info = session.read.options({'INFER_SCHEMA':True, 'format_name' : 'TEST.FILE_FORMATS.JSON_FORMAT'}).json('@TEST.MY_STAGES.JSON_STAGE/user_info.json.gz')

user_info.show()

user_info = user_info.to_df(['address','dob','gender','name','pets','phone'])

user_info.columns

user_info.join_table_function(
    flatten(col('pets'))
).select(
    col('name'),
    col('gender'),
    col('dob'),
    col('phone')['mobile'].alias('phone_no'),
    col('phone')['work'].alias('work_no'),
    col('address')['HNO'].alias('house_no'),
    col('address')['city'].alias('city'),
    col('address')['state'].alias('state'),
    col('value').alias('pets')
    ).show()
