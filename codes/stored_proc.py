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

import pandas as pd
import json

with open('raw_nyc_phil.json', 'r') as f:
    data = json.load(f)

programs = data['programs']


programs_df = pd.DataFrame(programs)
programs_df.head()

programs_df['concerts'].head()


concerts_df = pd.json_normalize(programs, record_path=['concerts'], meta=['id'])
concerts_df.head()

works_df = pd.json_normalize(programs, record_path=['works'], meta=[
    'season',
    'orchestra',
    'programID',
    'id'
])


works_df.head()

works_df.drop(columns=[
    'soloists',
    'movement', 'interval', 'movement.em', 'movement._', 'workTitle.em',
       'workTitle._'
], inplace=True)

works_df.columns


works_df.rename(columns={'ID': 'WORK_ID'}, inplace=True)

soloists_df = pd.json_normalize(
    programs, record_path=['works', 'soloists'], meta=['id', ['works', 'ID']]
)
soloists_df.head()


soloists_df.rename(columns={'works.ID': 'WORK_ID'}, inplace=True)
soloists_df.columns


######################################## CREATING STORED PROCEDURE

def normalize_data_proc(session: Session, file_path: str) -> str:
    import pandas as pd
    import json
    from snowflake.snowpark.files import SnowflakeFile


    with SnowflakeFile.open(file_location=file_path,
                            require_scoped_url=False) as f:
        data = json.load(f)


    programs = data['programs']

    concerts_df = pd.json_normalize(programs, record_path=['concerts'], meta=['id'])


    works_df = pd.json_normalize(programs, record_path=['works'], meta=[
        'season',
        'orchestra',
        'programID',
        'id'
    ])


    works_df.drop(columns=[
        'soloists',
        'movement', 'interval', 'movement.em', 'movement._', 'workTitle.em',
        'workTitle._'
    ], inplace=True)


    works_df.rename(columns={'ID': 'WORK_ID'}, inplace=True)


    soloists_df = pd.json_normalize(
        programs, record_path=['works', 'soloists'], meta=['id', ['works', 'ID']]
    )


    soloists_df.rename(columns={'works.ID': 'WORK_ID'}, inplace=True)


    session.write_pandas(concerts_df, 'Concerts', database='TEST', schema='PUBLIC',
                         auto_create_table=True, overwrite=True)


    session.write_pandas(works_df, 'Works', database='TEST', schema='PUBLIC',
                             auto_create_table=True, overwrite=True)


    session.write_pandas(soloists_df, 'Soloists', database='TEST', schema='PUBLIC',
                             auto_create_table=True, overwrite=True)


    return 'Successfully Loaded data!'


proc = session.sproc.register(normalize_data_proc,
                       replace=True,
                       is_permanent=True,
                       stage_location='@TEST.MY_STAGES.JSON_STAGE',
                       name='normalize_data_proc',
                       packages=['snowflake-snowpark-python', 'snowflake-snowpark-python[pandas]'],
                    )

session.call('normalize_data_proc',
             '@TEST.MY_STAGES.JSON_STAGE/raw_nyc_phil.json')

session.close()