#!/bin/bash
# build review sheets + phone studio for one upload batch, append hashes; prints "sha path" for upload
set -e
TAG=$1; SIDS=$2
cd /e/StarWars/visual-forge/scripts
export SHEET_SETS=$SIDS SHEET_TAG=$TAG STUDIO_SETS=$SIDS STUDIO_MODE=phone STUDIO_NAME=gear-sets-studio_phone_$TAG
E:/ComfyUI/.venv/Scripts/python.exe pd_sets_sheets.py > /dev/null 2>&1
E:/ComfyUI/.venv/Scripts/python.exe pd_phone_studio.py > /dev/null 2>&1
cd /e/StarWars/visual-forge
FILES="paperdoll/sets/review/GS0_overview_$TAG.webp"
for s in ${SIDS//,/ }; do FILES="$FILES paperdoll/sets/review/GS_$s.webp"; done
FILES="$FILES paperdoll/sets/studio/gear-sets-studio_phone_$TAG.html"
{ echo "# 2026-12-14 round2 gear sets $TAG -- sources (setsw generations) then derivatives"; for s in ${SIDS//,/ }; do sha256sum paperdoll/setsw/pd_setsw_${s}_*.png; done; sha256sum $FILES; } >> HASHES_PAPERDOLL.txt
for f in $FILES; do echo "$(sha256sum $f | cut -c1-64) E:/StarWars/visual-forge/$f $(stat -c %s $f)"; done
