"""Pop!_OS from its live ISO: distinst from the live shell, the chroot configuration, the checks."""
import json
import unittest

from tests._common import ROOT
from vmctl import config, lifecycle, popos
from vmctl.errors import VMError


class PopOSTests(unittest.TestCase):
    def profile(self):
        return json.loads(json.dumps(config.load_tracked(ROOT / "vms" / "profiles")["popos-cosmic"]))

    def test_the_tracked_profile_is_the_popos_flow_on_efi_virtio(self):
        vm = self.profile()
        self.assertEqual(lifecycle.local_test_mode(vm)[0], "bootstrap-popos")
        popos.check_profile("popos-cosmic", vm)
        for key, value in (("firmware", {"type": "bios"}), ("disk", {**vm["disk"], "interface": "ide"})):
            with self.subTest(key=key), self.assertRaises(VMError):
                popos.check_profile("popos-cosmic", {**vm, key: value})

    def test_the_casper_directory_comes_from_the_medium_grub_cfg(self):
        text = "linux /casper_pop-os_24.04_amd64_generic_debug_443/vmlinuz.efi boot=casper live-media-path=/casper_pop-os_24.04_amd64_generic_debug_443 hostname=pop-os"
        self.assertEqual(popos.parse_live_media_path(text), "casper_pop-os_24.04_amd64_generic_debug_443")
        self.assertIsNone(popos.parse_live_media_path("linux /casper/vmlinuz boot=casper"))
        append = popos.kernel_append("casper_x")
        self.assertIn("live-media-path=/casper_x", append)
        self.assertIn("systemd.unit=multi-user.target", append)
        self.assertIn("console=ttyS0,115200", append)
        self.assertEqual(popos.parse_live_boot(text), {"path": "casper_pop-os_24.04_amd64_generic_debug_443", "label": ""})

    def test_the_26_04_medium_boots_dracut_live_with_its_label(self):
        # the line of pop-os_26.04_amd64_nvidia_9.iso's /boot/grub/grub.cfg
        text = ("linux /casper_pop-os_26.04_amd64_nvidia_debug_236/vmlinuz.efi root=live:CDLABEL=Pop_OS_26.04_amd64_NVIDIA "
                "rd.live.image rd.live.dir=/casper_pop-os_26.04_amd64_nvidia_debug_236 rd.live.squashimg=filesystem.squashfs "
                "rd.live.overlay rd.live.debug=1 hostname=pop-os username=pop-os noprompt quiet splash ---")
        boot = popos.parse_live_boot(text)
        self.assertEqual(boot, {"path": "casper_pop-os_26.04_amd64_nvidia_debug_236", "label": "Pop_OS_26.04_amd64_NVIDIA"})
        assert boot is not None
        self.assertEqual(popos.parse_live_media_path(text), boot["path"])
        append = popos.kernel_append(boot["path"], boot["label"])
        self.assertIn("root=live:CDLABEL=Pop_OS_26.04_amd64_NVIDIA", append)
        self.assertIn("rd.live.dir=/casper_pop-os_26.04_amd64_nvidia_debug_236", append)
        self.assertNotIn("boot=casper", append)
        self.assertIn("systemd.unit=multi-user.target", append)
        self.assertIn("console=ttyS0,115200", append)
        self.assertNotIn("splash", append)

    def test_the_live_console_login_follows_the_medium(self):
        casper = popos.live_auto_inputs("")
        self.assertEqual([p for p, _ in casper], ["pop-os login: ", "Password: ", "pop-os@pop-os:~$ "])
        self.assertEqual(casper[1][1], "\n")
        dracut = popos.live_auto_inputs("Pop_OS_26.04_amd64_NVIDIA")
        # 26.04's live console as seen on 2026-12-13: "warp login:", password pop-os
        self.assertIn(dracut[0][0], "Pop!_OS 26.04 LTS warp.pop-os.org ttyS0\n\nwarp login: ")
        self.assertEqual(dracut[0][1], "pop-os\n")
        self.assertEqual(dracut[1][1], "pop-os\n")
        self.assertIn(dracut[2][0], "pop-os@warp:~$ ")
        self.assertIn("install.sh", dracut[2][1])

    def test_the_time_zone_survives_a_live_system_without_etc_timezone(self):
        # distinst's `rm /etc/timezone` failed the whole 26.04 install: --tz only when the file exists,
        # otherwise /etc/localtime is linked in the chroot
        script = popos.render_install_script("popos-26.04", config.load_tracked(ROOT / "vms" / "profiles")["popos-26.04"],
                                             ["ssh-ed25519 AAAA test"], "casper_x")
        self.assertIn("TZ_ARGS=(--tz Etc/UTC)", script)
        self.assertIn("[ -e /etc/timezone ] || TZ_ARGS=()", script)
        self.assertIn('"${TZ_ARGS[@]}"', script)
        self.assertNotIn("--tz Etc/UTC \\", script)
        self.assertIn("ln -sf /usr/share/zoneinfo/Etc/UTC $T/etc/localtime", script)
        self.assertLess(script.index("TZ_ARGS=("), script.index("distinst -s"))

    def test_the_tracked_26_04_profile_is_the_same_flow(self):
        vm = config.load_tracked(ROOT / "vms" / "profiles")["popos-26.04"]
        self.assertEqual(lifecycle.local_test_mode(vm)[0], "bootstrap-popos")
        popos.check_profile("popos-26.04", vm)

    def test_script_runs_distinst_then_configures_then_flush_token_poweroff(self):
        vm = self.profile()
        vm["popos_config"]["username"] = "probe"
        script = popos.render_install_script("popos-cosmic", vm, ["ssh-ed25519 KEY probe"], "casper_x")
        order = ["distinst -s /cdrom/casper_x/filesystem.squashfs", "usermod -p", "ssh-ed25519 KEY probe",
                 "[initial_session]", 'user = "probe"', "CosmicInitialSetup.desktop", "umount $T\n",
                 "blockdev --flushbufs", popos.BOOTSTRAP_COMPLETE_TOKEN, "\npoweroff -f"]
        positions = [script.index(piece) for piece in order]
        self.assertEqual(positions, sorted(positions), order)
        self.assertIn("probe ALL=(ALL) NOPASSWD: ALL", script)
        self.assertIn("--username probe", script)
        self.assertIn('--profile_icon "$ICON"', script)  # distinst requires it with --username


if __name__ == "__main__":
    unittest.main()
