#!/usr/bin/env bash
#
# ============================================================
#  Local Development Environment Configuration
#  Loads base cleanup and applies local Django settings.
# ============================================================

set -e
set -u

# Define colors for clean terminal logging
GREEN="\033[0;32m"
YELLOW="\033[1;33m"
RESET="\033[0m"

config_dir="$(cd "$(dirname "${BASH_SOURCE[0]:-$0}")" && pwd)"

echo -e "${YELLOW}[local-config.sh] Loading local environment configuration...${RESET}"

# Load common cleanup script
# shellcheck source=/dev/null
source "${config_dir}/common.sh"

# Export environment variables for local dev
export DJANGO_SETTINGS_MODULE="config.settings.local"
export DJANGO_DEBUG=True
export DATABASE_URL="sqlite:///db.sqlite3"

echo -e "${GREEN}[local-config.sh] ✅ Local Django environment configured successfully.${RESET}"
echo -e "${GREEN}[local-config.sh] Using settings module: ${DJANGO_SETTINGS_MODULE}${RESET}"
