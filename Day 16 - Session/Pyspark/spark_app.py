from pyspark.sql import SparkSession
from pyspark.sql.functions import col

spark = (
    SparkSession.builder.
    getOrCreate()
)

print("SparkSession created Successfully")
print("Spark Version: ", spark.version)

data = [
    (101, "Rahul" , "IT" , 50000),
    (102, "Priya" , "HR" , 45000),
    (103, "Kali" , "Finance" , 55000),
    (104, "Arjun" , "Marketing" , 48000),
    (105, "Zara" , "IT" , 52000)
]

columns = [
    "employee_id",
    "employee_name",
    "department",
    "salary"
]

df = spark.createDataFrame(
    data,
    columns
)

df.show()