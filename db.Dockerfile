FROM mysql:8.2.0
COPY theusers.sql /docker-entrypoint-initdb.d/01-schema.sql
EXPOSE 3306
