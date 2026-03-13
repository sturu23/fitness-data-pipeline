from extractors.extractor import extract_daily_activity, extract_sleep_day, extract_weight_log_info, extract_hourly_calories
from transformers.transformer import transform_daily_activity, transform_sleep_day, transform_weight_log_info, transform_hourly_calories
from loaders.loader import load_daily_activity, load_sleep_day, load_weight_log_info, load_hourly_calories

def run_pipeline(name, extract_fn, transform_fn, load_fn):
    print(f"Running {name}...")
    df = extract_fn()
    transformed_df = transform_fn(df)
    load_fn(transformed_df)
    print(f"{name}: Success")


def main():
    pipelines = [
        ("daily_activity", extract_daily_activity, transform_daily_activity, load_daily_activity),
        ("sleep_day", extract_sleep_day, transform_sleep_day, load_sleep_day),
        ("weight_log_info", extract_weight_log_info, transform_weight_log_info, load_weight_log_info),
        ("hourly_calories", extract_hourly_calories, transform_hourly_calories, load_hourly_calories),
    ]

    for name, extract_fn, transform_fn, load_fn in pipelines:
        run_pipeline(name, extract_fn, transform_fn, load_fn)


if __name__ == "__main__":
    main()