FROM ubuntu

WORKDIR /app

RUN apt-get update

RUN apt-get install -y curl

RUN curl -sL https://deb.nodesource.com/setup_20.x | bash

RUN apt-get install -y nodejs

COPY package* .

RUN npm pkg set "overrides.postcss-safe-parser.postcss=^8.4.31"

RUN npm install


COPY . .

RUN NODE_OPTIONS=--openssl-legacy-provider npm run build

RUN npm install -g serve

EXPOSE 5001

CMD ["serve", "-s", "-l", "5001", "build"]
