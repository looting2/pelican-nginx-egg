# Node.js runtime for Pelican apps (the Homelab Hub): Debian 13, rebuilt every week with Debian's security fixes.
# Replaces ghcr.io/pelican-eggs/yolks:nodejs_*, which was weeks old.
ARG NODE_VERSION=22
FROM node:${NODE_VERSION}-trixie-slim

LABEL org.opencontainers.image.source="https://github.com/looting2/pelican-nginx-egg" \
      org.opencontainers.image.description="Node.js for Pelican apps on Debian 13, rebuilt weekly with security fixes"

ENV DEBIAN_FRONTEND=noninteractive
# The node image already has a "node" user with uid 1000; Pelican runs the server as "container" like its yolks.
RUN apt-get update \
 && apt-get upgrade -y --no-install-recommends \
 && apt-get install -y --no-install-recommends ca-certificates curl git iproute2 iputils-ping procps tini tzdata \
 && rm -rf /var/lib/apt/lists/* \
 && useradd -m -d /home/container -s /bin/bash container

COPY --chmod=755 yolks/entrypoint.sh /entrypoint.sh

USER container
ENV USER=container HOME=/home/container NPM_CONFIG_UPDATE_NOTIFIER=false
WORKDIR /home/container
STOPSIGNAL SIGINT
ENTRYPOINT ["/usr/bin/tini", "-g", "--"]
CMD ["/entrypoint.sh"]
