from configparser import ConfigParser
from pyspark import SparkConf


def get_sbdl_conf(env):
    config = ConfigParser()
    config.read("conf/sbdl.conf")
    conf = {}
    for key, value in config.items(env):
        conf[key] = value
    return conf


def get_spark_conf(env):
    conf = SparkConf()
    config = ConfigParser()
    config.read("conf/spark.conf")
    for key, val in config.items(env):
        conf.set(key, val)
    return conf


def get_data_filter(env, data_filter):
    conf = get_sbdl_conf(env)
    return "true" if conf[data_filter] == "" else conf[data_filter]
