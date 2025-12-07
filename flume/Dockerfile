# Image officielle OpenJDK 8
FROM eclipse-temurin:8-jdk

ENV FLUME_VERSION=1.9.0

# Installer wget, tar et Python 3
RUN apt-get update && apt-get install -y wget tar python3 python3-pip && \
    wget https://archive.apache.org/dist/flume/$FLUME_VERSION/apache-flume-$FLUME_VERSION-bin.tar.gz && \
    tar -xzf apache-flume-$FLUME_VERSION-bin.tar.gz -C /opt/ && \
    mv /opt/apache-flume-$FLUME_VERSION-bin /opt/flume && \
    rm apache-flume-$FLUME_VERSION-bin.tar.gz && \
    apt-get clean && rm -rf /var/lib/apt/lists/*

# Ajouter Flume au PATH
ENV PATH="/opt/flume/bin:$PATH"

# Copier les scripts Python dans le container
COPY /scripts /scripts

# Définir le répertoire de travail
WORKDIR /scripts

# Commande pour démarrer Flume
CMD ["/opt/flume/bin/flume-ng", "agent", "--conf", "/flume/conf", "--conf-file", "/flume/conf/flume.conf", "--name", "agent", "-Dflume.root.logger=INFO,console"]
