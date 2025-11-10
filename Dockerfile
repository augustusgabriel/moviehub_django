# Stage 1: Builder
FROM python:3.12-alpine AS builder

ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1

WORKDIR /app

RUN apk add --no-cache build-base

COPY requirements.txt .

RUN pip install --no-cache-dir --target=/app/requirements -r requirements.txt

# Stage 2: Final Image
FROM python:3.12-alpine

ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1

WORKDIR /app

COPY --from=builder /app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

RUN chmod +x /app/django.sh

RUN adduser -D normal_user
USER normal_user

EXPOSE 8000

ENTRYPOINT ["sh", "/app/django.sh"]