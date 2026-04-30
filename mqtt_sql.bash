#!/usr/bin/env bash
set -Eeuo pipefail

# MQTT configuration
MQTT_HOST=""
MQTT_PORT=
MQTT_TOPIC="#"  # Listens to all topics

# PostgreSQL configuration
PGHOST=""
PGPORT=
PGUSER=""
PGDATABASE=""
PGPASSWORD=""
export PGHOST PGPORT PGUSER PGDATABASE PGPASSWORD

store_message() {
  local topic="$1"
  local payload="$2"

  local table_name="${topic//\//_}"

  
  local escaped_payload=${payload//\'/\'\'}
  
  # Create table if missing
  psql --quiet --command="
    CREATE TABLE IF NOT EXISTS ${table_name} (
      topic TEXT PRIMARY KEY,
      payload TEXT,
      received_at TIMESTAMP
    );
  "

  # We use ${table_name} for the table, but insert the original ${topic} as data
  psql --tuples-only --command="
    INSERT INTO ${table_name} (topic, payload, received_at)
    VALUES ('${topic}', '${escaped_payload}', NOW())
    ON CONFLICT (topic)
    DO UPDATE SET payload = EXCLUDED.payload, received_at = NOW();
  "
}

main() {
  echo "Listening for MQTT messages..."

  # mosquitto_sub output format: "topic payload"
  mosquitto_sub -v -h "${MQTT_HOST}" -p "${MQTT_PORT}" -t "${MQTT_TOPIC}" | \
  while read -r topic payload; do
      
      
      if [[ -n "$topic" && -n "$payload" ]]; then
          echo "Received: $topic -> Writing to table: ${topic//\//_}"
          store_message "$topic" "$payload"
      fi
      
  done
}

main
