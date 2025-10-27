from pyspark.sql import SparkSession
from pyspark.sql.functions import explode, split, col, reverse

spark = SparkSession.builder.appName("Palindrome").getOrCreate()

text_file = spark.read.text("input.txt")

words = text_file.select(explode(split(col("value"), " ")).alias("word"))

palindrome_words = words.filter(col("word") == reverse(col("word")))

palindrome = []

for row in palindrome_words.collect():
    palindrome.append(row.word)

spark.stop()

print(palindrome)

print(f"Palindrome word count: {len(set(palindrome))}")