# MISSION CONTROL — imagem mínima (python puro, sem dependências)
FROM python:3.12-slim
WORKDIR /app
COPY prototype/ /app/prototype/
COPY examples/ /app/examples/
RUN useradd -m -u 10001 mission
USER mission
ENV PYTHONUNBUFFERED=1
EXPOSE 8765
HEALTHCHECK --interval=30s --timeout=5s CMD python3 -c "import urllib.request,os; urllib.request.urlopen('http://127.0.0.1:8765/health', timeout=4)" || exit 1
# MISSION_TOKEN é obrigatório: sem ele o servidor recusa arrancar (fail-closed)
CMD ["python3", "prototype/mission_control_server.py", "--port", "8765", "--workspace", "/app/examples"]
