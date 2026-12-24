#!/bin/bash
# What the machine in wut's demo is doing, one step per call.
exec >/dev/null 2>&1
case $1 in
  services) # a database, and a web app that is being used
    nginx
    su postgres -c 'P=$(ls -d /usr/lib/postgresql/*/bin); $P/initdb -D /tmp/pg; $P/pg_ctl -D /tmp/pg -o "-k /tmp" start'
    cd /srv/api && node server.js &
    sleep 0.5
    while :; do curl -s localhost:3000; sleep 0.2; done ;;
  build)
    cp -r /src/src /src/Cargo.* /tmp/ && cd /tmp && exec cargo build --release --offline ;;
  encode)
    cd /tmp && exec ffmpeg -f lavfi -i testsrc2=size=1920x1080:rate=30 -t 900 -c:v libx264 -preset slow -y talk.mp4 ;;
esac
