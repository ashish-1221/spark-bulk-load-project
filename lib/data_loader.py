from lib.config_loader import get_data_filter

## First read the schema
## Build read functions for each tables based on env


def get_account_schema():
    return """load_date date,active_ind int, account_id string, source_sys string, account_start_date timestamp, legal_title_1 string, legal_title_2 string, tax_id_type string, tax_id string, branch_code string, country string"""


def read_accounts(spark, env, enable_hive, hive_db):
    data_filter = get_data_filter(env, "account.filter")
    if enable_hive:
        return spark.sql("SELECT * FROM " + hive_db + ".accounts").where(data_filter)
    else:
        return (
            spark.read.format("csv")
            .option("header", "true")
            .schema(get_account_schema())
            .load("test_data/accounts/account_samples.csv")
        )
