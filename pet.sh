#!/bin/bash

PID_FILE="/tmp/desktop_pet.pid"

start() {
    if [ -f "$PID_FILE" ]; then
        echo "Already running!"
        return
    fi
    caffeinate -di &
    CAFE_PID=$!
    echo $CAFE_PID > "$PID_FILE"
    echo "😺 Started! PID=$CAFE_PID Screen will not sleep."
}

stop() {
    if [ ! -f "$PID_FILE" ]; then
        echo "Not running."
        return
    fi
    kill $(cat "$PID_FILE") 2>/dev/null
    rm "$PID_FILE"
    echo "🐱 Stopped."
}

status() {
    if [ -f "$PID_FILE" ]; then
        echo "😺 Active — screen is being kept awake. PID=$(cat $PID_FILE)"
    else
        echo "🐱 Inactive — screen may sleep."
    fi
}

case "$1" in
    start)  start ;;
    stop)   stop ;;
    status) status ;;
    *)
        echo "Usage: ./pet.sh [start|stop|status]"
        ;;
esac
