FROM rust:1-slim
RUN apt-get update -qq && apt-get install -y -qq --no-install-recommends \
    ffmpeg nodejs postgresql nginx-light curl procps
COPY server.js stage.sh /srv/api/
