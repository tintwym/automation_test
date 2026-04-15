FROM python:3.12-slim-bookworm

RUN apt-get update \
	&& apt-get install -y --no-install-recommends bash shellcheck make findutils \
	&& rm -rf /var/lib/apt/lists/*

WORKDIR /workspace

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

RUN find scripts -type f -name '*.sh' -exec chmod +x {} +

CMD ["make", "ci"]
