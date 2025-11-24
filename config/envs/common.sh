#!/usr/bin/env bash
#
# ============================================================
#  Common Environment Reset Script
#  Clears Django-related environment variables to ensure a
#  clean baseline before loading a new configuration.
# ============================================================

set -u  # Treat unset variables as an error

# Define colors for clean terminal logging
GREEN="\033[0;32m"
YELLOW="\033[1;33m"
RESET="\033[0m"

echo -e "${YELLOW}[common.sh] Resetting environment variables...${RESET}"

# Unset Django and app-related environment variables
# Extended list of common Django environment variables
for var in \
    DJANGO_SETTINGS_MODULE \
    DJANGO_DEBUG \
    DATABASE_URL \
    DJANGO_SECRET_KEY \
    DJANGO_ALLOWED_HOSTS \
    DJANGO_STATIC_ROOT \
    DJANGO_MEDIA_ROOT \
    DJANGO_CACHE_URL \
    DJANGO_REDIS_URL \
    DJANGO_CELERY_BROKER_URL \
    DJANGO_EMAIL_HOST \
    DJANGO_EMAIL_PORT \
    DJANGO_EMAIL_USER \
    DJANGO_EMAIL_PASSWORD; do
    unset "$var" 2>/dev/null || true
done

echo -e "${GREEN}[common.sh] ✅ All environment variables unset successfully.${RESET}"
