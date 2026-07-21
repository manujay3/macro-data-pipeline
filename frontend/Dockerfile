# Use the official Node image
FROM node:20-alpine

# Set the working directory
WORKDIR /app

# Copy the package files and install dependencies
COPY package*.json ./
RUN npm install

# Copy the rest of the application
COPY . .

# Expose the Vite development port
EXPOSE 5173

# Start the SvelteKit development server
CMD ["npm", "run", "dev", "--", "--host"]