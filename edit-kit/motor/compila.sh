#!/usr/bin/env bash
# Opcional: EffectCraft com o Brilho rapido (render ~30% mais rapido que o oficial no nosso projeto; imagem praticamente igual).
# Precisa de Rust. Levou ~21 min em 4 nucleos. O kit usa sozinho o que estiver em bin/rapido.
set -e
K="$(cd "$(dirname "$0")/.." && pwd)"; D="${1:-$K/bin/fonte}"; C=d57ab66c3e7d271213bd8f312a91dbaf4365ca88
[ -d "$D/.git" ] || { mkdir -p "$D"; git -C "$D" init -q; git -C "$D" remote add origin https://github.com/storytold/effectcraft; git -C "$D" fetch -q --depth 1 origin $C; git -C "$D" checkout -q FETCH_HEAD; git -C "$D" apply "$K/motor/brilho-rapido.patch"; }
cd "$D"; RUSTFLAGS="-C target-cpu=x86-64-v3" cargo build --release -p effectcraft-cli; mkdir -p "$K/bin/rapido"; cp target/release/effectcraft-cli "$K/bin/rapido/"; echo pronto
