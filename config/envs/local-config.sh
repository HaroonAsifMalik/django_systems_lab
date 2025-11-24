#!/usr/bin/env bash
#
# ============================================================
#  Local Development Environment Configuration
#  Loads base cleanup and applies local Django settings.
# ============================================================

set -u 

# Define colors for clean terminal logging
GREEN="\033[0;32m"
YELLOW="\033[1;33m"
RED="\033[0;31m"
BLUE="\033[0;34m"
RESET="\033[0m"

# Get the directory where this script is located
config_dir="$(cd "$(dirname "${BASH_SOURCE[0]:-${0}}")" && pwd)"

echo -e "${YELLOW}[local-config.sh] Loading local environment configuration...${RESET}"

# Load common cleanup script
if [[ -f "${config_dir}/common.sh" ]]; then
    # shellcheck source=/dev/null
    source "${config_dir}/common.sh"
else
    echo -e "${RED}[local-config.sh] ❌ Error: common.sh not found at ${config_dir}/common.sh${RESET}" >&2
    return 1 2>/dev/null || exit 1
fi

# Export environment variables for local dev
export DJANGO_SETTINGS_MODULE="config.settings.local"
export DJANGO_DEBUG="True"
export DATABASE_URL="sqlite:///db.sqlite3"

# Optional: Set additional local development variables
export DJANGO_ENV="local"
export PYTHONUNBUFFERED="1"  # Disable Python output buffering for better logging

echo -e "${GREEN}[local-config.sh] ✅ Local Django environment configured successfully.${RESET}"
echo -e "${BLUE}[local-config.sh] Settings module: ${DJANGO_SETTINGS_MODULE}${RESET}"
echo -e "${BLUE}[local-config.sh] Debug mode: ${DJANGO_DEBUG}${RESET}"
echo -e "${BLUE}[local-config.sh] Database: ${DATABASE_URL}${RESET}"
