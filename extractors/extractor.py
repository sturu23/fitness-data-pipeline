import os
from config.spark_session import get_spark_session

# Spark Session
spark = get_spark_session()

# Base paths
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, "data")

# Dataset filenames
FILES = {
    "daily_activity": "dailyActivity_merged.csv",
    "sleep_day": "sleepDay_merged.csv",
    "weight_log_info": "weightLogInfo_merged.csv",
    "hourly_calories": "hourlyCalories_merged.csv",
}


def extract_csv(filename):
    """
    Generic CSV extractor
    """
    try:
        path = os.path.join(DATA_DIR, filename)
        df = spark.read.csv(path, header=True, inferSchema=True)
        return df
    except Exception as e:
        print(f"{filename} ჩატვირთვის შეცდომა: {e}")
        return None


def extract_daily_activity():
    return extract_csv(FILES["daily_activity"])


def extract_sleep_day():
    return extract_csv(FILES["sleep_day"])


def extract_weight_log_info():
    return extract_csv(FILES["weight_log_info"])


def extract_hourly_calories():
    return extract_csv(FILES["hourly_calories"])