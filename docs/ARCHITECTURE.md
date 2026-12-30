# Architecture

QEMU ISO Lab is a layered tool for declaratively running QEMU virtual machines.
A thin shell frontend (`Makefile`) delegates to the Python `vmctl/` package via
a 12-line entry-point shim at `bin/vmctl`. The package reads JSON profiles and
produces isolated per-VM artifacts.

## Block diagram

```text
        ┌─────────────┐                ┌─────────────┐
        │   user      │                │   GitHub    │
        │ (terminal)  │                │   Actions   │
        └──┬───────┬──┘                └──────┬──────┘
           │       │                          │
       make│       │./bin/vmtui               │vmctl boot-check alpine-ci
           ▼       ▼                          │
     ┌──────────┐ ┌──────────┐                │
     │ Makefile │ │ bin/vmtui │◀──────┐       │
     │  (thin   │ │ (dialog-  │       │ runs  │
     │ frontend)│ │  based    │       │       │
     └────┬─────┘ │ wrapper)  │       │       │
          │       └────┬──────┘       │       │
          │            │              │       │
          │  ./bin/vmctl <subcmd>     │       │
          └────────────┼──────────────┘       │
                       ▼                      ▼
              ┌────────────────────────────────────┐
              │   bin/vmctl  (12-line shim)        │
              │   from vmctl.cli import main       │
              └──────────────────┬─────────────────┘
                                 ▼
              ┌────────────────────────────────────┐
              │           vmctl/  (package)        │
              │ ┌────────────────────────────────┐ │
              │ │ cli  →  lifecycle, flash,      │ │
              │ │        import_dev, disk_inspect│ │
              │ │           ↓                    │ │
              │ │ iso · cloud_init · qemu        │ │
              │ │           ↓                    │ │
              │ │ config · runtime · ui          │ │
              │ │           ↓                    │ │
              │ │ errors · state                 │ │
              │ └────────────────────────────────┘ │
              └──┬──────────────┬─────────────┬────┘
                 │ reads        │ fetches     │ writes
                 ▼              ▼             ▼
        ┌────────────────┐ ┌────────┐ ┌─────────────────┐
        │ vms/profiles/  │ │ isos/  │ │ artifacts/<vm>/ │
        │   *.json       │ │        │ │  disk.qcow2|vhd │
        └────────────────┘ └────────┘ │  OVMF_VARS.fd   │
                                      │  cloud-init/    │
                                      │  logs/          │
                                      │  runtime/       │
                                      └────────┬────────┘
                                               │
                                               │ qemu-system-x86_64 ...
                                               ▼
                                        ┌──────────────┐
                                        │  QEMU guest  │
                                        └──────────────┘
```

## What owns what

### Top-level files / dirs

| Component                         | Responsibility                                                        |
|-----------------------------------|-----------------------------------------------------------------------|
| `Makefile`                        | Developer targets only: `install-cli`, `test`, `lint`, `check`, `ci`, `tui`. VM work is `vmctl` |
| `bin/vmctl`                       | 12-line entry-point shim that imports `vmctl.cli.main` from the package |
| `bin/vmtui`                       | Menu wrapper over `vmctl` (fzf when available, dialog fallback); also handles remote SPICE hosts via `vms/remotes.json` |
| `bin/ventoy-prep`, `ventoy-copy`  | Off-flow helpers for Ventoy USB scenarios                              |
| `vmctl/`                          | The Python package — see module table below                            |
| `vms/profiles/*.json`             | Source of truth for VM definitions (`local.json` is git-ignored override) |
| `isos/`                           | ISO cache, populated by `vmctl fetch-iso` (git-ignored)                |
| `artifacts/<vm>/`                 | Per-VM state: disk, EFI vars, cloud-init seed, logs, runtime sockets (git-ignored) |
| `scripts/verify-split.sh`         | Tests + smoke checks bundle, used by the split refactor                |
| `tests/`                          | Python `unittest` suite for `vmctl` and `vmtui`                        |
| `docs/`                           | Architectural notes (this file, `CI_BOOT_STRATEGY.md`)                 |
| `legacy/`                         | Frozen CachyOS bash prototypes, kept for reference, not used           |

### Modules inside `vmctl/`

| Module                    | Lines | Responsibility                                                  |
|---------------------------|-------|-----------------------------------------------------------------|
| `errors.py`               | ~6    | `VMError`. Imports nothing from the package.                    |
| `state.py`                | ~28   | Mutable globals: `ROOT`, `CONFIG_DIR`, `HTTP_USER_AGENT`, ... |
| `ui.py`                   | ~65   | ANSI codes + print/style helpers.                               |
| `runtime.py`              | ~204  | `run`, `run_progress`, `image_info`, path / format helpers.     |
| `config.py`               | ~108  | `load_config`, `validate_vm_profile`, `get_vm`.                 |
| `clone.py`                | ~300  | `vmctl clone`: derived profile (paths, ports, MACs, meta.clone_of) written complete into `local.json`, staged copy of disk/vars/keys/record, guest identity script for Linux guests. |
| `checkpoint.py`           | ~330  | `vmctl checkpoint`: full `qemu-img convert` copies of disk + EFI vars + record under `artifacts/<vm>/checkpoints/<name>/`, staging + rename for create/restore/delete. |
| `vmstate.py`              | ~250  | `artifacts/<vm>/state.json`: install completed / boot verified / origin, disk facts, `summary()` wording for status and the TUI. |
| `iso.py`                  | ~255  | ISO download, validation, discovery, installer extraction.     |
| `cloud_init.py`           | ~192  | cloud-init / autoinstall seed builders.                         |
| `omarchy.py`              | ~210  | Omarchy config rendering and unattended `cidata` builder.       |
| `windows.py`              | ~430  | Windows autounattend.xml + first-logon script, prompt-free ISO. |
| `qemu.py`                 | ~244  | QEMU command builders: machine, firmware, disk, video, audio.   |
| `disk_inspect.py`         | ~242  | `wipefs`, `lsblk`, GPT geometry, `cmd_list_*_devices`.          |
| `flash.py`                | ~214  | `cmd_flash`, `cmd_flash_helper`, sudo re-exec target.           |
| `import_dev.py`           | ~187  | `cmd_import_device`, `cmd_import_helper`, sudo re-exec target.  |
| `ssh.py`                  | ~209  | SSH/SCP helpers: target, base cmds, wait, post-install copy/run.|
| `host_setup.py`           | ~85   | OS detection, install hints, `prompt_yes_no`.                   |
| `libvirt.py`              | ~195  | `export-libvirt`/`unexport-libvirt`: domain XML from the profile, segment networks, NVRAM-preserving undefine. |
| `report.py`               | ~347  | `check-vms --report`: self-contained HTML matrix report, QMP screenshots to PNG. |
| `netlab.py`               | ~447  | Network lab topology (`network_lab`), netplan/Pi-hole rendering, SSH hook, `vmctl lab` helpers. |
| `pfsense.py`              | ~631  | pfSense CE scripted install: config.xml render, ISO graft (`growisofs -M`), CD args, in-place upgrade script. |
| `lifecycle.py`            | ~717  | All other `cmd_*` handlers + background-VM tracking.            |
| `cli.py`                  | ~181  | `build_parser`, `dispatch_internal`, `main`. Wires it together. |

**Import direction**: `errors` ← `state` ← {`ui`, `runtime`} ← `config`/`vmstate`/`iso`/`cloud_init`/`omarchy`/`qemu`/`disk_inspect` ← {`alpine`, `autoyast`, `preseed`, `kickstart`, `windows`} ← {`flash`, `import_dev`, `ssh`, `host_setup`, `report`} ← `netlab` ← {`pfsense`, `libvirt`} ← `lifecycle` ← `cli`. No cycles. Mutable state is always accessed via the module (`from vmctl import state` then `state.ROOT`), never as `from vmctl.state import ROOT` (would capture a stale binding).

## Typical flows

**Install a new VM from scratch:**

1. `vmctl fetch-iso foo` — `vmctl` validates and caches the ISO under `isos/`.
2. `vmctl prep foo` — `vmctl` creates `artifacts/foo/disk.qcow2` and a per-VM EFI vars copy.
3. `vmctl install foo` — `vmctl` boots QEMU with the ISO and the disk attached.
4. `vmctl start foo` (after install completes) — boots the installed disk only.

**Unattended install paths:**

- `vmctl install-unattended foo` is the Ubuntu autoinstall path. It builds
  an autoinstall seed under `artifacts/<vm>/autoinstall/` and boots the
  installer with it attached.
- `vmctl bootstrap-omarchy foo` uses the official ISO's `cidata` format,
  waits for its unattended install to reboot, then starts SSH post-install.
- `./bin/vmctl bootstrap-ubiquity <name>` is Linux Mint: a d-i style seed and a late
  script grafted on a copy of the live ISO (`artifacts/<vm>/ubiquity/install.iso`), Ubiquity
  in automatic mode, the token from the late script on ttyS0, then SSH post-install.
- `./bin/vmctl bootstrap-preseed <name>` is the Debian preseed path. It builds
  preseed artifacts under `artifacts/<vm>/preseed/`, boots headless via serial,
  waits for the completion token, then starts the installed disk for SSH
  post-install work.
- `./bin/vmctl bootstrap-autoyast <name>` is the openSUSE path: `autoyast.py`
  renders the XML profile into an `AUTOINST` seed CD under
  `artifacts/<vm>/autoyast/`, boots the DVD loader kernel with both media on
  SATA CD-ROMs and waits for `==> AutoYaST install complete!`.
- `./bin/vmctl bootstrap-kickstart <name>` is the AlmaLinux/RHEL kickstart
  path. It builds kickstart artifacts under `artifacts/<vm>/kickstart/`, boots
  headless via serial, waits for the completion token, then starts the
  installed disk for SSH post-install work.

**Smoke test under CI:** GitHub Actions runs `vmctl boot-check alpine-ci` under
TCG. `ci.accel` is treated as a CI-only override; local unattended/bootstrap
and boot-check runs default to KVM when available. See
[CI_BOOT_STRATEGY.md](CI_BOOT_STRATEGY.md).

## Where things are NOT

- **No daemon.** `vmctl` is one-shot. Running guests are tracked via PID
  and socket files in `artifacts/<vm>/runtime/`.
- **No global state file.** Each VM is fully described by its profile entry
  plus its `artifacts/<vm>/` directory.
- **No central config.** Behavior overrides go through environment variables
  (`OVMF_CODE`, `VTOYBOOT_VERSION`, ...) or `vms/profiles/local.json`.
- **No schema validator yet.** Profile files are validated ad-hoc inside
  `vmctl`; a formal JSON schema may be added later.

## Adding things

- **A new VM:** add an entry to one of `vms/profiles/*.json`, grouped by family.
  Use `vms/profiles/local.json` for personal-only profiles (git-ignored).
- **A new `vmctl` subcommand:** add a parser in `main()` and a handler function.
  Tests go in `tests/test_vmctl.py`.
- **A new TUI screen:** edit `bin/vmtui`. Use the backend-neutral widgets
  (`menu_choose`, `confirm_box`, `msg_box`, `input_box`) so both the fzf and
  the dialog backend keep working, and shell out to `vmctl` via `run_vmctl`.
