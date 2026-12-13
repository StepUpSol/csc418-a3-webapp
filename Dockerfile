FROM php:8.3.1-apache

RUN docker-php-ext-install mysqli && docker-php-ext-enable mysqli

# Copy app code into Apache's webroot
COPY index.php home.php /var/www/html/
COPY includes/ /var/www/html/includes/
COPY assets/ /var/www/html/assets/

# Rewrite the DB connection constants to read from env vars (set by docker-compose)
RUN sed -i "s|define('servername', '127.0.0.1:3307');|define('servername', getenv('DB_HOST') ?: 'db:3306');|" /var/www/html/index.php \
 && sed -i "s|define('username', 'root');|define('username', getenv('DB_USER') ?: 'root');|" /var/www/html/index.php \
 && sed -i "s|define('password', 'root');|define('password', getenv('DB_PASS') ?: 'root');|" /var/www/html/index.php \
 && sed -i "s|define('dbname', 'devopsterminal');|define('dbname', getenv('DB_NAME') ?: 'devopsterminal');|" /var/www/html/index.php

EXPOSE 80
