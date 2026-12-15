#!/bin/bash
set -e
mkdir -p .claude
rm -rf .claude/skills && cp -r .agents/skills .claude/skills
echo "Skills sincronizadas."