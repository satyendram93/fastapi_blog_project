FROM python:3.11-slim

WORKDIR /app

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt

COPY . ./

RUN chmod +x ./entrypoint.sh && sed -i 's/\r$//' ./entrypoint.sh && if [ -f ./migrate.sh ]; then sed -i 's/\r$//' ./migrate.sh; fi

EXPOSE 8000

ENTRYPOINT ["/bin/bash", "./entrypoint.sh"]
