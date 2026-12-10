ARG PHP_IMAGE=php:8.5.13-apache-bookworm@sha256:d957bad3ee176f590dd7585c24cbd995e1635d203225d82d0cace11422793e34
FROM $PHP_IMAGE
RUN set -eux; \
    apt-get update; \
    apt-get install -y --no-install-recommends git unzip curl ca-certificates libonig-dev libcurl4-openssl-dev libxml2-dev; \
    missing=""; \
    for ext in pdo_mysql mbstring curl dom xml xmlwriter simplexml pcntl; do \
      if ! php -r "exit(extension_loaded('$ext') ? 0 : 1);"; then missing="$missing $ext"; fi; \
    done; \
    if [ -n "$missing" ]; then docker-php-ext-install -j"$(nproc)" $missing; fi; \
    if ! php -r 'exit(extension_loaded("Zend OPcache") ? 0 : 1);'; then docker-php-ext-install opcache; fi; \
    apt-mark manual libxml2; \
    apt-get purge -y linux-libc-dev libxml2-dev; \
    rm -rf /var/lib/apt/lists/*; \
    a2enmod rewrite; \
    php -r 'foreach (["pdo_mysql","mbstring","curl","dom","xml","fileinfo","ctype","tokenizer","session","pcntl","openssl"] as $e) { if (!extension_loaded($e)) { fwrite(STDERR, "Missing $e\n"); exit(1); } } if (!defined("PASSWORD_ARGON2ID")) exit(1);'
# Composer release is available upstream; use verified official installer.
RUN set -eux; \
    curl -fsSL https://composer.github.io/installer.sig -o /tmp/composer.sig; \
    curl -fsSL https://getcomposer.org/installer -o /tmp/composer-setup.php; \
    php -r 'if (hash_file("sha384", "/tmp/composer-setup.php") !== trim(file_get_contents("/tmp/composer.sig"))) exit(1);'; \
    php /tmp/composer-setup.php --version=2.11.4 --install-dir=/usr/local/bin --filename=composer; \
    rm /tmp/composer.sig /tmp/composer-setup.php; \
    composer --version
COPY backend.conf /etc/apache2/sites-available/000-default.conf
WORKDIR /var/www/html
