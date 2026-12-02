#!/usr/bin/env bash

# Ingests files into a Hindsight knowledge bank
set -euo pipefail

# Usage: ./ingest-kb.sh <kb-id> [target-directory]
KB_ID="${1:?Error: Provide a Knowledge Bank ID as the first argument.}"
TARGET_DIR="${2:-.}"

# Supported file extensions
EXTENSIONS=(
  "*.md" "*.txt" "*.pdf" "*.docx" "*.pptx" "*.xlsx"
  "*.csv" "*.json" "*.html" "*.htm"
  "*.png" "*.jpg" "*.jpeg" "*.webp"
  "*.mp3" "*.wav" "*.m4a" "*.mp4" "*.mov"
)

# Build the find -name arguments dynamically
FIND_ARGS=()
for i in "${!EXTENSIONS[@]}"; do
  if [ "$i" -gt 0 ]; then
    FIND_ARGS+=("-o")
  fi
  FIND_ARGS+=("-iname" "${EXTENSIONS[$i]}")
done

echo "Scanning '$TARGET_DIR' for compatible files to ingest into '$KB_ID'..."

# Loop safely over matching files (handles spaces and newlines in filenames)
COUNT=0
while IFS= read -r -d '' file; do
  echo "Ingesting: $file"
  hindsight kb ingest "$KB_ID" "$file"
  ((++COUNT))
done < <(find "$TARGET_DIR" -type f \( "${FIND_ARGS[@]}" \) -print0)

echo "Done. Processed $COUNT file(s)."