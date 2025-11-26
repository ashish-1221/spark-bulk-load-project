import sys
import uuid
from lib.config_loader import get_sbdl_conf
from lib.utils import get_spark_session
from lib.logger import Log4j
from configparser import ConfigParser

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: sbdl {local,qa,prod} {load_state} : Arguments are missing")
        sys.exit(-1)

    job_run_env = sys.argv[1].upper()
    load_date = sys.argv[2]
    job_run_id = "SBDL-" + str(uuid.uuid4())

    ## Setup the reading conditions from the data base based on configs
    ## Creating your spark session
    ## Reading and transforming accounts df
    ##
    print("Inititalizing SBDL Job in " + job_run_env + " Job ID : " + job_run_id)
    conf = get_sbdl_conf(job_run_env)
    enable_hive = True if conf["enable_hive"] == "true" else False
    hive_db = conf["hive.database"]

    spark = get_spark_session(job_run_env)
    logger = Log4j(spark)

    logger.info("Finished creating the spark session")
