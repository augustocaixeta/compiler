# Pawn Compiler, faster build

<img src=".github/languages/en-current.svg" alt="English"> <a href="readme.pt-BR.md"><img src=".github/languages/pt-BR-other.svg" alt="Português"></a>

> [!IMPORTANT]
> This is a **modified version** of the open.mp Pawn compiler, not the official
> one. The official compiler lives in [openmultiplayer/compiler][official].
> Please do not report problems of this version there.

It makes the same `.amx` as the official 3.10.11 in much less time.

| Script                               | Official 3.10.11 | This version |
| ------------------------------------ | ---------------- | ------------ |
| Large gamemode, 2.7 MB of code       | 7.5 to 7.7 s     | 0.8 s        |
| `y_hooks`, `y_timers`, `y_iterate`   | 1.6 s            | 0.56 s       |
| Small script with `open.mp`          | 0.13 s           | 0.04 s       |

Both ran on the same Windows computer. The bigger the script, the bigger the
difference.

## Fixes

- The compiler could crash as it finished, and print a wrong stack estimate,
  when an operator was defined after it had been used ([pawn-lang #259][259]).
- A macro that grew past the size of a line made it hang forever. It now stops
  with error 075.
- Two different names could be taken for the same one and give error 021.
- A missing quote could make it hang. This one was fixed by [@novusr][novusr] in
  the official code, but has not been released there yet.

## How it was checked

1427 compiles on Windows gave the same messages and the same `.amx`, byte for
byte, as the official 3.10.11. On every push the workflow also compares the test
scripts of the project with the official release, on Windows and on Linux.

## Install

1. Download the package of your system from [Releases][here].
2. Keep a copy of the `pawncc` and `pawnc` files you use today.
3. Put the new ones in their place. In an open.mp server that is the `qawno`
   folder, where `pawncc.exe` and `pawnc.dll` go together.

The options and the includes stay the same. To go back, restore your copy. The
first line of the output says `3.10.11-claudio`, so you can tell them apart.

## Credits and licence

The compiler is the work of ITB CompuPhase, Zeex, Y-Less, Southclaws, the open.mp
team and every [contributor][contributors]. The licence is the original one, in
[license.txt](license.txt).

[official]: https://github.com/openmultiplayer/compiler
[contributors]: https://github.com/openmultiplayer/compiler/graphs/contributors
[here]: https://github.com/augustocaixeta/compiler/releases
[259]: https://github.com/pawn-lang/compiler/issues/259
[novusr]: https://github.com/novusr

---

The readme of the official project follows.

# Pawn Community Compiler

[![Build Status][build_status_linux]][build_linux]
[![Build Status - Windows][build_status_win]][build_win]

## What

This is a modified version of the Pawn 3.2.3664 compiler with many bug fixes and
enhancements.

This project was originally started by Zeex but on 2017-12-31, the project was
taken over by some members of the SA:MP community. Zeex still contributes to the
project, along with the [Compiler Team][team].

The original readme is available [here][original_readme]

## Why

This project exists to:

- Fix known bugs with the original compiler
- Provide a better development experience for the SA:MP community

If you find a problem, you can [open an issue][issues] and contributors can work
on a fix. This isn't true with the original compiler that comes with the SA:MP
server distribution.

There are also new features that enhance the development experience, such as
telling you which tags are involved in a "tag mismatch" or showing you where
that pesky "symbol is never used" is actually declared.

There are plenty of features and fixes that are documented, see below for links:

- [Known compiler bugs][bugs] contains a list of bugs that the team are aware of
  with their status.

- [What's new][new] contains features and other notable changes.

- [Release notes][releases] list of all official releases of the compiler
  binaries.

## How to Use

Binary packages can be downloaded from [Releases][releases], see the below
sections for platform-specific installation instructions.

**Note:** You will _probably_ get warnings/errors/fatals when you first build
with this compiler — you need to add the `-Z` flag to your build configuration
or add `#pragma compat`. See [this page][compat] for more information.

You can also get the latest development binaries for Windows on
[AppVeyor][artifacts]. This archive is built automatically on every Git commit
and can be pretty unstable, so use at your own risk.

### Windows

If you just use an editor configured to run `pawncc` such as Pawno, Sublime Text
or VS Code you can simply delete your existing `pawncc.exe` and replace it with
the new one.

Download the ZIP archive and extract `pawnc.dll`, `pawncc.exe`,
`pawndisasmsm.exe` to your original `pawncc` directory. If you use Pawno, this
will be in the `pawno/` folder that's inside your server directory.

### openSUSE

There is an installation package available for openSUSE users so that you
can easily install the latest compiler on your distribution. Please follow
these steps:

1.  Go to https://build.opensuse.org/package/show/home:mschnitzer:pawncc/pawncc
2.  On the right side, select your distribution (only if it's not disabled!)
3.  Click "Go to download repository"
4.  Copy the link and enter in sudo mode in your shell:
    `zypper ar $COPIED_LINK home:mschnitzer:pawncc`
5.  Again as root, type: `zypper ref`
6.  Install the package with `zypper in pawncc`
7.  Run `pawncc` in your shell to test if it's working

The download repository for openSUSE does provide older versions as well (oldest
version: 3.10.7). Just install the version you like (e.g.:
`zypper in pawncc-3.10.8` and run it via `$ pawncc-3.10.8 -Z -O3 [...]`).
Parallel installation is supported.

### With sampctl

If you are a [sampctl][sampctl] user, you are already using this compiler!

### Building from Source

If you are interested in contributing then please first read
[this document][contributing] and ensure you have discussed your proposed
changes before writing any code. Check out [this page][build_source] for
instructions for compiling for your platform.

## Background

The project was originally started as a set of patches aimed to create a
compiler that would be compatible with the compiler used in
[SA-MP (San Andreas Multiplayer)](http://sa-mp.com/).

SA-MP uses a modified version of Pawn 3.2.3664 [1] with Windows-only
executables, and the developers said that they lost the source code for it which
means it can't be ported to other platforms (e.g. Linux) and newly discovered
bugs can't be fixed. So the main goal of the project is to re-create changes
that were previously made by the devs as well as fix all known compiler bugs.

[1] It's worth noting that the version of the AMX embedded into the SA-MP server
seems to be based on an older release of Pawn.

[build_linux]: https://travis-ci.org/pawn-lang/compiler
[build_status_linux]: https://travis-ci.org/pawn-lang/compiler.svg?branch=master
[build_win]: https://ci.appveyor.com/project/Southclaws/compiler/branch/master
[build_status_win]:
  https://ci.appveyor.com/api/projects/status/k112tbr1afrkif0n?svg=true
[team]: https://github.com/openmultiplayer/compiler/graphs/contributors
[original_readme]:
  https://github.com/openmultiplayer/compiler/tree/master/readme_compuphase.txt
[issues]: https://github.com/openmultiplayer/compiler/issues
[bugs]: https://github.com/pawn-lang/compiler/wiki/Known-compiler-bugs
[new]: https://github.com/pawn-lang/compiler/wiki/What's-new
[releases]: https://github.com/openmultiplayer/compiler/releases
[artifacts]:
  https://ci.appveyor.com/project/Southclaws/compiler/branch/master/artifacts
[compat]: https://github.com/pawn-lang/compiler/wiki/Compatibility-mode
[sampctl]: https://github.com/Southclaws/sampctl
[contributing]:
  https://github.com/pawn-lang/compiler/tree/master/.github/CONTRIBUTING.md
[build_source]: https://github.com/pawn-lang/compiler/wiki/Building-From-Source
