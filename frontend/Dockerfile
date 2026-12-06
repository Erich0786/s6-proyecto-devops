FROM nginx:alpine

# Eliminar configuración por defecto e incorporar la personalizada
RUN rm /etc/nginx/conf.d/default.conf
COPY src/nginx.conf /etc/nginx/conf.d/default.conf
COPY src/index.html /usr/share/nginx/html/index.html

EXPOSE 80