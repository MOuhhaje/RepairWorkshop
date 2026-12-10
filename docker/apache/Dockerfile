ARG HTTPD_IMAGE=httpd:2.4.71-alpine@sha256:1552368e778f980c8efecc72dbe224ce3bdb6d79fa15c622bfd1f19ee0912cbc
FROM $HTTPD_IMAGE
RUN sed -i -E 's/^#(LoadModule (proxy|proxy_http|proxy_wstunnel|rewrite)_module .*)/\1/' /usr/local/apache2/conf/httpd.conf \
    && printf '\nInclude conf/extra/repairflow.conf\n' >> /usr/local/apache2/conf/httpd.conf
COPY gateway.conf /usr/local/apache2/conf/extra/repairflow.conf
RUN httpd -t
