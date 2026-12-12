FROM node:22-bookworm-slim
WORKDIR /app
COPY package.json ./
RUN npm install --ignore-scripts --no-audit --no-fund \
    && npm audit \
    && npx playwright install --with-deps chromium
COPY . .
CMD ["npm", "run", "test:a11y"]