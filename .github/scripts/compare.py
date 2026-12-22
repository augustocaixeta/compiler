#!/usr/bin/env python3
"""compare.py <reference pawncc> <new pawncc>: compiles the test scripts with both and compares the .amx files."""

import ast
import os
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TESTS = ROOT / 'source' / 'compiler' / 'tests'
FLAGS = ([], ['-d3', '-O2'], ['-O0'], ['-Z+'])


def extra_args(script):
  meta = script.with_suffix('.meta')
  return ast.literal_eval(meta.read_text()).get('extra_args', []) if meta.exists() else []


def build(compiler, script, flags):
  folders = [compiler.parent, compiler.parent.parent / 'lib']
  env = dict(os.environ, LD_LIBRARY_PATH=os.pathsep.join(map(str, folders)))

  with tempfile.TemporaryDirectory() as folder:
    amx = Path(folder) / 'out.amx'
    args = [str(compiler), script.name, '-;+', '-(+', f'-i{ROOT / "include"}', f'-o{amx}', *extra_args(script), *flags]
    try:
      subprocess.run(args, cwd=TESTS, env=env, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=60)
    except subprocess.TimeoutExpired:
      return None
    return amx.read_bytes() if amx.exists() else b''


def compare(case):
  script, flags = case
  reference, new = (build(compiler, script, flags) for compiler in COMPILERS)
  if reference == new:
    return 'built' if new else 'refused'
  # __timestamp and __emit change from one run to the next
  if reference != build(COMPILERS[0], script, flags):
    return 'unstable'
  return f'different: {script.name} {" ".join(flags)}'


COMPILERS = [Path(path).resolve() for path in sys.argv[1:3]]
CASES = [(script, flags) for script in sorted(TESTS.glob('*.pwn')) for flags in FLAGS]

with ThreadPoolExecutor(4) as pool:
  results = list(pool.map(compare, CASES))

different = [result for result in results if result.startswith('different')]
print(f'{len(results)} compiles: ' + ', '.join(f'{results.count(kind)} {kind}' for kind in ('built', 'refused', 'unstable')))
print('\n'.join(different) or 'every .amx is the same')
sys.exit(bool(different) or not results.count('built'))
