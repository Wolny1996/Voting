#!/bin/sh

set -e

echo "Waiting for API..."

until python -c "import urllib.request; urllib.request.urlopen('http://api:8080/health')"
do
    sleep 1
done

echo "API is ready."

echo "Waiting for UI..."

until python -c "import urllib.request; urllib.request.urlopen('http://ui:4200')"
do
    sleep 1
done

echo "UI is ready."

echo "Running tests..."

exec "$@"