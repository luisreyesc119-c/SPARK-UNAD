from pyspark.sql import SparkSession
from pyspark.sql.functions import split, col

# 1. Crear sesión de Spark
spark = SparkSession.builder.appName("CalidadAireStreaming").getOrCreate()

# 2. Leer del topic de Kafka
df_stream = spark.readStream.format("kafka") \
    .option("kafka.bootstrap.servers", "localhost:9092") \
    .option("subscribe", "calidad_aire") \
    .option("startingOffsets", "earliest") \
    .load()

# 3. Convertir el valor (binario) a string
lineas = df_stream.selectExpr("CAST(value AS STRING) AS linea")

# 4. Parsear columnas básicas del CSV
cols = lineas.withColumn("cols", split(col("linea"), ","))

df_parsed = cols.selectExpr(
    "cols[0] as id_estacion",
    "cols[1] as autoridad_ambiental",
    "cols[2] as estacion",
    "cols[3] as latitud",
    "cols[4] as longitud",
    "cols[5] as variable",
    "cols[8] as anio",
    "cols[9] as promedio"
)

# 5. Mostrar en consola en tiempo real
query = df_parsed.writeStream \
    .outputMode("append") \
    .format("console") \
    .option("truncate", False) \
    .start()

query.awaitTermination()
