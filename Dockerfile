FROM python:3.12-slim
ENV PYTHONUNBUFFERED=1
RUN useradd --system --uid 10001 --no-create-home appuser
WORKDIR /app
COPY portal/ /app/portal/
USER appuser
EXPOSE 8000
CMD ["python", "portal/app.py"]
