import os

# Output directory
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUTPUT_DIR = os.path.join(BASE_DIR, "data", "output")

def load_parquet(df, filename):
    """
    Generic parquet loader
    """
    try:
        path = os.path.join(OUTPUT_DIR, filename)
        df.write.mode("overwrite").parquet(path)
    except Exception as e:
        print(f"{filename} ჩაწერის შეცდომა: {e}")


def load_daily_activity(df):
    load_parquet(df, "daily_activity.parquet")


def load_sleep_day(df):
    load_parquet(df, "sleep_day.parquet")


def load_weight_log_info(df):
    load_parquet(df, "weight_log_info.parquet")


def load_hourly_calories(df):
    load_parquet(df, "hourly_calories.parquet")