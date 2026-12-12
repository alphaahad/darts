# Skilling sandbox image (SAFETY.md section 10). Built once with network access;
# every skill run uses --network none. Contains only Python and strace.
FROM python:3.12-slim
RUN apt-get update && apt-get install -y --no-install-recommends strace git curl jq \
    && rm -rf /var/lib/apt/lists/* \
    && useradd -m -u 1000 sandbox
USER sandbox
WORKDIR /work
