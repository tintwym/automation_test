FROM alpine:3.20

RUN apk add --no-cache bash shellcheck make findutils jq

WORKDIR /workspace
COPY . .

RUN find scripts -type f -name '*.sh' -exec chmod +x {} +

CMD ["make", "ci"]
