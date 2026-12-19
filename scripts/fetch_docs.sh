#!/usr/bin/env bash
# Downloads the official NestJS docs (Markdown) into data/nest. About 200 files.
set -euo pipefail
mkdir -p data
if [ ! -d data/nestjs-docs ]; then
  git clone --depth 1 --filter=blob:none --sparse https://github.com/nestjs/docs.nestjs.com data/nestjs-docs
  (cd data/nestjs-docs && git sparse-checkout set content)
fi
rm -rf data/nest && cp -r data/nestjs-docs/content data/nest
echo "Docs ready in data/nest ($(find data/nest -name '*.md' | wc -l | tr -d ' ') Markdown files)"