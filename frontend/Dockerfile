# Use an official Node runtime as a parent image
FROM node:20-slim as build

WORKDIR /app

# Note: This Dockerfile assumes the user can copy their source code in
# Since npm is missing on host, we do the install inside the container
COPY package*.json ./
# If package.json is missing, we'd need to create it here or copy it
RUN npm install

COPY . .
RUN npm run build

# Production server
FROM nginx:alpine
COPY --from=build /app/dist /usr/share/nginx/html
EXPOSE 80
CMD ["nginx", "-g", "daemon off;"]
