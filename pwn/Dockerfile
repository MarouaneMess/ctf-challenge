FROM ubuntu:22.04

RUN apt-get update && apt-get install -y \
    gcc \
    make \
    binutils \
    git \
    curl \
    netcat \
    socat \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

# Copy source
COPY source.c Makefile ./

# Build binary and key
RUN make all

# Create directory for legacy key
RUN mkdir -p /opt/legacy && cp key.bin /opt/legacy/

# Make binary world-readable for exploitation
RUN chmod 755 /app/pwn_service && chmod 644 /opt/legacy/key.bin

# Expose via socat on port 5000
EXPOSE 5000

# Start the service with socat
CMD ["socat", "TCP-LISTEN:5000,reuseaddr,fork", "EXEC:/app/pwn_service"]
