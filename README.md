# Práctica Spark Streaming + Kafka - UNAD

## Descripción
Proyecto académico de la Universidad Nacional Abierta y a Distancia (UNAD)  
**Tema:** Procesamiento de datos de calidad del aire con Spark Streaming y Kafka.

## 📂 Archivos principales
- `streaming_calidad_aire.py` → Script de Spark Streaming que consume datos desde Kafka.
- `SISAIRE.csv` → Dataset de ejemplo con registros de calidad del aire.
- `README.md` → Documentación del proyecto.

## Requisitos
- Apache Kafka en ejecución
- Apache Spark 3.5.x
- Conector Kafka para Spark: `org.apache.spark:spark-sql-kafka-0-10_2.12:3.5.6`
- Python 3.x
- Librerías: `pyspark`, `kafka-python`

## Ejecución
1. Inicia un clúster de Kafka y crea el tópico `calidad_aire`.
1. Iniciar Zookeeper y Kafka
2. Crear el topic `calidad_aire`
3. Carga los datos de `SISAIRE.csv` en el tópico.
4. Enviar datos con `kafka-console-producer.sh`
5. Ejecuta el script:
   ```bash
   spark-submit --packages org.apache.spark:spark-sql-kafka-0-10_2.12:3.5.6 streaming_calidad_aire.py
