# Bronze Layer — Raw Ingestion
# Lands CSV data into Delta table with metadata columns.

from pyspark.sql.functions import current_timestamp, input_file_name, lit
import uuid

batch_id = str(uuid.uuid4())

df = (
    spark.read.format("csv")
    .option("header", True)
    .option("inferSchema", True)
    .load("Files/landing/events/")
    .withColumn("ingestion_timestamp", current_timestamp())
    .withColumn("source_file", input_file_name())
    .withColumn("batch_id", lit(batch_id))
)

df.write.mode("append").partitionBy("ingestion_date").format("delta").saveAsTable("events_raw")

row_count = spark.table("events_raw").count()
print(f"Bronze complete. Total rows: {row_count}")
