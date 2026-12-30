import shutil
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import vmctl.autoyast  # noqa: E402
import vmctl.config  # noqa: E402
import vmctl.kickstart  # noqa: E402
import vmctl.netlab  # noqa: E402
import vmctl.nixos  # noqa: E402
import vmctl.pearos  # noqa: E402
import vmctl.pfsense  # noqa: E402
import vmctl.preseed  # noqa: E402
import vmctl.reactos  # noqa: E402
import vmctl.state  # noqa: E402
import vmctl.windows  # noqa: E402


class RepositoryProfileCatalogTests(unittest.TestCase):
    def test_repository_catalog_contains_first_wave_profiles(self):
        # Validate the tracked catalog alone: the developer's gitignored
        # vms/profiles/local.json must not be able to change this outcome.
        original_root = vmctl.state.ROOT
        original_config_dir = vmctl.state.CONFIG_DIR
        with tempfile.TemporaryDirectory() as tmp:
            profiles_dir = Path(tmp) / "vms" / "profiles"
            profiles_dir.mkdir(parents=True)
            for profile_path in (ROOT / "vms" / "profiles").glob("*.json"):
                if profile_path.name != "local.json":
                    shutil.copy(profile_path, profiles_dir / profile_path.name)
            try:
                vmctl.state.ROOT = Path(tmp)
                vmctl.state.CONFIG_DIR = Path(tmp) / "vms"
                cfg = vmctl.config.load_config()
            finally:
                vmctl.state.ROOT = original_root
                vmctl.state.CONFIG_DIR = original_config_dir

        for profile in (
            "alpine-ci-installed",
            "debian-efi",
            "debian-bios",
            "ubuntu-server-ci",
            "fedora-server-efi",
            "freebsd-installer",
            "arch-omarchy-nvidia",
            "fedora-niri-dms",
            "alpine-niri",
            "cachyos-nvidia",
            "windows-11",
            "windows-10",
            "pfsense-lab",
            "pihole-lab",
            "lubuntu-lab",
            "windows-7",
            "lubuntu-24.04",
            "kubuntu-24.04",
            "xubuntu-24.04",
            "ubuntu-mate-24.04",
            "ubuntu-budgie-24.04",
            "rocky-9",
            "fedora-silverblue",
            "opensuse-tumbleweed-autoyast",
            "ubuntu-8.04-desktop",
            "ubuntu-24.04-desktop",
            "reactos",
        ):
            self.assertIn(profile, cfg["vms"])

        # Live PASS dates recorded by the maintainer (docs/PROFILE_TODO.md): the whole unattended
        # matrix on 2026-09-09 (clean reinstall, TIMEOUT=3600), the Windows templates on 2026-09-06.
        verified_matrix = {
            "alpine-niri", "cachyos-desktop", "cachyos-nvidia", "arch-noctalia", "arch-dms", "arch-dms-nvidia",
            "arch-omarchy-nvidia", "debian-server", "ubuntu-niri", "fedora-niri-dms", "fedora-silverblue",
            "pfsense-lab", "pihole-lab", "lubuntu-lab", "opensuse-tumbleweed-autoyast", "almalinux-server",
            "rocky-9", "lubuntu-24.04", "kubuntu-24.04", "xubuntu-24.04", "ubuntu-mate-24.04",
            "ubuntu-budgie-24.04", "ubuntu-gnome-24.04", "windows-7", "windows-10",
            "windows-11",
        }
        verified_templates = {"windows-10-installer", "windows-11-installer"}
        # The Ubuntu desktop history: clean reinstall of each with the final recipe on 2026-09-12.
        verified_history = {f"ubuntu-{v}" for v in ("8.04", "10.04", "12.04", "14.04", "16.04", "18.04", "20.04", "22.04")} | {"reactos"}
        # Batch A (docs/PROFILE_TODO.md): nine passed live on the evening of 2026-09-13; debian-kde and
        # kali passed after midnight, alone, once the shared bandwidth and the Kali preseed were sorted.
        verified_batch_a = {
            "centos-stream-10", "fedora-kde", "fedora-kinoite", "debian-xfce", "debian-gnome",
            "ubuntu-unity-24.04", "ubuntu-cinnamon-24.04", "ubuntustudio-24.04", "edubuntu-24.04",
        }
        verified_batch_a_retry = {"debian-kde", "kali"}
        verified_batch_b_c = {"freebsd", "windows-xp", "windows-2000"}
        verified_nt4 = {"windows-nt4"}
        # pearOS NiceC0re: bootstrap-pearos installed and provisioned it on the first live run
        # (verify-desktop reported an active graphical session for the autologin user).
        verified_pearos = {"pearos-nicecore"}
        # Linux Mint: bootstrap-ubiquity installed and provisioned it on its first live run
        # (verify-desktop: cinnamon running in the autologin session).
        verified_mint = {"linuxmint"}
        # NixOS: both rode bootstrap-nixos live on 2026-09-19 (server verified over SSH,
        # GNOME through verify-desktop on the autologin session).
        verified_nixos = {"nixos-server", "nixos-gnome"}
        # Re-verified on 2026-09-16 after the 09-15 matrix failed them: cachyos-nvidia once the
        # 32-bit NVIDIA packages became best effort, centos-stream-10 once the installer took its
        # stage2 from the medium instead of the moving repository, windows-7 once the
        # report's screenshot boot stopped cutting the guest mid-boot (docs/PROFILE_TODO.md).
        verified_retry = {"cachyos-nvidia", "centos-stream-10", "windows-7"}
        # First live run of the profile added the same day: 26.04's subiquity installs
        # ubuntu-desktop straight from autoinstall "packages" and gdm3.service still answers.
        verified_ubuntu_2604 = {"ubuntu-26.04"}
        # Ubuntu 26.10, the first interim release in the catalog (ubuntu-interim.json): live PASS the day after
        # its release, the 26.04 recipe unchanged.
        verified_ubuntu_2610 = {"ubuntu-26.10",
                                "blissos-16",  # Android again on its new ADB port 2373: android-live, android-console, scrcpy recording
                                "pxe-lab-client"}  # pxe-lab from clean disks: the client installed over the network, group test 6/6, 55 checks
        # The pxe-lab's UEFI client (OVMF: option 93, Debian's shim + GRUB over TFTP) and the server
        # that serves both firmwares: the lab from clean disks again, group test 7/7, 75 checks.
        verified_pxe_uefi = {"pxe-lab-server", "pxe-lab-client-efi"}
        # The low-resource bases (Alpine NoCloud, Debian 12 genericcloud, Ubuntu 20.04/22.04 minimal) and
        # the lite labs on them, from clean disks: ssh-lab-lite 6/6, git-lab-lite 10/10, vpn-lab-lite 5/5.
        # Keycloak: clean group install, seven exercises, injected faults and cold restart.
        verified_keycloak = {"keycloak-lab-server", "keycloak-lab-client"}
        verified_lite = {"alpine-cloud", "debian-12-cloud", "ubuntu-20.04-cloud", "ubuntu-22.04-cloud",
                         "ssh-lab-server-lite", "ssh-lab-client-lite", "git-lab-server-lite",
                         "vpn-lab-server-lite", "vpn-lab-client-lite"}
        # The Proxmox lab, promoted like the network lab: four PASS from clean disks, then the
        # three nodes formed a quorate cluster over pve-lan (vmctl group cluster).
        verified_proxmox_lab = {"proxmox-ve", "proxmox-ve-node2", "proxmox-ve-node3", "proxmox-lab-client"}
        # First live run of bootstrap-haiku: the QMP pilot, install.sh from the seed CD, SSH as user.
        verified_haiku = {"haiku"}
        # Hobby systems booted live to their desktop on 2026-09-26 (docs/PROFILE_TODO.md); MenuetOS not yet.
        verified_hobby = {"kolibrios", "redox", "serenityos"}
        # The full matrix of 2026-09-25/26 from clean disks (check-vms --parallel auto --timeout 3600,
        # artifacts/check-vms/20260925-223107/): 53 PASS, 0 FAIL; these are the tracked ones.
        verified_matrix_0926 = {
            "almalinux-server", "alpine-ci", "alpine-niri", "arch-dms", "arch-dms-nvidia", "arch-noctalia",
            "cachyos-desktop", "cachyos-nvidia", "centos-stream-10", "debian-gnome", "debian-kde",
            "debian-server", "debian-xfce", "edubuntu-24.04", "fedora-kde", "fedora-kinoite",
            "fedora-niri-dms", "fedora-silverblue", "freebsd", "kali", "kubuntu-24.04",
            "lubuntu-24.04", "lubuntu-lab", "nixos-gnome", "nixos-server", "opensuse-tumbleweed-autoyast",
            "pearos-nicecore", "pfsense-lab", "pihole-lab", "reactos", "rocky-9",
            "ubuntu-10.04", "ubuntu-12.04", "ubuntu-14.04",
            "ubuntu-16.04", "ubuntu-18.04", "ubuntu-20.04",
            "ubuntu-22.04", "ubuntu-26.04", "ubuntu-8.04",
            "ubuntu-budgie-24.04", "ubuntu-cinnamon-24.04", "ubuntu-gnome-24.04", "ubuntu-mate-24.04",
            "ubuntu-unity-24.04", "ubuntustudio-24.04", "windows-10", "windows-11",
            "windows-2000", "windows-7", "windows-xp", "xubuntu-24.04"
        }
        # The Xubuntu history (tools/gen_ubuntu_flavors.py) on its first live run, 2026-09-28: the
        # three server-CD eras passed; the alternate-CD and autoinstall eras were regenerated after it.
        verified_xubuntu_history = {"xubuntu-8.04", "xubuntu-10.04", "xubuntu-14.04", "xubuntu-16.04", "xubuntu-18.04", "xubuntu-20.04",
                                    "xubuntu-22.04", "xubuntu-26.04",
                                    # the Debian release history (debian-history.json), same evening
                                    "debian-7", "debian-8", "debian-9", "debian-10", "debian-11", "debian-12"}
        # The other flavour series, first run of the night of 2026-09-28/29 (tools/gen_ubuntu_flavors.py).
        verified_flavours_0929 = set("""arch-2019 arch-2022 arch-2026 kubuntu-20.04 lubuntu-20.04 edubuntu-8.04 edubuntu-10.04 edubuntu-14.04 edubuntu-26.04 kubuntu-8.04 kubuntu-10.04 kubuntu-14.04 kubuntu-16.04 kubuntu-18.04 kubuntu-22.04 kubuntu-26.04 lubuntu-14.04 lubuntu-16.04 lubuntu-18.04 lubuntu-22.04 lubuntu-26.04 ubuntu-budgie-18.04 ubuntu-budgie-20.04 ubuntu-budgie-22.04 ubuntu-budgie-26.04 ubuntu-cinnamon-26.04 ubuntu-mate-16.04 ubuntu-mate-18.04 ubuntu-mate-20.04 ubuntu-mate-22.04 ubuntu-mate-26.04 ubuntu-unity-26.04""".split())
        verified_flavours_0929 |= {"haiku", "arch-2014", "slackware-15.0", "slackware-14.0", "slackware-14.1", "slackware-14.2", "slackware-13.37", "slackware-13.0"}
        verified_1230 = {"kali", "freebsd", "pfsense-lab"}  # Kali 2026.4 netinst, FreeBSD 14.5, pfSense 2.9.2
        verified_1213 = {"popos-26.04"}  # 26.04: dracut live media, the warp/pop-os login, distinst without /etc/timezone
        verified_1212 = {"centos-stream-10"}  # 1.0.5: the vendor's "latest" boot ISO (docs/ISO_CHECKSUMS.md), kickstart + SSH checks live
        verified_1001 = {"arch-omarchy-nvidia", "xubuntu-12.04", "edubuntu-12.04", "lubuntu-12.04", "kubuntu-12.04"}  # the desktop check on Omarchy, the stale precise Release on 12.04
        verified_1003 = {"docker-lab-server", "lvm-lab-server", "git-lab-server"}  # docker-lab 6/6, lvm-lab 7/7 and git-lab 9/9 live
        verified_1004 = {"zfs-lab-server",  # zfs-lab 7/7, 46 checks live
                         "mdadm-lab-server",  # mdadm-lab 6/6, 42 checks live
                         "windows-11",  # reinstalled with the Hyper-V enlightenments (1.0.1), then WSL2 + Ubuntu ran inside
                         "mysql-lab-server",  # mysql-lab 6/6, 39 checks live
                         "k8s-lab-main", "k8s-lab-node1", "k8s-lab-node2"}  # k8s-lab 6/6, 52 checks live, after a cold restart and again in a row
        verified_1002 = {"ubuntu-24.04-cloud",  # the first cloud-image profile: 49 s from the seed to the SSH checks
                         "vpn-lab-server", "vpn-lab-client",  # vpn-lab: group install + group test 5/5 live
                         "ssh-lab-server", "ssh-lab-client"}  # ssh-lab: group install + group test 6/6 live
        verified_0930 = {"fedora-server", "fedora-server-efi", "opensuse-tumbleweed-net", "opensuse-slowroll", "devuan-netinst", "centos-5", "centos-6", "centos-7", "centos-8", "fedora-xfce", "fedora-cinnamon", "fedora-workstation", "opensuse-tumbleweed-kde", "void-xfce", "opensuse-leap-16", "endeavouros", "popos-cosmic", "arch-2014", "ubuntu-niri"}  # the recipes written ahead, first live run  # PASS on 2026-09-29 (haiku after the identity fix; arch-2014 with the host cache, kept experimental)
        for name, vm in cfg["vms"].items():
            self.assertIn(vm["meta"]["status"], ("manual", "unattended", "experimental"))
            # Every manual profile says why (meta.manual): the catalog tells the ones awaiting automation
            # from live media, disk images, import templates, the CI check and the manual twins of automated ones.
            if vm["meta"]["status"] == "manual":
                self.assertIn(vm["meta"].get("manual"), vmctl.config.MANUAL_REASONS, name)
                if vm["meta"]["manual"] == "twin":
                    twin = cfg["vms"].get(vm["meta"]["automated_as"])
                    self.assertIsNotNone(twin, f"{name}: automated_as names no profile")
                    self.assertIn(twin["meta"]["status"], ("unattended", "experimental"), name)
            else:
                self.assertNotIn("manual", vm["meta"], name)
            expected_date = ("2026-12-30" if name in verified_1230
                             else "2026-12-13" if name in verified_1213
                             else "2026-12-12" if name in verified_1212
                             else "2026-10-20" if name in verified_keycloak
                             else "2026-10-18" if name in verified_lite
                             else "2026-10-17" if name in verified_pxe_uefi
                             else "2026-10-16" if name in verified_ubuntu_2610
                             else "2026-10-04" if name in verified_1004
                             else "2026-10-03" if name in verified_1003
                             else "2026-10-02" if name in verified_1002
                             else "2026-10-01" if name in verified_1001
                             else "2026-09-30" if name in verified_0930
                             else "2026-09-29" if name in verified_flavours_0929
                             else "2026-09-28" if name in verified_xubuntu_history
                             else "2026-09-26" if name in verified_matrix_0926
                             else "2026-09-16" if name in verified_retry
                             else "2026-09-09" if name in verified_matrix else "2026-09-06" if name in verified_templates
                             else "2026-09-12" if name in verified_history
                             else "2026-09-13" if name in verified_batch_a
                             else "2026-09-14" if name in verified_batch_a_retry | verified_batch_b_c
                             else "2026-09-15" if name in verified_nt4
                             else "2026-09-19" if name in verified_pearos | verified_nixos
                             else "2026-09-20" if name in verified_ubuntu_2604
                             else "2026-09-26" if name in verified_proxmox_lab | verified_haiku | verified_hobby
                             else "2026-09-27" if name in verified_mint else None)
            self.assertEqual(vm["meta"].get("verified"), expected_date, name)
        # Promoted on 2026-09-09: verify-desktop reported an active local graphical session for
        # the autologin user on the live matrix, which is what the flavor recipe has to prove.
        self.assertEqual(cfg["vms"]["ubuntu-budgie-24.04"]["meta"]["status"], "unattended")

        # CI media must never drift when the upstream latest-stable pointer moves.
        for name in ("alpine-ci", "alpine-ci-installed"):
            vm = cfg["vms"][name]
            self.assertNotIn("iso_discovery", vm)
            self.assertNotIn("latest", vm["iso_url"])
            self.assertEqual(Path(vm["iso"]).name, vm["iso_url"].rsplit("/", 1)[1])
            self.assertRegex(vm["iso_sha256"], r"^[0-9a-f]{64}$")

        # The opposite for CentOS Stream: its dated composes leave the mirror every three to four
        # weeks (five times from 2026-10-01 to 2026-12-12), so the profile follows the vendor's fixed
        # "latest" name and the vendor's own checksum file, never a dated ISO or a static hash.
        stream = cfg["vms"]["centos-stream-10"]
        self.assertEqual(stream["iso_url"].rsplit("/", 1)[1], "CentOS-Stream-10-latest-x86_64-boot.iso")
        self.assertEqual(Path(stream["iso"]).name, "CentOS-Stream-10-latest-x86_64-boot.iso")
        self.assertEqual(stream["iso_sha256_url"], stream["iso_url"] + ".SHA256SUM")
        self.assertNotIn("iso_sha256", stream)

        # Every section that creates the guest user must be an identity field, or a local.json
        # override moves ssh_provision.user while the installer keeps making the tracked one:
        # opensuse-tumbleweed-autoyast installed "lab" and vmctl then waited for SSH as the
        # overridden user until its timeout (2026-09-19). Adding a flow means adding its field.
        identity_sections = {section for section, _ in vmctl.config.USER_IDENTITY_FIELDS}
        for name, vm in cfg["vms"].items():
            for section, block in vm.items():
                if not isinstance(block, dict):
                    continue
                if "username" in block or (section == "cloud_init" and "user" in block):
                    self.assertIn(section, identity_sections,
                                  f"{name}.{section} names the guest user but is not a USER_IDENTITY_FIELD")

        # Every tracked profile that provisions over SSH needs its own host port:
        # two VMs on the same forward silently break a parallel check-vms run.
        ports: dict[int, str] = {}
        for name, vm in cfg["vms"].items():
            port = (vm.get("ssh_provision") or {}).get("ssh_host_port")
            if port is None:
                continue
            self.assertNotIn(int(port), ports, f"{name} reuses port {port} of {ports.get(int(port))}")
            ports[int(port)] = name

        # The same for every host forward, not only SSH: QEMU refuses to start on a taken port, and
        # blissos-16's ADB forward sat on ubuntu-26.10's SSH port until the merge (2026-10-16). The one
        # sharing allowed is a network-lab router publishing a member's SSH on its WAN.
        owners: dict[int, str] = {}
        for name, vm in cfg["vms"].items():
            for port in sorted(vmctl.qemu.host_ports(vm)):
                other = owners.get(port)
                if other is not None:
                    gateways = {(cfg["vms"][a].get("network_lab") or {}).get("gateway_vm") for a in (name, other)}
                    self.assertTrue(gateways & {name, other}, f"{name} reuses host port {port} of {other}")
                    continue
                owners[port] = name

        # The Ubuntu desktop flavors: one autoinstall recipe, the desktop metapackage and an
        # autologin drop-in for the display manager that flavor ships.
        for name, package, dm_file in (
            ("lubuntu-24.04", "lubuntu-desktop", "/etc/sddm.conf.d/vmctl-autologin.conf"),
            ("kubuntu-24.04", "kubuntu-desktop", "/etc/sddm.conf.d/vmctl-autologin.conf"),
            ("xubuntu-24.04", "xubuntu-desktop", "/etc/lightdm/lightdm.conf.d/vmctl-autologin.conf"),
            ("ubuntu-mate-24.04", "ubuntu-mate-desktop", "/etc/lightdm/lightdm.conf.d/vmctl-autologin.conf"),
            ("ubuntu-budgie-24.04", "ubuntu-budgie-desktop", "/etc/lightdm/lightdm.conf.d/vmctl-autologin.conf"),
        ):
            vm = cfg["vms"][name]
            self.assertIn(package, vm["autoinstall"]["packages"])
            self.assertEqual(vm["autoinstall"]["username"], "lab")
            self.assertEqual(vm["ssh_provision"]["user"], "lab")
            self.assertEqual(vm["cloud_init"]["user"], "lab")
            paths = [f["path"] for f in vm["cloud_init"]["write_files"]]
            self.assertIn(dm_file, paths)
            # ubuntu-budgie-desktop pulls gdm3 on 24.04 and ignored the lightdm drop-in, so
            # every flavor now carries the gdm3 autologin file as well (verified live).
            self.assertIn("/etc/gdm3/custom.conf", paths)

        # Fedora Silverblue rides the kickstart flow with an ostree source instead of %packages.
        silverblue = cfg["vms"]["fedora-silverblue"]
        self.assertIsNotNone(vmctl.kickstart.ostree_config(silverblue))
        self.assertEqual(silverblue["kickstart_config"]["ostree"]["ref_match"], "silverblue")
        self.assertNotIn("%packages", vmctl.kickstart.render_kickstart("fedora-silverblue", silverblue))

        # openSUSE Tumbleweed: AutoYaST profile, DVD loader kernel, SATA seed CD.
        tumbleweed = cfg["vms"]["opensuse-tumbleweed-autoyast"]
        self.assertEqual(tumbleweed["autoyast_config"]["username"], "lab")
        self.assertEqual(tumbleweed["installer_boot"]["kernel"], "boot/x86_64/loader/linux")
        self.assertIn("<pattern>gnome</pattern>", vmctl.autoyast.render_autoyast("opensuse-tumbleweed-autoyast", tumbleweed))

        # Ubuntu desktop LTS history: one manual profile per LTS from 8.04 to 24.04, every ISO
        # pinned to the vendor SHA256SUMS (old-releases for the EOL ones, see docs/ISO_CHECKSUMS.md).
        lts = ("8.04", "10.04", "12.04", "14.04", "16.04", "18.04", "20.04", "22.04", "24.04")
        for version in lts:
            vm = cfg["vms"][f"ubuntu-{version}-desktop"]
            self.assertEqual(vm["meta"]["status"], "manual")
            self.assertRegex(vm["iso_sha256"], r"^[0-9a-f]{64}$")
            self.assertEqual(Path(vm["iso"]).name, vm["iso_url"].rsplit("/", 1)[1])
            self.assertIn(f"ubuntu-{version}", vm["iso_url"])
            self.assertIn("old-releases.ubuntu.com" if float(version) < 14 else "releases.ubuntu.com", vm["iso_url"])
        # Kernel 2.6.24 has no virtio drivers: PATA disk and e1000 on a BIOS pc machine.
        hardy = cfg["vms"]["ubuntu-8.04-desktop"]
        self.assertEqual((hardy["disk"]["interface"], hardy["network_device"], hardy["firmware"]["type"], hardy["machine"]), ("ide", "e1000", "bios", "pc"))
        self.assertEqual(cfg["vms"]["ubuntu-10.04-desktop"]["disk"]["interface"], "virtio")
        # vmmouse-era guests: no VMware port, or the pointer never reaches the USB tablet (verified on 14.04).
        self.assertIs(cfg["vms"]["ubuntu-14.04-desktop"].get("vmport"), False)
        self.assertIs(cfg["vms"]["ubuntu-14.04"].get("vmport"), False)
        self.assertNotIn("vmport", cfg["vms"]["ubuntu-12.04-desktop"])

        # The unattended counterparts ride bootstrap-preseed on the d-i media (alternate CDs, the
        # 14.04 server ISO): desktop task, EOL mirror, and legacy SSH for the pre-6.5 sshd guests.
        for version, port, legacy in (("8.04", 2252, True), ("10.04", 2253, True), ("12.04", 2254, True), ("14.04", 2255, False),
                                      ("16.04", 2256, False), ("18.04", 2257, False)):
            vm = cfg["vms"][f"ubuntu-{version}"]
            self.assertEqual(vm["meta"]["status"], "unattended")
            self.assertEqual(vm["ssh_provision"]["ssh_host_port"], port)
            desktop = vm["preseed_config"]["tasks"] + vm["preseed_config"]["packages"]
            self.assertIn("ubuntu-desktop", desktop)
            # pgrep -x sees the 15-character comm, so the 8.04 session manager is "x-session-manag".
            self.assertEqual(vm["preseed_config"]["username"], "lab")
            self.assertEqual(vm["installer_boot"], {"kernel": "install/vmlinuz", "initrd": "install/initrd.gz"})
            self.assertEqual(vm["preseed_config"]["mirror_hostname"], "old-releases.ubuntu.com" if float(version) < 14 else "archive.ubuntu.com")
            self.assertEqual(vm["ssh_provision"].get("key_type"), "rsa" if legacy else None)
            self.assertEqual("ssh_options" in vm["ssh_provision"], legacy)
            self.assertIn("lab", vmctl.preseed.render_preseed(f"ubuntu-{version}", vm))
            # systemd guests (16.04+) run the shared verify-desktop; upstart ones a pgrep on the session.
            check = vm["ssh_provision"]["post_install_run"][0]
            self.assertIn("verify-desktop" if float(version) >= 16 else "x-session-manag(er)?", check)
        self.assertEqual(cfg["vms"]["ubuntu-8.04"]["preseed_config"]["disk_device"], "auto")

        # pearOS NiceC0re: its Calamares installs by unpacking the live squashfs, so the flow
        # carries no package list; the medium is user-supplied and pinned by the vendor index.
        pearos_manual = cfg["vms"]["pearos-nicecore-installer"]
        pearos = cfg["vms"]["pearos-nicecore"]
        self.assertEqual(pearos_manual["meta"]["status"], "manual")
        self.assertNotIn("iso_url", pearos_manual)
        self.assertNotIn("iso_discovery", pearos_manual)
        self.assertEqual(pearos["iso"], pearos_manual["iso"])
        self.assertEqual(pearos["iso_sha256"], pearos_manual["iso_sha256"])
        self.assertEqual(pearos["pearos_config"]["username"], "lab")
        self.assertEqual(pearos["ssh_provision"]["user"], "lab")
        self.assertEqual(pearos["firmware"]["type"], "efi")
        self.assertEqual(pearos["disk"]["interface"], "virtio")
        self.assertEqual(vmctl.pearos.check_profile("pearos-nicecore", pearos), [])
        script = vmctl.pearos.render_install_script("pearos-nicecore", pearos)
        self.assertIn("unsquashfs", script)
        self.assertNotIn("pacstrap", script)

        # NixOS: the guest is its configuration.nix, so the flow renders one instead of an
        # answer file, and the desktop variant differs from the server one by a single field.
        server = cfg["vms"]["nixos-server"]
        gnome = cfg["vms"]["nixos-gnome"]
        self.assertEqual(vmctl.nixos.check_profile("nixos-server", server), [])
        self.assertEqual(vmctl.nixos.check_profile("nixos-gnome", gnome), [])
        self.assertEqual(server["nixos_config"]["username"], "lab")
        self.assertEqual(server["ssh_provision"]["user"], "lab")
        self.assertEqual(server["nixos_config"]["state_version"], gnome["nixos_config"]["state_version"])
        self.assertEqual(server["nixos_config"].get("desktop", "none"), "none")
        self.assertEqual(gnome["nixos_config"]["desktop"], "gnome")
        self.assertEqual(server["iso"], gnome["iso"])
        rendered = vmctl.nixos.render_configuration("nixos-gnome", gnome)
        self.assertIn("services.displayManager.autoLogin", rendered)
        self.assertIn("lock-enabled = false;", rendered)
        # 20.04 and 22.04 ride the autoinstall recipe of ubuntu-gnome-24.04, which is the 24.04 entry.
        for version, port in (("20.04", 2258), ("22.04", 2259)):
            vm = cfg["vms"][f"ubuntu-{version}"]
            # 22.04 installs the metapackage as an autoinstall package; 20.04's subiquity 22.07 sees only
            # the CD pool at that point, so the desktop goes through a late-command (verified live).
            desktop_sources = vm["autoinstall"].get("packages", []) + vm["autoinstall"].get("late_commands", [])
            self.assertTrue(any("ubuntu-desktop" in entry for entry in desktop_sources), version)
            self.assertEqual(vm["ssh_provision"]["ssh_host_port"], port)
            self.assertEqual(vm["autoinstall"]["username"], "lab")
            self.assertIn("/etc/gdm3/custom.conf", [f["path"] for f in vm["cloud_init"]["write_files"]])
            self.assertIs(vm.get("vmport"), False)
            self.assertEqual(Path(vm["iso"]).name, vm["iso_url"].rsplit("/", 1)[1])
            self.assertEqual(vm["meta"]["status"], "unattended")
        self.assertEqual(cfg["vms"]["ubuntu-8.04"]["disk"]["interface"], "ide")

        # ReactOS: no virtio storage driver, no UEFI, no SMP in the release; user-supplied ISO
        # (SourceForge ships it zipped), sha256 is a repository pin.
        reactos = cfg["vms"]["reactos"]
        self.assertEqual((reactos["disk"]["interface"], reactos["network_device"], reactos["firmware"]["type"], reactos["cpus"]), ("ide", "e1000", "bios", 1))
        self.assertEqual((reactos["audio"], reactos["audio_device"]), (True, "ac97"))
        self.assertEqual(reactos["meta"]["status"], "unattended")
        self.assertEqual(reactos["reactos_config"]["password"], "lab")
        self.assertIn("UnattendSetupEnabled = yes", vmctl.reactos.render_unattend("reactos", reactos))
        # SourceForge ships the BootCD only inside a zip: vmctl fetches the zip and extracts it.
        self.assertIn("sourceforge.net", reactos["iso_url"])
        self.assertEqual(reactos["iso_archive"], {"type": "zip", "member": "ReactOS-0.4.16-i386.iso"})

        # Windows 7: BIOS, e1000e (no NetKVM needed), no SSH (no OpenSSH on 7), generic identity.
        w7 = cfg["vms"]["windows-7"]
        self.assertEqual(w7["firmware"]["type"], "bios")
        self.assertEqual(w7["network_device"], "e1000e")
        self.assertNotIn("ssh_provision", w7)
        self.assertNotIn("shared_dir", w7)
        self.assertTrue(vmctl.windows.is_legacy_windows(w7["windows_config"]))
        self.assertEqual(w7["windows_config"]["username"], "lab")
        self.assertFalse(w7["windows_config"]["bypass_requirements"])

        # The network lab: one topology on the router, members pointing at it, generic identities,
        # a local-only pfSense ISO and the Ubuntu 22.04.5 ISO with a public URL for the members.
        router = cfg["vms"]["pfsense-lab"]
        self.assertEqual(router["pfsense_config"]["username"], "lab")
        self.assertIn(vmctl.pfsense.upgrade_target(router["pfsense_config"]), router["name"])
        self.assertEqual(router["firmware"]["type"], "bios")
        # Netgate's mirror has the .iso.gz and its hash: the archive is pinned, then the ISO.
        self.assertTrue(router["iso_url"].endswith("pfSense-CE-2.7.2-RELEASE-amd64.iso.gz"))
        self.assertEqual(router["iso_archive"]["type"], "gzip")
        self.assertRegex(router["iso_archive"]["sha256"], r"^[0-9a-f]{64}$")
        top = vmctl.netlab.topology(cfg, "pfsense-lab")
        self.assertEqual(top["lan"]["name"], "lab-lan")
        self.assertEqual(top["dns_ip"], "192.168.0.10")
        self.assertEqual([m["name"] for m in top["members"]], ["lubuntu-lab", "pihole-lab"])
        self.assertEqual(vmctl.netlab.lab_vm_names(cfg, "pfsense-lab"), ["pfsense-lab", "pihole-lab", "lubuntu-lab"])
        for member in ("pihole-lab", "lubuntu-lab"):
            vm = cfg["vms"][member]
            self.assertEqual(vm["autoinstall"]["username"], "lab")
            self.assertTrue(vm["iso_url"].startswith("https://releases.ubuntu.com/22.04.5/"))
            self.assertEqual([n["phase"] for n in vm["networks"]], ["install", "runtime"])
        self.assertEqual(cfg["vms"]["lubuntu-lab"]["shared_dir"], {"source": "shared", "tag": "shared"})

        # Windows rides bootstrap-windows: generic identity, virtio disk (viostor is injected
        # in WinPE), OpenSSH post-install, no download URL (Microsoft publishes none).
        win = cfg["vms"]["windows-11"]
        self.assertEqual(win["windows_config"]["username"], "lab")
        self.assertEqual(win["ssh_provision"]["user"], "lab")
        self.assertEqual(win["disk"]["interface"], "virtio")
        self.assertEqual(win["windows_config"]["driver_flavor"], "w11")
        self.assertNotIn("iso_url", win)
        self.assertIn("microsoft.com/software-download/windows11", win["iso_help"])
        self.assertEqual(cfg["vms"]["windows-11-installer"]["meta"]["role"], "import-template")
        w10 = cfg["vms"]["windows-10"]
        self.assertEqual(w10["windows_config"]["driver_flavor"], "w10")
        self.assertEqual(w10["windows_config"]["edition"], "Windows 10 Pro")
        self.assertFalse(w10["windows_config"]["bypass_requirements"])
        self.assertNotEqual(w10["ssh_provision"]["ssh_host_port"], win["ssh_provision"]["ssh_host_port"])
        for profile in (win, w10):  # first shutdown commits feature operations: far longer than 60 s
            self.assertGreaterEqual(profile["acpi_poweroff_grace_sec"], 300)
            self.assertEqual(profile["shared_dir"], {"source": "shared", "tag": "shared"})

        # CachyOS rides the Arch pacstrap flow on its own archiso: kernel paths,
        # serial prompts and the live pacman.conf must all be declared.
        for profile in ("cachyos-desktop", "cachyos-nvidia"):
            vm = cfg["vms"][profile]
            self.assertEqual(vm["installer_boot"]["kernel"], "arch/boot/x86_64/vmlinuz-linux-cachyos")
            arch_cfg = vm["archinstall_config"]
            self.assertEqual(arch_cfg["kernels"], ["linux-cachyos"])
            self.assertTrue(arch_cfg["inherit_live_pacman_conf"])
            self.assertEqual(arch_cfg["live_login_prompt"], "CachyOS login:")
            self.assertEqual(arch_cfg["live_shell_prompt"], "root@CachyOS")
            self.assertIn("cachyos-keyring", arch_cfg["packages"])


if __name__ == "__main__":
    unittest.main()


class TrackedDiskPathTests(unittest.TestCase):
    def test_no_two_tracked_profiles_share_a_disk_or_vars_file(self):
        # The manual twins renamed on 2026-09-26 briefly kept artifacts/<old name>/, which had
        # become the unattended profile's directory: each pair would install over the other.
        import json

        vms = vmctl.config.load_tracked(ROOT / "vms/profiles")
        self.assertEqual(vmctl.config._disk_path_conflicts(vms), [])
