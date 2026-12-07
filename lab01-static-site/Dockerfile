# lab01: the smallest useful image - nginx serving one static page.
FROM nginx:1.27-alpine

# Copy last: the site changes more often than the base image, so this layer stays cheap to rebuild.
COPY site/ /usr/share/nginx/html/

EXPOSE 80
