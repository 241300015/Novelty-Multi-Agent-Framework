#!/usr/bin/env bash
exec bash "$(dirname -- "$0")/service.sh" status "$@"
