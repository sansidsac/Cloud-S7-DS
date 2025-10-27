from pyspark.sql import SparkSession
from pyspark.sql.functions import explode, split, col, length, max as spark_max, min as spark_min

spark = SparkSession.builder.appName("Largest and Smallest Word").getOrCreate()

text_file = spark.read.text("input.txt")

words = text_file.select(explode(split(col("value"), " ")).alias("word"))

max_len = words.agg(spark_max(length(col("word")))).collect()[0][0]
min_len = words.agg(spark_min(length(col("word")))).collect()[0][0]

l_words = words.filter(length(col("word")) == max_len)
s_words = words.filter(length(col("word")) == min_len)

largest_words = []
smallest_words = []

for row in l_words.collect():
    largest_words.append(row.word)

for row in s_words.collect():
    smallest_words.append(row.word)

spark.stop()

print("Largest words : ")
print(largest_words)
print("Smallest words : ")
print(smallest_words)