from pyspark.sql.functions import to_date, col, to_timestamp


def transform_daily_activity(df):
    try:
        df = df.dropDuplicates().na.drop()
        df = df.withColumn(
            "ActivityDate",
            to_date(col("ActivityDate"), "M/d/yyyy")
        )
        return df
    except Exception as e:
        print(f"შეცდომა ტრანსფორმაციის დროს: {e}")
        return None


def transform_sleep_day(df):
    try:
        df = df.dropDuplicates().na.drop()
        df = df.withColumn(
            "SleepDay",
            to_timestamp(col("SleepDay"), "M/d/yyyy h:mm:ss a")
        )
        return df
    except Exception as e:
        print(f"შეცდომა ტრანსფორმაციის დროს: {e}")
        return None


def transform_weight_log_info(df):
    try:
        df = df.dropDuplicates().na.drop()
        df = df.withColumn(
            "Date",
            to_timestamp(col("Date"), "M/d/yyyy h:mm:ss a")
        )
        return df
    except Exception as e:
        print(f"შეცდომა ტრანსფორმაციის დროს: {e}")
        return None


def transform_hourly_calories(df):
    try:
        df = df.dropDuplicates().na.drop()
        df = df.withColumn(
            "ActivityHour",
            to_timestamp(col("ActivityHour"), "M/d/yyyy h:mm:ss a")
        )
        return df
    except Exception as e:
        print(f"შეცდომა ტრანსფორმაციის დროს: {e}")
        return None