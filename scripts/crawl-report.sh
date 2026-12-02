#!/usr/bin/env bash
# Run one of the site's crawl log queries (the gateway's site_request lines, see
# docs/v2/build/integration.md section 6) against the Log Analytics workspace the container app
# logs to, and print the result.
#
# The workspace is looked up with az on every run (the app -> its environment -> the environment's
# Log Analytics destination). No workspace, subscription or tenant ID is stored here or printed.
# The queries are the documented ones, word for word (a server test keeps them equal).
#
# Usage: scripts/crawl-report.sh [options] <query>
#
# Queries:
#   hits          hits per bot, path and day (people and Next.js build assets left out)
#   first-fetch   when each bot first fetched each article that went live in the window
#   errors        4xx/5xx answers and cut-short responses to bots, by bot, status and path
#   feeds         feed polls per reader, feed and day, with the subscriber counts readers report
#   ai            AI assistants (ChatGPT, Claude, Perplexity...) by page: search crawls, fetches
#                 made while answering someone, training crawls and visits from their answers
#
# Options (each falls back to the environment variable in brackets):
#   -g, --resource-group NAME   [RESOURCE_GROUP]  the app's resource group (rg-blog-writer-dev)
#   -a, --app NAME              [CONTAINER_APP]   the container app (ca-blog-writer-v2)
#   -d, --days N                                  look back N days (default 7; first-fetch
#                                                 and ai 30)
#   -o, --output FORMAT                           table (default), json, jsonc, tsv, yaml
#       --print                                   print the query, ready to paste, and stop
#   -h, --help
#
# Needs az, signed in (az login), with Reader on the container app and its environment and Log
# Analytics Reader on the workspace (az may offer to install its log-analytics extension once).
# Runs on macOS's bash 3.2 as well as bash 5.
#
# Examples:
#   scripts/crawl-report.sh hits
#   scripts/crawl-report.sh --days 30 --output json errors
#   scripts/crawl-report.sh --print first-fetch | pbcopy
#   scripts/crawl-report.sh ai

set -euo pipefail

readonly DEFAULT_RESOURCE_GROUP="rg-blog-writer-dev"
readonly DEFAULT_CONTAINER_APP="ca-blog-writer-v2"
readonly QUERIES="hits first-fetch errors feeds ai"
readonly OUTPUTS="table json jsonc tsv yaml yamlc"
# Azure resource names as this script accepts them: never starting with "-", no spaces or
# quotes (the app name goes into the query as a string literal).
readonly NAME_PATTERN='^[A-Za-z0-9][A-Za-z0-9._()-]{0,89}$'
readonly GUID_PATTERN='^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$'

RESOURCE_GROUP=${RESOURCE_GROUP:-$DEFAULT_RESOURCE_GROUP}
CONTAINER_APP=${CONTAINER_APP:-$DEFAULT_CONTAINER_APP}
DAYS=""
OUTPUT="table"
PRINT=false
QUERY=""

# --- output -------------------------------------------------------------------------------------

log() { printf '%s\n' "$*" >&2; }

die() {
  printf 'crawl-report: error: %s\n' "$*" >&2
  exit 1
}

usage() { sed -n '2,/^$/s/^# \{0,1\}//p' "${BASH_SOURCE[0]}"; }

# Hides GUIDs (subscription, tenant, workspace and object IDs) and email addresses: Azure error
# messages quote resource IDs and principals.
redact() {
  sed -E \
    -e 's/[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}/<guid>/g' \
    -e 's/[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}/<email>/g'
}

# Runs az with its stderr (warnings and errors) redacted; stdout stays the caller's.
az_() {
  local err status=0
  err=$(mktemp)
  az "$@" --only-show-errors 2>"$err" || status=$?
  redact <"$err" >&2
  rm -f "$err"
  return "$status"
}

# --- configuration ------------------------------------------------------------------------------

need_value() { [[ "$2" -ge 2 ]] || die "$1 needs a value"; }

one_of() { # value allowed-words
  case " $2 " in *" $1 "*) return 0 ;; esac
  return 1
}

parse_args() {
  while [[ $# -gt 0 ]]; do
    case "$1" in
      -g | --resource-group) need_value "$1" $#; RESOURCE_GROUP=$2; shift 2 ;;
      -a | --app) need_value "$1" $#; CONTAINER_APP=$2; shift 2 ;;
      -d | --days) need_value "$1" $#; DAYS=$2; shift 2 ;;
      -o | --output) need_value "$1" $#; OUTPUT=$2; shift 2 ;;
      --print) PRINT=true; shift ;;
      -h | --help) usage; exit 0 ;;
      -*) die "unknown option: $1 (see --help)" ;;
      *)
        [[ -z "$QUERY" ]] || die "one query at a time (see --help)"
        QUERY=$1
        shift
        ;;
    esac
  done
  [[ -n "$QUERY" ]] || die "name a query: $QUERIES (see --help)"
  one_of "$QUERY" "$QUERIES" || die "unknown query: $QUERY (one of: $QUERIES)"
  if [[ -z "$DAYS" ]]; then
    if [[ "$QUERY" == first-fetch || "$QUERY" == ai ]]; then DAYS=30; else DAYS=7; fi
  fi
  # Plain integers only: the value goes into the query and into --timespan.
  [[ "$DAYS" =~ ^[1-9][0-9]{0,2}$ ]] || die "--days must be a number of days from 1 to 999"
  one_of "$OUTPUT" "$OUTPUTS" || die "unknown output format: $OUTPUT (one of: $OUTPUTS)"
  [[ "$RESOURCE_GROUP" =~ $NAME_PATTERN ]] || die "not a resource group name: $RESOURCE_GROUP"
  [[ "$CONTAINER_APP" =~ $NAME_PATTERN ]] || die "not a container app name: $CONTAINER_APP"
}

# --- queries ------------------------------------------------------------------------------------

# The query text after the two parameters (app, lookback), exactly as documented.
query_body() {
  case "$1" in
    hits)
      cat <<'KQL'
// Hits per bot, path and day (people and Next.js build assets left out).
ContainerAppConsoleLogs_CL
| where TimeGenerated > ago(lookback)
| where ContainerAppName_s == app and Log_s has "site_request"
| extend entry = parse_json(Log_s)
| where tostring(entry.event) == "site_request"
| extend bot = tostring(entry.bot), path = tostring(entry.site_path),
    checked = tobool(entry.bot_verified), status = toint(entry.status)
| where bot != "human" and path !startswith "/_next/"
| summarize hits = count(), verified = countif(checked == true),
    not_in_ranges = countif(checked == false), errors = countif(status >= 400)
    by day = startofday(TimeGenerated), bot, path
| order by day desc, hits desc
KQL
      ;;
    first-fetch)
      cat <<'KQL'
// When each bot first fetched each article that went live in the window. article_published
// (the publish job) logs the article id but not its slug, so an article "went live" with the
// first 2xx answer for its path, to anyone, after the first quarter of the window (one served
// earlier was probably live before the window began).
let served = ContainerAppConsoleLogs_CL
    | where TimeGenerated > ago(lookback)
    | where ContainerAppName_s == app and Log_s has "site_request"
    | extend entry = parse_json(Log_s)
    | where tostring(entry.event) == "site_request"
    | extend path = tostring(entry.site_path), bot = tostring(entry.bot),
        status = toint(entry.status), checked = tobool(entry.bot_verified)
    | where path matches regex @"^/blog/[a-z0-9]+(-[a-z0-9]+)*$" and status between (200 .. 299);
let live = served
    | summarize live_at = min(TimeGenerated) by path
    | where live_at > ago(lookback) + lookback / 4;
served
| where bot != "human"
| summarize first_fetch = min(TimeGenerated), fetches = count(),
    verified = countif(checked == true) by path, bot
| join kind=inner live on path
| extend hours_after_live = round((first_fetch - live_at) / 1h, 1)
| project path, live_at, bot, first_fetch, hours_after_live, fetches, verified
| order by live_at desc, first_fetch asc
KQL
      ;;
    errors)
      cat <<'KQL'
// 4xx/5xx answers and cut-short responses to bots, by bot, status and path.
ContainerAppConsoleLogs_CL
| where TimeGenerated > ago(lookback)
| where ContainerAppName_s == app and Log_s has "site_request"
| extend entry = parse_json(Log_s)
| where tostring(entry.event) == "site_request"
| extend bot = tostring(entry.bot), path = tostring(entry.site_path),
    status = toint(entry.status), checked = tobool(entry.bot_verified)
| where bot != "human" and (status >= 400 or tobool(entry.aborted) == true)
| summarize hits = count(), verified = countif(checked == true),
    first_seen = min(TimeGenerated), last_seen = max(TimeGenerated) by bot, status, path
| order by hits desc
KQL
      ;;
    feeds)
      cat <<'KQL'
// Feed polls per reader, feed and day, with the subscriber count the reader reports.
ContainerAppConsoleLogs_CL
| where TimeGenerated > ago(lookback)
| where ContainerAppName_s == app and Log_s has "site_request"
| extend entry = parse_json(Log_s)
| where tostring(entry.event) == "site_request"
| extend bot = tostring(entry.bot)
| where bot startswith "feed-"
| extend reader = substring(bot, 5), path = tostring(entry.site_path),
    status = toint(entry.status), reported = toint(entry.feed_subscribers)
| summarize polls = count(), not_modified = countif(status == 304),
    errors = countif(status >= 400), subscribers = max(reported), last_poll = max(TimeGenerated)
    by day = startofday(TimeGenerated), reader, path
| order by day desc, subscribers desc
KQL
      ;;
    ai)
      cat <<'KQL'
// AI assistants and the site, by assistant and page: their search crawlers indexing it, fetches
// made while answering someone (the page was used in an answer), training crawls, and people
// who came from an answer. Crawler requests from outside the operator's published addresses
// (borrowed User-Agents) count only under not_in_ranges.
ContainerAppConsoleLogs_CL
| where TimeGenerated > ago(lookback)
| where ContainerAppName_s == app and Log_s has "site_request"
| extend entry = parse_json(Log_s)
| where tostring(entry.event) == "site_request"
| extend bot = tostring(entry.bot), path = tostring(entry.site_path),
    checked = tobool(entry.bot_verified), status = toint(entry.status),
    referrer = tostring(entry.ai_referrer)
| extend assistant = case(
    bot in ("oai-searchbot", "chatgpt-user", "gptbot"), "chatgpt",
    bot in ("claude-searchbot", "claude-user", "claudebot"), "claude",
    bot in ("perplexitybot", "perplexity-user"), "perplexity",
    bot == "human", referrer,
    "")
| where assistant != "" and path !startswith "/_next/" and path !startswith "/blog-media/"
| extend genuine = isnull(checked) or checked
| summarize
    search_crawls = countif(genuine and bot in ("oai-searchbot", "claude-searchbot", "perplexitybot")),
    answer_fetches = countif(genuine and bot in ("chatgpt-user", "claude-user", "perplexity-user")),
    training_crawls = countif(genuine and bot in ("gptbot", "claudebot")),
    visits_from_answers = countif(bot == "human" and status between (200 .. 299)),
    not_in_ranges = countif(checked == false), last_seen = max(TimeGenerated)
    by assistant, path
| order by assistant asc, answer_fetches desc, visits_from_answers desc, search_crawls desc
KQL
      ;;
  esac
}

# The full query: its two parameters, then the body.
kql() {
  printf 'let app = "%s";\nlet lookback = %sd;\n' "$CONTAINER_APP" "$DAYS"
  query_body "$QUERY"
}

# --- workspace ----------------------------------------------------------------------------------

# The Log Analytics workspace (customer) ID the app's environment sends its console logs to.
# Kept in a variable only: never printed.
workspace_id() {
  local environment env_name env_group workspace
  environment=$(az_ containerapp show --name "$CONTAINER_APP" --resource-group "$RESOURCE_GROUP" \
    --query properties.environmentId --output tsv) ||
    die "could not read the container app $CONTAINER_APP in $RESOURCE_GROUP (az login? Reader?)"
  env_name=${environment##*/}
  env_group=$(printf '%s\n' "$environment" |
    awk -F/ '{ for (i = 1; i < NF; i++) if (tolower($i) == "resourcegroups") print $(i + 1) }')
  [[ -n "$env_name" && -n "$env_group" ]] || die "could not tell the app's environment"
  workspace=$(az_ containerapp env show --name "$env_name" --resource-group "$env_group" \
    --query properties.appLogsConfiguration.logAnalyticsConfiguration.customerId --output tsv) ||
    die "could not read the environment $env_name"
  [[ "$workspace" =~ $GUID_PATTERN ]] ||
    die "the environment $env_name does not send its logs to a Log Analytics workspace"
  printf '%s\n' "$workspace"
}

# --- main ---------------------------------------------------------------------------------------

main() {
  local workspace query
  parse_args "$@"
  query=$(kql)
  if [[ "$PRINT" == true ]]; then
    printf '%s\n' "$query"
    return
  fi
  command -v az >/dev/null 2>&1 || die "az is required but not installed"
  workspace=$(workspace_id)
  log "Running '$QUERY' over the last $DAYS days of $CONTAINER_APP's logs ..."
  az_ monitor log-analytics query --workspace "$workspace" --analytics-query "$query" \
    --timespan "P${DAYS}D" --output "$OUTPUT"
}

# Sourcing the file defines the functions without running anything.
if [[ "${BASH_SOURCE[0]}" == "$0" ]]; then
  main "$@"
fi
