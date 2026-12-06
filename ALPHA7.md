# Experimental ReScript 13.0.0-alpha.7 fork

This branch keeps upstream's `resgraph` package/module/CLI identity and targets **exactly** `rescript@13.0.0-alpha.7`. It is not a generally compatible ResGraph release. CI only uploads reviewable native/package/source artifacts; it never publishes to npm or creates releases.

## Source provenance

- ResGraph baseline: zth/resgraph `6948ea8ce9cd6bb5fd11387d61196a2b9db6ac17`.
- Compiler reader snapshot: rescript-lang/rescript `89d5411427cf4cdea1a258efaf6670dda4a7b80d` (`v13.0.0-alpha.7`).
- Synced directories: compiler/ext -> vendor/ext; compiler/ml -> vendor/ml; compiler/syntax/src -> vendor/res_syntax; compiler/flow_parser -> vendor/js_parser.
- Only optional bisect instrumentation stanzas are removed from the copied Dune files. `scripts/sync-compiler-vendor.py` verifies the compiler commit before refreshing. License copies and provenance are under `vendor/rescript13-licenses`.
- ResGraph's native API adaptations handle the new typed arrow/object/pattern/function/string metadata. Changing only CMI/CMT magic strings is unsafe.

## Explicit binding prerequisite

The compiler is newer than two published bindings used by upstream. This fork pins `rescript-nodejs@17.0.0` and `@glennsl/rescript-fetch@0.3.0`, but their registry tarballs still need the exact source repairs in `patches/`: removed failwith/Belt.Result and an ESM reflection-name collision in nodejs, and Iterator -> iterable annotations in fetch. Their licenses remain with their npm packages.

For this fork's build:

```sh
npm ci --ignore-scripts
npm run prepare:bindings
npm run build
npm run test:package
```

For a packed package consumer, apply the same reviewed patches using the consuming package manager's patch feature, or explicitly run:

```sh
node node_modules/resgraph/scripts/apply-binding-patches.mjs
```

The helper verifies exact dependency versions and the full reverse patch for idempotence; it needs the system `patch` utility. It is **not** an install hook, does not suppress peers, and does not run OCaml on consumers. Do not treat this experimental artifact as a binding-dependency fix or silently publish it without documenting this prerequisite. Already-patched consuming workspaces do not need a second patch layer.

## Native rebuild and CI

CI adapts upstream's native-test -> package stages to macOS ARM64 (`macos-15`) and Linux x86-64 (`ubuntu-22.04`). It uses OCaml 5.3.0, Dune 3.18.2, cppo 1.8.0, ppxlib 0.34.0, wtf8 1.0.2, ppx_gen_rec 2.0.0, and ppx_deriving 6.0.3. Node is pinned to 24.14.1; JS dependencies are pinned in package-lock.json; action commits are pinned. The Linux binary is built against the older Ubuntu glibc and tested again in Node's Bookworm environment.

```sh
opam install --yes dune.3.18.2 cppo.1.8.0 ppxlib.0.34.0 wtf8.1.0.2 ppx_gen_rec.2.0.0 ppx_deriving.6.0.3
opam exec -- dune build --profile release
```

Place `_build/default/src/ml/Cli.exe` at `bin/darwinarm64/resgraph.exe` or `bin/linux/resgraph.exe` for the target it was actually compiled on. Never copy a macOS executable into the Linux package. No compiler12 binaries are shipped for unsupported platforms. CLI dispatch explicitly rejects unsupported OS/architecture pairs; Linux ARM64, musl Linux, Windows, and Intel macOS are not supported by this artifact.

The generic `tests/alpha7/packed-consumer.mjs` fixture installs the actual tarball and exact compiler into a fresh temp directory, applies the documented binding prerequisite, builds fresh CMTs, disables the incremental generator cache, invokes the packed CLI/native binary, recompiles generated ReScript, and executes `{ hello }`. It also tests the unsupported-platform guard. Upstream's ESM/CommonJS runtime and npm package-content checks remain in CI. Full upstream editor/authorization/multi-schema suites have not been migrated and passing this reduced compatibility gate does not imply they passed.

No application schemas, code, credentials, or database fixtures are included. Before releasing, review the artifact checksums/provenance, run downstream checks, and decide whether to publish a maintained fork package or keep immutable downloadable artifacts. The exact compiler wire ABI must be revalidated for every subsequent alpha.
