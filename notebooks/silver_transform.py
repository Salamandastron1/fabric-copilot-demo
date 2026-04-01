# Silver Layer — Cleansed & Deduplicated
# Applies quality rules: dedup, null filtering, type casting, snake_case.

from pyspark.sql.functions import col, to_date, row_number
from pyspark.sql.window import Window

raw = spark.table("events_raw")

# Deduplicate on event_id, keeping latest ingestion
window = Window.partitionBy("event_id").orderBy(col("ingestion_timestamp").desc())
deduped = raw.withColumn("rn", row_number().over(window)).filter(col("rn") == 1).drop("rn")

# Quality filters
clean = (
    deduped
    .filter(col("event_id").isNotNull())
    .filter(col("timestamp").isNotNull())
    .filter(col("event_type").isNotNull())
    .filter(col("duration_ms") >= 0)
    .withColumn("event_date", to_date("timestamp"))
)

clean.write.mode("overwrite").partitionBy("event_date").format("delta").saveAsTable("events_clean")

before = raw.count()
after = clean.count()
print(f"Silver complete. {before} -> {after} rows ({before - after} removed)")
