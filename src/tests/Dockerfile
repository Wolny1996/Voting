FROM mcr.microsoft.com/playwright/python:v1.60.0-noble

WORKDIR /tests

COPY requirements.txt .

RUN pip install -r requirements.txt

COPY . .

COPY entrypoint.sh .
RUN chmod +x entrypoint.sh

ENTRYPOINT ["./entrypoint.sh"]
CMD ["pytest"]