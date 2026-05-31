#!/usr/bin/env bash

set -e

SRC="conversation_history"
DEST="orchestration"

echo "Creating orchestration folder structure..."

mkdir -p $DEST/decors
mkdir -p $DEST/session_logs
mkdir -p $DEST/audits
mkdir -p $DEST/concerns
mkdir -p $DEST/documentation

# --- DECOR / INSIGHT ANALYSIS FILES ---
echo "Copying DECOR / insight analysis files..."
for f in $SRC/*insight-analysis*.md; do
    cp "$f" "$DEST/decors/"
done

for f in $SRC/*preamble-session-log*.md; do
    cp "$f" "$DEST/decors/"
done

# --- SESSION LOGS (IMPLEMENTATION + INGESTION + GENERAL SESSION LOGS) ---
echo "Copying session logs..."
for f in $SRC/*session-log*.md; do
    cp "$f" "$DEST/session_logs/"
done

for f in $SRC/*ingestion-session-log*.md; do
    cp "$f" "$DEST/session_logs/"
done

# --- DECISION LOGS (RECONCILIATION OUTPUTS) ---
echo "Copying decision logs..."
for f in $SRC/*decision-log*.md; do
    cp "$f" "$DEST/session_logs/"
done

# --- AUDITS ---
echo "Copying audit files..."
for f in $SRC/*audit*.md; do
    cp "$f" "$DEST/audits/"
done

# --- CONCERNS / TODOs ---
echo "Copying concerns and TODO files..."
for f in $SRC/*concern*.md; do
    cp "$f" "$DEST/concerns/"
done

for f in $SRC/*todo*.md; do
    cp "$f" "$DEST/concerns/"
done

# --- DOCUMENTATION NEEDS ---
echo "Copying documentation needs..."
if [ -f "$SRC/documentation needs.md" ]; then
    cp "$SRC/documentation needs.md" "$DEST/documentation/"
fi

echo "Migration copy complete."

