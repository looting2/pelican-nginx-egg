# Python runtime for Pelican apps (Family Hub, Home Inventory, UK Militia): Debian 13, rebuilt every week with
# Debian's security fixes. Replaces ghcr.io/parkervcp/yolks:python_*, which was still on Debian 12 and weeks old.
ARG PYTHON_VERSION=3.13
FROM python:${PYTHON_VERSION}-slim-trixie

LABEL org.opencontainers.image.source="https://github.com/looting2/pelican-nginx-egg" \
      org.opencontainers.image.description="Python for Pelican apps on Debian 13, rebuilt weekly with security fixes"

ENV DEBIAN_FRONTEND=noninteractive
# Only what the apps use: git to update, curl for downloads (cloudflared), ip for INTERNAL_IP, ping for the hub's
# ping monitors, tini as PID 1.
RUN apt-get update \
 && apt-get upgrade -y --no-install-recommends \
 && apt-get install -y --no-install-recommends ca-certificates curl git iproute2 iputils-ping procps tini tzdata \
 && rm -rf /var/lib/apt/lists/* \
 && pip install --no-cache-dir --upgrade pip \
 && useradd -m -d /home/container -s /bin/bash container

COPY --chmod=755 yolks/entrypoint.sh /entrypoint.sh

USER container
ENV USER=container HOME=/home/container PIP_DISABLE_PIP_VERSION_CHECK=1
WORKDIR /home/container
STOPSIGNAL SIGINT
ENTRYPOINT ["/usr/bin/tini", "-g", "--"]
CMD ["/entrypoint.sh"]
