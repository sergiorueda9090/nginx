FROM nginx:1.25-alpine

# Copiar configuraciones
COPY nginx.conf /etc/nginx/nginx.conf
COPY conf.d/ /etc/nginx/conf.d/
COPY html/ /usr/share/nginx/html/

# Crear directorios para SSL
RUN mkdir -p /etc/nginx/ssl/local /etc/nginx/ssl/letsencrypt

# Exponer puertos
EXPOSE 80 443

CMD ["nginx", "-g", "daemon off;"]