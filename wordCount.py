from pyspark.sql import SparkSession
from pyspark.sql.functions import explode, split, col

spark = SparkSession.builder.appName("WordCount").getOrCreate()

text_file = spark.read.text("input.txt")

words = text_file.select(explode(split(col("value"), " ")).alias("word"))

word_counts = words.groupBy("word").count()

word_counts.show()

spark.stop()