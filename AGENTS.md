# recall-r2

This repository contains the Cloudflare R2 transport for Recall remote synchronization.
Recall core owns session identity, imports, index writes, and migrations.
Use the CLI transport protocol. Never read the Recall database or import the Recall crate.

## Build and verification

Run these commands before pushing:

```sh
cargo audit --file Cargo.lock
cargo fmt --all -- --check
cargo clippy --all-targets --locked -- -D warnings
cargo test --locked
cargo run --locked -- --recall-extension-manifest
cargo run --locked -- --help
```

Install cargo-audit 0.22.2 with `cargo install cargo-audit --locked --version 0.22.2`.
Keep `Cargo.lock` tracked. Keep credentials out of arguments, configuration, logs, and fixtures.
Use isolated directories and synthetic data for probes. Live R2 writes require explicit authorization.
Do not add code comments or documentation comments.

## Releases

`Cargo.toml` is the version source. Use SemVer 2.0.0 and `v<version>` tags.
Prerelease versions use `-alpha.N`, `-beta.N`, or `-rc.N`, with positive integers and no leading zeros.
The release workflow compares the tag, package, binary manifest, and commit before it builds four platform archives.
Release notes come from GitHub generated notes. Never move a published tag or replace published assets.
After publication, `recall-org/extensions` updates the catalog through `catalog-sync.yml`.
Releases and tags require explicit owner authorization. Repository setup does not authorize publication.
