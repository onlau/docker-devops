FROM golang:1.16.15

WORKDIR /app

COPY . .

RUN go build

ENTRYPOINT ["./server"]