ARG HTTPD_IMAGE=httpd:2.4.71-alpine
FROM $HTTPD_IMAGE
RUN sed -i -E 's/^#(LoadModule (proxy|proxy_http|proxy_wstunnel|rewrite)_module .*)/\1/' /usr/local/apache2/conf/httpd.conf \
    && printf '\nInclude conf/extra/repairflow.conf\n' >> /usr/local/apache2/conf/httpd.conf
COPY gateway.conf /usr/local/apache2/conf/extra/repairflow.conf
RUN httpd -t
