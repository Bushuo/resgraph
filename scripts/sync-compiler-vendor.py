#!/usr/bin/env python3
"""Sync ResGraph's compiler readers to the exact ReScript alpha.7 wire ABI.

Usage: python3 scripts/sync-compiler-vendor.py RESGRAPH_ROOT RESCRIPT_ROOT
Run only in an external source clone and retain the fork's native API port.
This intentionally supports alpha.7, not a magic-only 12/13 bridge.
"""
import pathlib
import shutil
import subprocess
import sys

resgraph, compiler = (pathlib.Path(p).resolve() for p in sys.argv[1:])
expected = '89d5411427cf4cdea1a258efaf6670dda4a7b80d'
actual = subprocess.check_output(['git', '-C', str(compiler), 'rev-parse', 'HEAD'], text=True).strip()
if actual != expected:
    raise SystemExit(f'Expected ReScript v13.0.0-alpha.7 {expected}, got {actual}')
for target, source in [('ext', 'ext'), ('ml', 'ml'), ('res_syntax', 'syntax/src'), ('js_parser', 'flow_parser')]:
    dest = resgraph / 'vendor' / target
    shutil.rmtree(dest)
    shutil.copytree(compiler / 'compiler' / source, dest)
    # Instrumentation is optional compiler-repository tooling, not a reader dependency.
    for dune in dest.rglob('dune'):
        text = dune.read_text()
        dune.write_text(text.replace(' (instrumentation\n  (backend bisect_ppx))', ''))
licenses = resgraph / 'vendor' / 'rescript13-licenses'
licenses.mkdir(exist_ok=True)
for name in ['COPYING', 'COPYING.LESSER', 'LICENSE', 'LICENSE.MIT']:
    shutil.copyfile(compiler / name, licenses / name)
licenses.joinpath('PROVENANCE.md').write_text(
    '# Compiler reader snapshot\n\n'
    'Source: https://github.com/rescript-lang/rescript\n'
    f'Commit: {expected} (v13.0.0-alpha.7)\n'
    'Directories: compiler/ext, compiler/ml, compiler/syntax/src, compiler/flow_parser.\n'
    'Only Dune bisect_ppx instrumentation stanzas are removed during synchronization.\n'
    'The serialized compiler ABI is deliberately pinned; retest native generation on upgrades.\n'
)
