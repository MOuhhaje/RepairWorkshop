# Development/test foundation: distro-packaged PHP 8.5 and Apache, no compiler in runtime.
ARG ALPINE_IMAGE=alpine:3.24.4@sha256:f59abe656b692d901e184be3445e084786602108599d2a51d229c0f5a48c71bf
FROM ${ALPINE_IMAGE}
RUN set -eux; \
    apk add --no-cache apache2 php85 php85-apache2 php85-bcmath php85-ctype php85-curl php85-dom php85-fileinfo php85-iconv php85-intl php85-mbstring php85-openssl php85-pcntl php85-pdo php85-pdo_mysql php85-phar php85-posix php85-session php85-simplexml php85-sodium php85-tokenizer php85-xml php85-xmlreader php85-xmlwriter php85-zip git unzip curl ca-certificates; \
    php -r 'if (PHP_VERSION_ID < 80500 || PHP_VERSION_ID >= 80600 || !defined("PASSWORD_ARGON2ID") || version_compare(LIBXML_DOTTED_VERSION, "2.11.0", "<")) exit(1); foreach (["pdo_mysql","mbstring","curl","dom","xml","fileinfo","ctype","tokenizer","session","pcntl","openssl","xmlwriter","simplexml"] as $e) { if (!extension_loaded($e)) { fwrite(STDERR, "Missing $e\n"); exit(1); } } echo PHP_VERSION," libxml ",LIBXML_DOTTED_VERSION,PHP_EOL;'; \
    if grep -q '^www-data:' /etc/group; then sed -i 's/^www-data:[^:]*:[0-9]*:/www-data:x:33:/' /etc/group; else addgroup -g 33 www-data; fi; \
    if grep -q '^www-data:' /etc/passwd; then sed -i 's/^www-data:[^:]*:[0-9]*:[0-9]*:/www-data:x:33:33:/' /etc/passwd; else adduser -D -H -u 33 -G www-data www-data; fi; \
    test "$(id -u www-data):$(id -g www-data)" = 33:33; \
    sed -i -E 's/^[[:space:]]*User .*/User www-data/; s/^[[:space:]]*Group .*/Group www-data/; s/^[[:space:]]*LoadModule (mpm_event|mpm_worker)_module /#LoadModule \1_module /; s/^#(LoadModule (mpm_prefork|rewrite)_module .*)/\1/' /etc/apache2/httpd.conf; \
    mkdir -p /run/apache2 /var/www/html/public; \
    printf '\nDirectoryIndex index.php index.html\nErrorLog /dev/stderr\n' >> /etc/apache2/httpd.conf; \
    apk info -v | sort
RUN set -eux; \
    curl -fsSL https://composer.github.io/installer.sig -o /tmp/composer.sig; \
    curl -fsSL https://getcomposer.org/installer -o /tmp/composer-setup.php; \
    php -r 'if (hash_file("sha384", "/tmp/composer-setup.php") !== trim(file_get_contents("/tmp/composer.sig"))) exit(1);'; \
    php /tmp/composer-setup.php --version=2.11.4 --install-dir=/usr/local/bin --filename=composer; \
    rm /tmp/composer.sig /tmp/composer-setup.php; \
    composer --version
COPY backend.conf /etc/apache2/conf.d/repairflow.conf
RUN httpd -t && httpd -M && httpd -M 2>/dev/null | grep -q 'rewrite_module' && httpd -M 2>/dev/null | grep -q 'php_module'
WORKDIR /var/www/html
EXPOSE 80
CMD ["httpd","-D","FOREGROUND"]
