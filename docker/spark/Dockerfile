FROM apache/spark:4.0.4-scala2.13-java17-python3-ubuntu

USER root

# Dependências utilizadas pelo Spark

RUN wget -q \
    https://repo1.maven.org/maven2/org/apache/hadoop/hadoop-aws/3.4.1/hadoop-aws-3.4.1.jar \
    -O /opt/spark/jars/hadoop-aws-3.4.1.jar

RUN wget -q \
    https://jdbc.postgresql.org/download/postgresql-42.7.13.jar \
    -O /opt/spark/jars/postgresql-42.7.13.jar

RUN wget -q \
    https://repo1.maven.org/maven2/io/delta/delta-spark_2.13/4.0.1/delta-spark_2.13-4.0.1.jar \
    -O /opt/spark/jars/delta-spark_2.13-4.0.1.jar

RUN mkdir -p /opt/spark/work && \
    chown -R spark:spark /opt/spark/work

USER spark