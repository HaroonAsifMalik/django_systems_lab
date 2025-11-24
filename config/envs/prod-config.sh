#!/usr/bin/env bash
#
# ============================================================
#  Production Environment Configuration
#  Loads base cleanup and applies production Django settings.
#
#  NOTE: Production secrets should be set via secure environment
#        variables (e.g., from your deployment platform) before
#        sourcing this script.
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

echo -e "${YELLOW}[prod-config.sh] Loading production environment configuration...${RESET}"

# Load common cleanup script
if [[ -f "${config_dir}/common.sh" ]]; then
    # shellcheck source=/dev/null
    source "${config_dir}/common.sh"
else
    echo -e "${RED}[prod-config.sh] ❌ Error: common.sh not found at ${config_dir}/common.sh${RESET}" >&2
    return 1 2>/dev/null || exit 1
fi

# Export environment variables for production
export DJANGO_SETTINGS_MODULE="config.settings.prod"
export DJANGO_DEBUG="False"
export DJANGO_ENV="production"

# Database URL - should be set from secure environment variables
# Example: export DATABASE_URL="postgresql://user:pass@host:5432/dbname"
if [[ -z "${DATABASE_URL:-}" ]]; then
    echo -e "${RED}[prod-config.sh] ⚠️  WARNING: DATABASE_URL is not set!${RESET}" >&2
    echo -e "${YELLOW}[prod-config.sh] Please set DATABASE_URL before sourcing this script.${RESET}" >&2
fi

# Secret Key - MUST be set from secure environment variables
if [[ -z "${DJANGO_SECRET_KEY:-}" ]]; then
    echo -e "${RED}[prod-config.sh] ⚠️  WARNING: DJANGO_SECRET_KEY is not set!${RESET}" >&2
    echo -e "${YELLOW}[prod-config.sh] Please set DJANGO_SECRET_KEY before sourcing this script.${RESET}" >&2
fi

# Allowed Hosts - should be set from environment variables
# Example: export DJANGO_ALLOWED_HOSTS="example.com,www.example.com"
if [[ -z "${DJANGO_ALLOWED_HOSTS:-}" ]]; then
    echo -e "${YELLOW}[prod-config.sh] ⚠️  WARNING: DJANGO_ALLOWED_HOSTS is not set!${RESET}" >&2
    echo -e "${YELLOW}[prod-config.sh] Please set DJANGO_ALLOWED_HOSTS before sourcing this script.${RESET}" >&2
fi

# Optional production settings
export PYTHONUNBUFFERED="1"

echo -e "${GREEN}[prod-config.sh] ✅ Production Django environment configured successfully.${RESET}"
echo -e "${BLUE}[prod-config.sh] Settings module: ${DJANGO_SETTINGS_MODULE}${RESET}"
echo -e "${BLUE}[prod-config.sh] Debug mode: ${DJANGO_DEBUG}${RESET}"
if [[ -n "${DATABASE_URL:-}" ]]; then
    # Mask password in DATABASE_URL for display
    masked_db_url=$(echo "${DATABASE_URL}" | sed 's/:[^:@]*@/:***@/g')
    echo -e "${BLUE}[prod-config.sh] Database: ${masked_db_url}${RESET}"
fi

