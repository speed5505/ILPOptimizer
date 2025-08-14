# Use official Node image
FROM node:20.19.3

# Set working directory
WORKDIR /app

# Copy package files first to leverage Docker cache
COPY package*.json ./

# Remove lockfile and node_modules just in case, then install dependencies
RUN rm -f package-lock.json && npm install

# Copy the rest of the frontend files
COPY . .

# Expose Vite dev server port
EXPOSE 5173

# Start development server
CMD ["npm", "run", "dev"]
