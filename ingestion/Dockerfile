FROM node:20-alpine
WORKDIR /app
COPY package.json package-lock.json* yarn.lock* pnpm-lock.yaml* ./
RUN npm install --silent || true
COPY tsconfig.json .
COPY src ./src
EXPOSE 8080
CMD ["npx","ts-node","src/main.ts"]
