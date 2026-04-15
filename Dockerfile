FROM alpine:3.20

RUN apk add --no-cache bash shellcheck make findutils

WORKDIR /workspace
COPY . .

RUN chmod +x scripts/*.sh 2>/dev/null || true

CMD ["make", "ci"]
