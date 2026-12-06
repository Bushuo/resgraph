# Compiler reader snapshot

Source: https://github.com/rescript-lang/rescript
Commit: 89d5411427cf4cdea1a258efaf6670dda4a7b80d (v13.0.0-alpha.7)
Directories: compiler/ext, compiler/ml, compiler/syntax/src, compiler/flow_parser.
Only Dune bisect_ppx instrumentation stanzas are removed during synchronization.
The serialized compiler ABI is deliberately pinned; retest native generation on upgrades.
