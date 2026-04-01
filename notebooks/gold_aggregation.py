# Gold Layer — Aggregated Analytics
# Pre-computes daily summaries for Power BI Direct Lake consumption.

from pyspark.sql.functions import col, count, countDistinct, avg

# V-Order + Optimize Write for read-heavy Gold layer
spark.conf.set("spark.sql.parquet.vorder.default", "true")
spark.conf.set("spark.databricks.delta.optimizeWrite.enabled", "true")
spark.conf.set("spark.databricks.delta.optimizeWrite.binSize", "1g")

clean = spark.table("events_clean")

daily_summary = (
    clean
    .groupBy("event_date", "event_type")
    .agg(
        count("*").alias("total_events"),
        countDistinct("user_id").alias("unique_users"),
        avg("duration_ms").alias("avg_duration_ms"),
    )
    .orderBy("event_date", "event_type")
)

daily_summary.write.mode("overwrite").format("delta").saveAsTable("daily_event_summary")

print(f"Gold complete. {daily_summary.count()} summary rows")
