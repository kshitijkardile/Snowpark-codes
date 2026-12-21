from snowflake.snowpark import Session
from snowflake.snowpark.functions import *
from snowflake.snowpark.types import *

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

def replace_null(value):
    if not value:
        return "No value"
    else:
        return value


func1 = session.udf.register(replace_null, replace=True,
                             input_types=[StringType()],
                             return_type=StringType())

data = [
    (1, "kk"),
    (2,'None'),
    (3,""),
    (4,"a")
]

df = session.create_dataframe(data,schema=['id', 'name'])
df.show()

df.select(
    col('id'),
    col('name'),
    func1(col('name')).alias("func")
).show()


# function with type-hinting

def replace_null(value :int) -> int:
    if not value:
        return "No value"
    else:
        return value

func1 = session.udf.register(replace_null, replace=True,
                            return_type=StringType())

df.select(
    col('id'),
    col('name'),
    func1(col('id')).alias("func")
).show()


# importing function form package

session.add_import('fib')

from fib.functions import fibonacci

fibonacci_udf = session.udf.register(
    fibonacci,
    return_type=ArrayType(IntegerType()),
    input_types=[IntegerType()],
)

df.select(
    col('id'),
    fibonacci_udf(col("id")).alias("fibonacci_series")
).show()