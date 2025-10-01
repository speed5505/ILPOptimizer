# Use official Node LTS image
FROM node:20

# Set working directory
WORKDIR /app

# Copy package files first to leverage Docker cache
COPY package*.json ./

# Install dependencies and rebuild esbuild for the correct platform
RUN npm install && npm rebuild esbuild

# Copy the rest of the frontend files
COPY . .

# Expose Vite dev server port
EXPOSE 5173

# Start Vite dev server
CMD ["npm", "run", "dev"]
