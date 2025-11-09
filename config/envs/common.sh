#!/usr/bin/env bash
#
# ============================================================
#  Common Environment Reset Script
#  Clears Django-related environment variables to ensure a
#  clean baseline before loading a new configuration.
# ============================================================

set -e  # Exit immediately on error
set -u  # Treat unset variables as an error

# Define colors for clean terminal logging
GREEN="\033[0;32m"
YELLOW="\033[1;33m"
RESET="\033[0m"

echo -e "${YELLOW}[common.sh] Resetting environment variables...${RESET}"

# Unset Django and app-related environment variables
for var in DJANGO_SETTINGS_MODULE DJANGO_DEBUG DATABASE_URL; do
    unset "$var" 2>/dev/null || true
done

echo -e "${GREEN}[common.sh] ✅ All environment variables unset successfully.${RESET}"
