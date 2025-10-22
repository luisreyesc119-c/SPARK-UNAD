# Práctica Spark Streaming + Kafka - UNAD

## Descripción
Proyecto de streaming en tiempo real que usa Apache Kafka para ingestión de datos desde `SISAIRE.csv` y Apache Spark Structured Streaming para procesamiento. Se valida el flujo productor → Kafka → Spark.

## Requisitos
- Apache Kafka en ejecución
- Apache Spark 3.5.x
- Conector Kafka para Spark: `org.apache.spark:spark-sql-kafka-0-10_2.12:3.5.6`
- Python 3.x

## Ejecución
1. Iniciar Zookeeper y Kafka
2. Crear el topic `calidad_aire`
3. Enviar datos con `kafka-console-producer.sh`
4. Ejecutar Spark con:
   ```bash
   spark-submit --packages org.apache.spark:spark-sql-kafka-0-10_2.12:3.5.6 streaming_calidad_aire.py
