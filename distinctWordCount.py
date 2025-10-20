from pyspark.sql import SparkSession
from pyspark.sql.functions import explode, split, col

spark = SparkSession.builder.appName("DistinctWordCount").getOrCreate()

text_file = spark.read.text("input.txt")

words = text_file.select(explode(split(col("value"), " ")).alias("word"))

distinct_word_count = words.distinct().count()

print(f"Total distinct words: {distinct_word_count}")

spark.stop()
