# Pinned ISO checksums

Checksums retrieved from the vendor manifests on 2026-09-07. Hashes are recorded in `iso_sha256` in the profiles, never derived from a local ISO. Debian 13.4.0, Fedora 42 and AlmaLinux 10.1 URLs now use official archives because the original current/release directories no longer serve those images. Their versions are unchanged.

Bliss OS was added on 2026-10-08 using the adjacent vendor checksum retrieved
on 2026-10-07 (not a locally invented pin).

| Profile | ISO | Vendor checksum manifest |
|---|---|---|
| `blissos-16` | `Bliss-v16.9.7-x86_64-OFFICIAL-foss-20241011.iso` | [Vendor SHA-256](https://sourceforge.net/projects/blissos-x86/files/Official/BlissOS16/FOSS/Generic/Bliss-v16.9.7-x86_64-OFFICIAL-foss-20241011.iso.sha256/download) |
| `almalinux-minimal` | `AlmaLinux-10.1-x86_64-minimal.iso` | [Manifest](https://repo.almalinux.org/vault/10.1/isos/x86_64/CHECKSUM) |
| `almalinux-server` | `AlmaLinux-10.1-x86_64-minimal.iso` | [Manifest](https://repo.almalinux.org/vault/10.1/isos/x86_64/CHECKSUM) |
| `alpine-ci` | `alpine-virt-3.24.1-x86_64.iso` | [Manifest](https://dl-cdn.alpinelinux.org/alpine/v3.24/releases/x86_64/alpine-virt-3.24.1-x86_64.iso.sha256) |
| `alpine-ci-installed` | `alpine-virt-3.24.1-x86_64.iso` | [Manifest](https://dl-cdn.alpinelinux.org/alpine/v3.24/releases/x86_64/alpine-virt-3.24.1-x86_64.iso.sha256) |
| `arch-2014` | `archlinux-2014.01.05-dual.iso` (SHA-1, `iso_sha1`: the archive publishes no SHA-256 for it) | [Manifest](https://archive.archlinux.org/iso/2014.01.05/sha1sums.txt) |
| `arch-2019` | `archlinux-2019.12.01-x86_64.iso` (SHA-1, `iso_sha1`) | [Manifest](https://archive.archlinux.org/iso/2019.12.01/sha1sums.txt) |
| `arch-2022` | `archlinux-2022.01.01-x86_64.iso` (SHA-1, `iso_sha1`) | [Manifest](https://archive.archlinux.org/iso/2022.01.01/sha1sums.txt) |
| `arch-2026` | `archlinux-2026.09.01-x86_64.iso` | [Manifest](https://archive.archlinux.org/iso/2026.09.01/sha256sums.txt) |
| `slackware-13.0` | `slackware64-13.0-install-dvd.iso` (MD5, `iso_md5`: the vendor publishes MD5 and a GPG signature) | [Manifest](https://mirrors.slackware.com/slackware/slackware-iso/slackware64-13.0-iso/slackware64-13.0-install-dvd.iso.md5) |
| `slackware-13.37` | `slackware64-13.37-install-dvd.iso` (MD5, `iso_md5`: the vendor publishes MD5 and a GPG signature) | [Manifest](https://mirrors.slackware.com/slackware/slackware-iso/slackware64-13.37-iso/slackware64-13.37-install-dvd.iso.md5) |
| `slackware-14.0` | `slackware64-14.0-install-dvd.iso` (MD5, `iso_md5`: the vendor publishes MD5 and a GPG signature) | [Manifest](https://mirrors.slackware.com/slackware/slackware-iso/slackware64-14.0-iso/slackware64-14.0-install-dvd.iso.md5) |
| `slackware-14.1` | `slackware64-14.1-install-dvd.iso` (MD5, `iso_md5`: the vendor publishes MD5 and a GPG signature) | [Manifest](https://mirrors.slackware.com/slackware/slackware-iso/slackware64-14.1-iso/slackware64-14.1-install-dvd.iso.md5) |
| `slackware-14.2` | `slackware64-14.2-install-dvd.iso` (MD5, `iso_md5`: the vendor publishes MD5 and a GPG signature) | [Manifest](https://mirrors.slackware.com/slackware/slackware-iso/slackware64-14.2-iso/slackware64-14.2-install-dvd.iso.md5) |
| `slackware-15.0` | `slackware64-15.0-install-dvd.iso` (MD5, `iso_md5`: the vendor publishes MD5 and a GPG signature) | [Manifest](https://mirrors.slackware.com/slackware/slackware-iso/slackware64-15.0-iso/slackware64-15.0-install-dvd.iso.md5) |
| `debian-bios` | `debian-13.4.0-amd64-netinst.iso` | [Manifest](https://cdimage.debian.org/mirror/cdimage/archive/13.4.0/amd64/iso-cd/SHA256SUMS) |
| `debian-efi` | `debian-13.4.0-amd64-netinst.iso` | [Manifest](https://cdimage.debian.org/mirror/cdimage/archive/13.4.0/amd64/iso-cd/SHA256SUMS) |
| `debian-gnome-live` | `debian-live-13.4.0-amd64-gnome.iso` | [Manifest](https://cdimage.debian.org/mirror/cdimage/archive/13.4.0-live/amd64/iso-hybrid/SHA256SUMS) |
| `debian-netinst` | `debian-13.4.0-amd64-netinst.iso` | [Manifest](https://cdimage.debian.org/mirror/cdimage/archive/13.4.0/amd64/iso-cd/SHA256SUMS) |
| `debian-server` | `debian-13.4.0-amd64-netinst.iso` | [Manifest](https://cdimage.debian.org/mirror/cdimage/archive/13.4.0/amd64/iso-cd/SHA256SUMS) |
| `fedora-cinnamon` | `Fedora-Cinnamon-Live-x86_64-42-1.1.iso` | [Manifest](https://archives.fedoraproject.org/pub/archive/fedora/linux/releases/42/Spins/x86_64/iso/Fedora-Spins-42-1.1-x86_64-CHECKSUM) |
| `fedora-server` | `Fedora-Server-netinst-x86_64-42-1.1.iso` | [Manifest](https://archives.fedoraproject.org/pub/archive/fedora/linux/releases/42/Server/x86_64/iso/Fedora-Server-42-1.1-x86_64-CHECKSUM) |
| `fedora-server-efi` | `Fedora-Server-netinst-x86_64-42-1.1.iso` | [Manifest](https://archives.fedoraproject.org/pub/archive/fedora/linux/releases/42/Server/x86_64/iso/Fedora-Server-42-1.1-x86_64-CHECKSUM) |
| `fedora-silverblue` | `Fedora-Silverblue-ostree-x86_64-44-1.7.iso` | [Manifest](https://dl.fedoraproject.org/pub/fedora/linux/releases/44/Silverblue/x86_64/iso/Fedora-Silverblue-44-1.7-x86_64-CHECKSUM) |
| `fedora-workstation` | `Fedora-Workstation-Live-42-1.1.x86_64.iso` | [Manifest](https://archives.fedoraproject.org/pub/archive/fedora/linux/releases/42/Workstation/x86_64/iso/Fedora-Workstation-42-1.1-x86_64-CHECKSUM) |
| `fedora-xfce` | `Fedora-Xfce-Live-42-1.1.x86_64.iso` | [Manifest](https://archives.fedoraproject.org/pub/archive/fedora/linux/releases/42/Spins/x86_64/iso/Fedora-Spins-42-1.1-x86_64-CHECKSUM) |
| `freebsd-installer` | `FreeBSD-14.3-RELEASE-amd64-disc1.iso` | [Manifest](http://ftp-archive.freebsd.org/pub/FreeBSD-Archive/old-releases/amd64/amd64/ISO-IMAGES/14.3/CHECKSUM.SHA256-FreeBSD-14.3-RELEASE-amd64) |
| `redox` | `redox_desktop_x86_64_2024-09-07_1225_livedisk.iso` (from its `.iso.zst`) | [SHA256SUM](https://static.redox-os.org/releases/0.9.0/x86_64/SHA256SUM), hash of the `.zst` archive in `iso_archive.sha256` |
| `kali-live` | `kali-linux-2026.4-live-amd64.iso` | [Manifest](https://cdimage.kali.org/kali-2026.4/SHA256SUMS) |
| `kde-neon-user` | `neon-user-desk-20261025-1825.iso` | [Vendor .sha256sum](https://files.kde.org/neon/images/desktop/user/current/neon-user-desk-20261025-1825.sha256sum) (retrieved 2026-11-05: the dated `desktop/<stamp>/` directories are gone, images now live under `desktop/user/current/`) |
| `kubuntu-24.04` | `ubuntu-24.04.4-live-server-amd64.iso` | [Manifest](https://releases.ubuntu.com/24.04.4/SHA256SUMS) |
| `linuxmint-cinnamon` | `linuxmint-22.3-cinnamon-64bit.iso` | [Manifest](https://mirrors.edge.kernel.org/linuxmint/stable/22.3/sha256sum.txt) |
| `lubuntu-24.04` | `ubuntu-24.04.4-live-server-amd64.iso` | [Manifest](https://releases.ubuntu.com/24.04.4/SHA256SUMS) |
| `lubuntu-lab` | `ubuntu-22.04.5-live-server-amd64.iso` | [Manifest](https://releases.ubuntu.com/22.04.5/SHA256SUMS) |
| `pihole-lab` | `ubuntu-22.04.5-live-server-amd64.iso` | [Manifest](https://releases.ubuntu.com/22.04.5/SHA256SUMS) |
| `pearos-nicecore-installer` | `pearOS-NiceC0re-2026.09-x86_64.iso` | [Index](https://pearos.xyz/assets/data/nicecore-versions.json) |
| `pearos-nicecore` | `pearOS-NiceC0re-2026.09-x86_64.iso` | [Index](https://pearos.xyz/assets/data/nicecore-versions.json) |
| `popos-cosmic` | `pop-os_24.04_amd64_generic_22.iso` | [Manifest](https://iso.pop-os.org/24.04/amd64/generic/22/SHA256SUMS) |
| `rocky-9` | `Rocky-9.8-x86_64-minimal.iso` | [Manifest](https://dl.rockylinux.org/vault/rocky/9.8/isos/x86_64/Rocky-9.8-x86_64-minimal.iso.CHECKSUM) (vault since 2026-11-30: 9.9 replaced 9.8 under `pub/rocky/9/`, same medium and hash) |
| `ubuntu-budgie-24.04` | `ubuntu-24.04.4-live-server-amd64.iso` | [Manifest](https://releases.ubuntu.com/24.04.4/SHA256SUMS) |
| `ubuntu-8.04-desktop` | `ubuntu-8.04.4-desktop-amd64.iso` | [Manifest](https://old-releases.ubuntu.com/releases/8.04.4/SHA256SUMS) |
| `ubuntu-10.04-desktop` | `ubuntu-10.04.4-desktop-amd64.iso` | [Manifest](https://old-releases.ubuntu.com/releases/10.04.4/SHA256SUMS) |
| `ubuntu-12.04-desktop` | `ubuntu-12.04.5-desktop-amd64.iso` | [Manifest](https://old-releases.ubuntu.com/releases/12.04.5/SHA256SUMS) |
| `ubuntu-14.04-desktop` | `ubuntu-14.04.6-desktop-amd64.iso` | [Manifest](https://releases.ubuntu.com/14.04/SHA256SUMS) |
| `ubuntu-16.04-desktop` | `ubuntu-16.04.7-desktop-amd64.iso` | [Manifest](https://releases.ubuntu.com/16.04/SHA256SUMS) |
| `ubuntu-18.04-desktop` | `ubuntu-18.04.6-desktop-amd64.iso` | [Manifest](https://releases.ubuntu.com/18.04/SHA256SUMS) |
| `ubuntu-20.04-desktop` | `ubuntu-20.04.6-desktop-amd64.iso` | [Manifest](https://releases.ubuntu.com/20.04/SHA256SUMS) |
| `ubuntu-22.04-desktop` | `ubuntu-22.04.5-desktop-amd64.iso` | [Manifest](https://releases.ubuntu.com/22.04/SHA256SUMS) |
| `ubuntu-24.04-desktop` | `ubuntu-24.04.4-desktop-amd64.iso` | [Manifest](https://releases.ubuntu.com/24.04/SHA256SUMS) |
| `ubuntu-8.04` | `ubuntu-8.04.4-alternate-amd64.iso` | [Manifest](https://old-releases.ubuntu.com/releases/8.04.4/SHA256SUMS) |
| `ubuntu-10.04` | `ubuntu-10.04.4-alternate-amd64.iso` | [Manifest](https://old-releases.ubuntu.com/releases/10.04.4/SHA256SUMS) |
| `ubuntu-12.04` | `ubuntu-12.04.5-alternate-amd64.iso` | [Manifest](https://old-releases.ubuntu.com/releases/12.04.5/SHA256SUMS) |
| `ubuntu-14.04` | `ubuntu-14.04.6-server-amd64.iso` | [Manifest](https://releases.ubuntu.com/14.04/SHA256SUMS) |
| `ubuntu-16.04` | `ubuntu-16.04.7-server-amd64.iso` | [Manifest](https://releases.ubuntu.com/16.04/SHA256SUMS) |
| `ubuntu-18.04` | `ubuntu-18.04.6-server-amd64.iso` | [Manifest](https://cdimage.ubuntu.com/ubuntu/releases/18.04/release/SHA256SUMS) |
| `ubuntu-20.04` | `ubuntu-20.04.6-live-server-amd64.iso` | [Manifest](https://releases.ubuntu.com/20.04/SHA256SUMS) |
| `ubuntu-22.04` | `ubuntu-22.04.5-live-server-amd64.iso` | [Manifest](https://releases.ubuntu.com/22.04/SHA256SUMS) |
| `ubuntu-26.04` | `ubuntu-26.04-live-server-amd64.iso` | [Manifest](https://releases.ubuntu.com/resolute/SHA256SUMS) |
| `ubuntu-26.10` | `ubuntu-26.10-live-server-amd64.iso` | [Manifest](https://releases.ubuntu.com/26.10/SHA256SUMS) |
| `ubuntu-desktop-live` | `ubuntu-26.04-desktop-amd64.iso` | [Manifest](https://releases.ubuntu.com/resolute/SHA256SUMS) |
| `ubuntu-mate-24.04` | `ubuntu-24.04.4-live-server-amd64.iso` | [Manifest](https://releases.ubuntu.com/24.04.4/SHA256SUMS) |
| `ubuntu-niri` | `ubuntu-26.04-live-server-amd64.iso` | [Manifest](https://releases.ubuntu.com/resolute/SHA256SUMS) |
| `ubuntu-server-ci` | `ubuntu-26.04-live-server-amd64.iso` | [Manifest](https://releases.ubuntu.com/resolute/SHA256SUMS) |
| `ubuntu-server-live` | `ubuntu-26.04-live-server-amd64.iso` | [Manifest](https://releases.ubuntu.com/resolute/SHA256SUMS) |
| `void-xfce` | `void-live-x86_64-20250202-xfce.iso` | [Manifest](https://repo-default.voidlinux.org/live/current/sha256sum.txt) |
| `xubuntu-24.04` | `ubuntu-24.04.4-live-server-amd64.iso` | [Manifest](https://releases.ubuntu.com/24.04.4/SHA256SUMS) |

Discovery remains enabled for `alpine-niri` and `fedora-niri-dms`; neither is a pinned image even though its fallback URL contains a version. They intentionally have no static checksum. Rolling/current images (Arch, CachyOS, openSUSE, KDE neon and NixOS) are unchanged. The `ubuntu-*-desktop` and `ubuntu-*-unattended` history profiles were pinned on 2026-09-12 from the same vendor manifests (old-releases.ubuntu.com for the EOL releases).

`reactos` downloads itself since 2026-09-26: `iso_url` is SourceForge's `ReactOS-0.4.16-i386.zip` and `iso_archive` names the ISO inside it (`vmctl` unzips it and removes the zip). SourceForge publishes no SHA-256 for either. The ISO's `iso_sha256` (`6f15ca6e…6855`, 406,847,488 bytes) was measured from that download on 2026-09-12 and matched again from a fresh download of the zip (`e5851510…4ce2a`) on 2026-09-26: a repository content pin, not a vendor checksum. The zip is not pinned: the ISO extracted from it is.

Windows and pfSense use user-supplied media without a vendor checksum source in the catalog. EndeavourOS is also supplied locally. Omarchy retains its existing pinned checksum.

`pearos-nicecore-installer` and `pearos-nicecore` share one user-supplied medium with a vendor checksum. Since August 2026
every `https://iso.pearos.xyz/iso/...` URL requires a signed link: the plain URL published
in the vendor's [NiceC0re release index](https://pearos.xyz/assets/data/nicecore-versions.json)
answers `302` to a download-expired page, so `vmctl fetch-iso` cannot resolve it and the
profile carries no `iso_url`. Download the ISO from https://pearos.xyz/download/ (the
pay-what-you-want gate mints a free signed link) and save it under `isos/`. The size and
SHA-256 in the profile come from that index, which publishes them per release; a new build
lands monthly and older ones are retired, so refreshing the pin is maintenance.

Run the read-only cache audit against the checkout that owns the ISOs:

```bash
python3 tools/verify_profile_isos.py --iso-root /path/to/checkout
```

Missing files are reported without downloading anything; mismatches print expected and actual digests and produce exit status 1. Files are never modified or removed. The former Alpine `latest-stable` cache filename is also checked against the newly pinned CI release when present.

## Pinned packages that are not ISOs

| Profile | File | Pin |
|---|---|---|
| `windows-7` | `qemu-ga-win-101.1.0-1.el7ev-x86_64.msi` (`windows_config.guest_agent_msi`) | `157f71a5f118883666ba068dd1dc140a8a3f0261c66151f5e1044396c6ea89e6` |

This one is different in kind from every row above, and the difference matters. The
[archive directory](https://fedorapeople.org/groups/virt/virtio-win/direct-downloads/archive-qemu-ga/qemu-ga-win-101.1.0-1.el7ev/)
publishes the two MSIs and no checksum manifest, so the hash was measured from the HTTPS download
on 2026-09-07 (2,228,736 bytes): it is a repository content pin against later drift or a truncated
download, not a vendor-verified checksum. The rule for the ISO rows still holds — a mismatch there
is never resolved by writing the local hash into the profile.

## Local cache audit, 2026-09-07

The audit found 14 matching files, 2 mismatches and 5 missing paths (the pinned Alpine file is missing but its legacy cache name matches). No local media was changed.

```text
PASS AlmaLinux-10.1-x86_64-minimal.iso: 049efd183a5a841dd432b3427eb6faa7deb3bf6c6bf2c63cbffa024b9c651725
MISMATCH Fedora-Cinnamon-Live-x86_64-42-1.1.iso
  expected: 673e96e3c8defa8245df35fd722bab207df74011c4fc32b71578294a33e979ba
  actual:   90841478de146cbbd48584480af43664e7b61d38f86521393338365681bfeb8f
PASS Fedora-Server-netinst-x86_64-42-1.1.iso: 231f3e0d1dc8f565c01a9f641b3d16c49cae44530074bc2047fe2373a721c82f
PASS Fedora-Silverblue-ostree-x86_64-44-1.7.iso: 9ccec9b075a0a4358a7209b2667156aaeeec3a6a3c8d71cada45b57fca9b4682
MISMATCH Fedora-Workstation-Live-42-1.1.x86_64.iso
  expected: 98958d80e8a80eabe61275337f969c8e2212adc3a223d9bbdab9411bb1c95cba
  actual:   b58bf7b52c22eed95f797216be177c3b4042785ee1506aca73e62d3b82c27382
MISSING Fedora-Xfce-Live-42-1.1.x86_64.iso
PASS FreeBSD-14.3-RELEASE-amd64-disc1.iso: f564822bc72d420d1e1a6faacb72f6056d828fcf539dfafd52e08503ef5fab68
PASS Rocky-9.8-x86_64-minimal.iso: d338032cd1cdd41c67139f2f71b4c832c8e4a21943106519db9c7137df7a63d4
MISSING alpine-virt-3.24.1-x86_64.iso
PASS alpine-virt-latest-stable-x86_64.iso: e73a6241bd5f3c5c2d4d38c02cc52c378c0415a7c888bd292066bf36e0f41a39
PASS debian-13.4.0-amd64-netinst.iso: 0b813535dd76f2ea96eff908c65e8521512c92a0631fd41c95756ffd7d4896dc
PASS debian-live-13.4.0-amd64-gnome.iso: 2c87761c60115c9323f306f386c2253eb4fc21e050187ab2bceede9da64713e3
MISSING kali-linux-2026.2-live-amd64.iso
PASS linuxmint-22.3-cinnamon-64bit.iso: a081ab202cfda17f6924128dbd2de8b63518ac0531bcfe3f1a1b88097c459bd4
PASS omarchy-4.0.2.iso: 2ef8e624aa1bec7e277e28056b8535a6c9373ba48d7ede3f1a01cb6d2373cfb8
MISSING pop-os_24.04_amd64_generic_22.iso
PASS ubuntu-22.04.5-live-server-amd64.iso: 9bc6028870aef3f74f4e16b900008179e78b130e6b0b9a140635434a46aa98b0
PASS ubuntu-24.04.4-live-server-amd64.iso: e907d92eeec9df64163a7e454cbc8d7755e8ddc7ed42f99dbc80c40f1a138433
PASS ubuntu-26.04-desktop-amd64.iso: 487f87faaf547ea30e0aba4d5b53346292571256b25333a978db1692bcee9dd2
PASS ubuntu-26.04-live-server-amd64.iso: dec49008a71f6098d0bcfc822021f4d042d5f2db279e4d75bdd981304f1ca5d9
MISSING void-live-x86_64-20250202-xfce.iso
```

## Batch A additions (2026-09-13)

- `debian-xfce` reuses `debian-13.4.0-amd64-netinst.iso`, SHA-256 `0b813535dd76f2ea96eff908c65e8521512c92a0631fd41c95756ffd7d4896dc`, rechecked against the [Debian vendor manifest](https://cdimage.debian.org/mirror/cdimage/archive/13.4.0/amd64/iso-cd/SHA256SUMS). The [installer manual](https://www.debian.org/releases/trixie/amd64/apbs04.en.html) documents task selection; [task-xfce-desktop](https://packages.debian.org/trixie/task-xfce-desktop) depends on LightDM.

- `debian-kde`: `debian-13.4.0-amd64-netinst.iso`, SHA-256 `0b813535dd76f2ea96eff908c65e8521512c92a0631fd41c95756ffd7d4896dc`. Reuses the Debian 13.4.0 [vendor manifest](https://cdimage.debian.org/mirror/cdimage/archive/13.4.0/amd64/iso-cd/SHA256SUMS), checked 2026-09-13; display manager from [task dependencies](https://packages.debian.org/trixie/task-kde-desktop).

- `debian-gnome`: `debian-13.4.0-amd64-netinst.iso`, SHA-256 `0b813535dd76f2ea96eff908c65e8521512c92a0631fd41c95756ffd7d4896dc`. Reuses the Debian 13.4.0 [vendor manifest](https://cdimage.debian.org/mirror/cdimage/archive/13.4.0/amd64/iso-cd/SHA256SUMS), checked 2026-09-13; display manager from [task dependencies](https://packages.debian.org/trixie/task-gnome-desktop).

- `ubuntu-unity-24.04`: `ubuntu-24.04.4-live-server-amd64.iso`, SHA-256 `e907d92eeec9df64163a7e454cbc8d7755e8ddc7ed42f99dbc80c40f1a138433`. Reuses the [Ubuntu 24.04.4 vendor manifest](https://releases.ubuntu.com/24.04.4/SHA256SUMS). [Metapackage dependencies](https://packages.ubuntu.com/noble/ubuntu-unity-desktop) checked 2026-09-13.

- `ubuntu-cinnamon-24.04`: `ubuntu-24.04.4-live-server-amd64.iso`, SHA-256 `e907d92eeec9df64163a7e454cbc8d7755e8ddc7ed42f99dbc80c40f1a138433`. Reuses the [Ubuntu 24.04.4 vendor manifest](https://releases.ubuntu.com/24.04.4/SHA256SUMS). [Metapackage dependencies](https://packages.ubuntu.com/noble/ubuntucinnamon-desktop) checked 2026-09-13.

- `ubuntustudio-24.04`: `ubuntu-24.04.4-live-server-amd64.iso`, SHA-256 `e907d92eeec9df64163a7e454cbc8d7755e8ddc7ed42f99dbc80c40f1a138433`. Reuses the [Ubuntu 24.04.4 vendor manifest](https://releases.ubuntu.com/24.04.4/SHA256SUMS). [Metapackage dependencies](https://packages.ubuntu.com/noble/ubuntustudio-desktop) checked 2026-09-13. SDDM is pulled by [ubuntustudio-default-settings](https://packages.ubuntu.com/noble/ubuntustudio-default-settings).

- `edubuntu-24.04`: `ubuntu-24.04.4-live-server-amd64.iso`, SHA-256 `e907d92eeec9df64163a7e454cbc8d7755e8ddc7ed42f99dbc80c40f1a138433`. Reuses the [Ubuntu 24.04.4 vendor manifest](https://releases.ubuntu.com/24.04.4/SHA256SUMS). [Metapackage dependencies](https://packages.ubuntu.com/noble/edubuntu-desktop) checked 2026-09-13.

- `fedora-kde`: `Fedora-Everything-netinst-x86_64-44-1.7.iso`, SHA-256 `bd285201494dd0ba09b54d05ac707de1401668b8512a573edb5922dcf9d7067e`. [Vendor signed CHECKSUM](https://dl.fedoraproject.org/pub/fedora/linux/releases/44/Everything/x86_64/iso/Fedora-Everything-44-1.7-x86_64-CHECKSUM), retrieved 2026-09-13 (signature supplied by vendor; not independently verified here).

- `fedora-kinoite`: `Fedora-Kinoite-ostree-x86_64-44-1.7.iso`, SHA-256 `4a944312b4e861ab625fd9786957174ef122a8a406bbb54caba7665e0d9f0e92`. [Vendor signed CHECKSUM](https://dl.fedoraproject.org/pub/fedora/linux/releases/44/Kinoite/x86_64/iso/Fedora-Kinoite-44-1.7-x86_64-CHECKSUM), retrieved 2026-09-13 (signature supplied by vendor; not independently verified here).

- `kali`: `kali-linux-2026.4-installer-netinst-amd64.iso`, SHA-256 `8ea71439566a95a8eee88ee169ecef7e2b570c96d9298ee49a891c5256980006`. [Vendor SHA256SUMS](https://cdimage.kali.org/kali-2026.4/SHA256SUMS), retrieved 2026-12-30, its signature verified with the 2025 key of the Kali archive keyring. [Official preseed examples](https://www.kali.org/docs/general-use/kali-preseeding/) and [Xfce answer file](https://gitlab.com/kalilinux/recipes/kali-preseed-examples/-/blob/main/xfce-default.cfg) provide the task selection and mirror.

- `centos-stream-10`: since 2026-12-12 (profile 1.0.5) the vendor's fixed name `CentOS-Stream-10-latest-x86_64-boot.iso`, with no static hash: `iso_sha256_url` reads the vendor's [per-file SHA256SUM](https://mirror.stream.centos.org/10-stream/BaseOS/x86_64/iso/CentOS-Stream-10-latest-x86_64-boot.iso.SHA256SUM) on every use, pins the download to it and replaces a cached ISO the vendor has superseded, as for openSUSE's `-Current.iso`. The dated composes it replaces left the mirror every three to four weeks and broke the weekly link check each time (20260914.0 before 2026-10-01, 20260930.0 before 2026-10-12, 20261013.0 before 2026-10-26, 20261103.0 before 2026-11-30, 20261130.0 before 2026-12-12). A static hash must never be attached to `latest`: it would hold only until the next compose.

## Batch B: FreeBSD

`freebsd` reuses the vendor-pinned FreeBSD 14.3 disc1 and SHA-256
`f564822bc72d420d1e1a6faacb72f6056d828fcf539dfafd52e08503ef5fab68`
from the [release manifest](http://ftp-archive.freebsd.org/pub/FreeBSD-Archive/old-releases/amd64/amd64/ISO-IMAGES/14.3/CHECKSUM.SHA256-FreeBSD-14.3-RELEASE-amd64),
re-fetched and matched on 2026-09-14, as already recorded for the manual `freebsd-installer` profile. Generated install media carry no vendor hash.

## Archives: pfSense CE and ReactOS (2026-09-26)

`pfsense-lab` downloads `pfSense-CE-2.7.2-RELEASE-amd64.iso.gz` from Netgate's own mirror
(`atxfiles.netgate.com/mirror/downloads/`). `iso_archive.sha256` is the vendor's hash of that
archive, `883fb7bc64fe548442ed007911341dd34e178449f8156ad65f7381a02b7cd9e4`, from the
[.sha256 file next to it](https://atxfiles.netgate.com/mirror/downloads/pfSense-CE-2.7.2-RELEASE-amd64.iso.gz.sha256).
The ISO's `iso_sha256`, `441005f79ea0c155bc4b830a2b4207f8c0804cf7b075d2a6489c0a136cbc5d51`
(874,672,128 bytes), is derived: it is the hash of that vendor-verified archive once decompressed,
and it matched the ISO the maintainer had used for every live pfSense run.
`vmctl` checks the archive against the vendor hash before unpacking, then the ISO against its own.
Since 2026-12-30 (profile 1.0.1) a second source follows Netgate's, whose file hosts did not answer from
2026-12-21 on: the [copy on archive.org](https://archive.org/details/pfSense-CE-iso-2.7.2-RELEASE-amd64)
of the same archive, held to the same vendor hash.


## Hobby systems (2026-09-26)

`redox` pins the SHA-256 that Redox publishes for the compressed `.iso.zst` (vendor
`SHA256SUM`, matched on download); the ISO unpacked from it is validated as ISO 9660 only.
`kolibrios` follows the rolling nightly `latest-iso.7z` and pins nothing: the nightly is rebuilt
under the same file name, and on 2026-09-26 the `sha256sums.txt` next to it did not match the
archive the server returned. `menuetos` is a user-supplied medium (Google Drive links behind a
license page, no checksum published).

## History installers and OPNsense (2026-09-29)

Manual profiles added ahead of their unattended flows, each pinned to the vendor's own manifest:

- `opensuse-leap-16`: `agama-installer.x86_64-Leap_16.0.iso`, SHA-256 `cf852fe260bf1c514550da271ca140d2e1e40f9f70f80d97ab0cdc6bb4f0e749` ([vendor .sha256](https://download.opensuse.org/distribution/leap/16.0/installer/iso/agama-installer.x86_64-Leap_16.0.iso.sha256)).
- `devuan-netinst`: `devuan_excalibur_6.1.1_amd64_netinstall.iso`, SHA-256 `87be42bfcec010f90f86444b404c1efeefbdc9b08a2e82f766d6defefdf654e4` ([SHA256SUMS.txt](https://files.devuan.org/devuan_excalibur/installer-iso/SHA256SUMS.txt)).
- `centos-5`: `CentOS-5.11-x86_64-netinstall.iso`, SHA-256 `9729c04a8a3ba57ed4e34ee5b96522879e6a3bcbf5582c3b6bcfd02bcfbacf8c` ([sha256sum.txt](https://vault.centos.org/5.11/isos/x86_64/sha256sum.txt)).
- `centos-6`: `CentOS-6.10-x86_64-minimal.iso`, SHA-256 `7c0dee2a0494dabd84809b72ddb4b761f9ef92b78a506aef709b531c54d30770` ([sha256sum.txt](https://vault.centos.org/6.10/isos/x86_64/sha256sum.txt)).
- `centos-7`: `CentOS-7-x86_64-Minimal-2009.iso`, SHA-256 `07b94e6b1a0b0260b94c83d6bb76b26bf7a310dc78d7a9c7432809fb9bc6194a` ([sha256sum.txt](https://vault.centos.org/7.9.2009/isos/x86_64/sha256sum.txt)).
- `centos-8`: `CentOS-8.5.2111-x86_64-boot.iso`, SHA-256 `9602c69c52d93f51295c0199af395ca0edbe35e36506e32b8e749ce6c8f5b60a` ([CHECKSUM](https://vault.centos.org/8.5.2111/isos/x86_64/CHECKSUM)).
- `opnsense`: the vendor hashes the compressed `OPNsense-25.7-dvd-amd64.iso.bz2`, SHA-256 `fa4b30df3f5fd7a2b1a1b2bdfaecfe02337ee42f77e2d0ae8a60753ea7eb153e` ([checksums](https://pkg.opnsense.org/releases/25.7/OPNsense-25.7-checksums-amd64.sha256)), pinned in `iso_archive.sha256` like pfSense's `.iso.gz`; the unpacked ISO is validated as ISO 9660 only.

## Rolling media: checked against the vendor on every use (2026-10-02)

openSUSE publishes Tumbleweed's NET image and Slowroll's DVD under names that never change
(`openSUSE-Tumbleweed-NET-x86_64-Current.iso`, `openSUSE-Slowroll-DVD-x86_64-Media.iso`), so no
hash can be pinned in the profile. These profiles carry `iso_sha256_url` instead, the vendor's
`.sha256` next to the image: `iso.ensure_iso` reads it before every use, replaces a cached copy
that no longer matches and validates the new download against it. Offline (or with no hash in
the file) the cache is used as it is, with a warning. Kernel and initrd extracted from a medium
carry a `.source` stamp and are extracted again when the medium changes.

Why: on 2026-10-01/02 the three Tumbleweed rows of the matrix stopped for an hour each on a YaST
dialog refusing `grub2-efi` "on this architecture". The cached NET image was 13 days old; its
initrd no longer matched the installation system linuxrc loads from today's repository
(`libpy2ag_hwprobe.so.2: libhd.so.26: cannot open shared object file`), so YaST could not detect
the architecture. With the current image (Snapshot20260930) `opensuse-tumbleweed-net` passed in 12 minutes.

| Profile | ISO | Vendor checksum |
|---|---|---|
| `opensuse-tumbleweed-autoyast`, `opensuse-tumbleweed-kde`, `opensuse-tumbleweed-net` | `openSUSE-Tumbleweed-NET-x86_64-Current.iso` | [.sha256](https://ftp.gwdg.de/pub/opensuse/tumbleweed/iso/openSUSE-Tumbleweed-NET-x86_64-Current.iso.sha256) |
| `ubuntu-24.04-cloud` | `ubuntu-24.04-minimal-cloudimg-amd64.img` (a cloud image, not an ISO: `bootstrap-cloudimg`; the `release/` build moves, and `SHA256SUMS` lists every file of the directory, so `published_sha256` takes the line naming this one) | [SHA256SUMS](https://cloud-images.ubuntu.com/minimal/releases/noble/release/SHA256SUMS) |
| `opensuse-slowroll` | `openSUSE-Slowroll-DVD-x86_64-Media.iso` | [.sha256](https://ftp.gwdg.de/pub/opensuse/slowroll/iso/openSUSE-Slowroll-DVD-x86_64-Media.iso.sha256) |

## Cloud bases added 2026-10-18

- Alpine 3.22.4 BIOS NoCloud (`alpine-cloud-base`): fixed
  [official qcow2](https://dl-cdn.alpinelinux.org/alpine/v3.22/releases/cloud/nocloud_alpine-3.22.4-x86_64-bios-cloudinit-r0.qcow2),
  `iso_sha512` copied from its [vendor SHA-512](https://dl-cdn.alpinelinux.org/alpine/v3.22/releases/cloud/nocloud_alpine-3.22.4-x86_64-bios-cloudinit-r0.qcow2.sha512).
  The file contains a bare 128-digit SHA-512, not SHA-512/256; no discovery and no locally computed pin.
  The published cloud-init variant is about 174 MiB (larger than Tiny Cloud).
- Debian 12 genericcloud: [official SHA512SUMS](https://cloud.debian.org/images/cloud/bookworm/latest/SHA512SUMS),
  selected by the exact `debian-12-genericcloud-amd64.qcow2` filename through `iso_sha512_url`.
  The moving `latest` URL is checked on use, like Ubuntu's moving release images.
- Ubuntu 22.04 minimal: [Jammy SHA256SUMS](https://cloud-images.ubuntu.com/minimal/releases/jammy/release/SHA256SUMS).
- Ubuntu 20.04 minimal: [Focal SHA256SUMS](https://cloud-images.ubuntu.com/minimal/releases/focal/release/SHA256SUMS).

`iso_sha512` verifies a fixed digest; `iso_sha512_url` performs the same published-manifest lookup
as `iso_sha256_url`, pins downloads and checks cached images. Offline use retains the existing
warning/cache behavior. Multi-file manifests must contain the requested filename; a single-file
manifest can use the vendor's other filename (the openSUSE Current/Snapshot convention).
