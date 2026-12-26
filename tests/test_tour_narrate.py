"""The narration filter: what the Italian voice is given never carries a full stop, a raw number,
a dotted version, a file name or a word with digits inside (XTTS read "24.04", "setup.sh" and
"microk8s" as invented words, 2026-10-05), and every cue ends with a soft mark."""
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools" / "tour"))
import narrate  # noqa: E402


class SpokenTests(unittest.TestCase):
    def test_numbers_in_italian_words(self):
        self.assertEqual(narrate.number_it("0"), "zero")
        self.assertEqual(narrate.number_it("8"), "otto")
        self.assertEqual(narrate.number_it("21"), "ventuno")
        self.assertEqual(narrate.number_it("28"), "ventotto")
        self.assertEqual(narrate.number_it("45"), "quarantacinque")
        self.assertEqual(narrate.number_it("100"), "cento")
        self.assertEqual(narrate.number_it("180"), "centottanta")
        self.assertEqual(narrate.number_it("256"), "duecentocinquantasei")
        self.assertEqual(narrate.number_it("2222"), "duemiladuecentoventidue")
        self.assertEqual(narrate.number_it("04"), "zero quattro")
        self.assertEqual(narrate.number_it("30080"), "tre zero zero otto zero")

    def test_versions_file_names_and_full_stops(self):
        self.assertEqual(narrate.spoken("Ubuntu 24.04 in 3 minuti.", "it"),
                         "Ubuntu ventiquattro punto zero quattro in tre minuti,")
        self.assertEqual(narrate.spoken("WSL 3.0.1 e setup.sh, poi local.json.", "it"),
                         "doppia vu esse elle tre punto zero punto uno e setàp punto esse acca, poi local punto jason,")
        self.assertEqual(narrate.spoken("Si clona il repository… e si lancia vmctl.", "it"),
                         "Si clona il repository, e si lancia vm control,")
        self.assertEqual(narrate.spoken('Dice "pronto." (davvero.)', "it"), 'Dice "pronto," (davvero,),')
        # console/consoles/GitHub the way an Italian says the English words (2026-10-07: "consolle"
        # and the English spelling both came out wrong in the showcase).
        self.assertEqual(narrate.spoken("Apri la console. Poi Open console.", "it"), "Apri la consòl, Poi Open consòl,")
        self.assertEqual(narrate.spoken("Le loro consoles, su GitHub.", "it"), "Le loro consòl, su ghit-hab,")
        self.assertEqual(narrate.spoken("Lancialo: tiralo su, poi segnalo guasto.", "it"), "Làncialo: tìralo su, poi ségnalo guasto,")
        self.assertEqual(narrate.spoken("Memoria, CPU e il setup: Ctrl+Alt+Canc.", "it"), "Memoria, ci pi ù e il setàp: Control Alt kanch,")
        # The Keycloak lab (2026-10-20): the acronym and the admin CLI, letter by letter in both languages.
        self.assertEqual(narrate.spoken("Il verifier PKCE; kcadm e kc-lab.", "it"), "Il verifier pi cappa ci e; cappa ci àdmin e cappa ci lab,")
        self.assertEqual(narrate.spoken("PKCE verifier; kcadm, kc-lab.", "en"), "P K C E verifier; K C admin, K C lab,")
        self.assertEqual(narrate.spoken("PostgreSQL e un realm.", "it"), "Postgres e un rialm,")
        self.assertEqual(narrate.spoken("PostgreSQL and a realm.", "en"), "Postgres and a realm,")
        self.assertEqual(narrate.spoken("Credentials, i claim, callback, l'id, Python.", "it"), "credènscials, i clèim, colbek, l'i di, pàiton,")
        self.assertEqual(narrate.spoken("Dopo il logout. Logout.", "it"), "Dopo il logaut, logaut,")
        self.assertEqual(narrate.spoken("Gestito da HA, IT-Tools, nessuno shutdown.", "it"), "Gestito da alta affidabilità, ai ti tùls, nessuno sciatdàun,")
        self.assertEqual(narrate.spoken("Managed by HA.", "en"), "Managed by H A,")
        # The ZFS course: commands in lower case, options, a path, a column.
        self.assertEqual(narrate.spoken("zpool list e zfs list, la .zfs, con -r e -nv, colonna CKSUM, uno spare.", "it"),
                         "zeta pool list e zeta effe esse list, la punto zeta effe esse, con meno erre e meno enne vu, colonna checksum, uno spèr,")
        self.assertEqual(narrate.spoken("Un vdev, un mirror, gli slot sul bus.", "it"), "Un vidèv, un mìrror, gli slot sul bas,")
        self.assertEqual(narrate.spoken("lsblk, colonna DISKS, mkfs, fstab e il db.", "it"),
                         "elle esse blok, colonna disks, make effe esse, effe esse tab e il di bi,")
        self.assertEqual(narrate.spoken("Un Service NodePort, due services.", "it"), "Un sèrvis NodePort, due sèrvisis,")
        self.assertEqual(narrate.spoken("Un Secret per MariaDB.", "it"), "Un sìcret per maria di bi,")
        self.assertEqual(narrate.spoken("Un container, tre containers.", "it"), "Un contèinar, tre contèinar,")
        self.assertEqual(narrate.spoken("rollout undo torna indietro.", "it"), "rollout andù torna indietro,")
        self.assertEqual(narrate.spoken("Two vdevs, needs -r, the .zfs directory, lz4.", "en"),
                         "Two V devs, needs dash r, the dot Z F S directory, L Z four,")
        self.assertEqual(narrate.spoken("Ed ecco il lab: tutto il catalogo!", "it"), "Ed ecco il lab: tutto il catalogo!")
        self.assertEqual(narrate.spoken("…salvati in un file privato.", "it"), "salvati in un fàil privato,")
        self.assertEqual(narrate.spoken("I file del profilo.", "it"), "I fàil del profilo,")
        self.assertEqual(narrate.spoken("Il client e i client.", "it"), "Il claient e i claient,")
        self.assertEqual(narrate.spoken("Conservalo e aprilo. Ad aprile.", "it"), "Conservalo e apri il fàil, Ad aprile,")
        self.assertEqual(narrate.spoken("KVM, /proc, i socket Unix: y, poi il gruppo kvm.", "it"),
                         "cappa vu emme, proc, i socket Unix: ipsilon, poi il gruppo cappa vu emme,")
        self.assertEqual(narrate.spoken("Su Windows vive in WSL2; SSH, TCP e DNS; QEMU, ISO e NAT restano parole.", "it"),
                         "Su Windows vive in doppia vu esse elle due; essesseacca, ti ci pi e di enne esse; QEMU, ISO e NAT restano parole,")
        self.assertEqual(narrate.spoken("Prossimo passo:", "it"), "Prossimo passo:")
        for cue in ("Prima VM in 24.04.", "Tre nodi, 8 vCPU, porta 2222."):
            text = narrate.spoken(cue, "it")
            self.assertNotRegex(text, r"\d")
            self.assertNotIn(".", text)

    def test_words_with_digits_inside(self):
        self.assertEqual(narrate.mixed_token_it("MicroK8s"), "Micro cappa otto esse")
        self.assertEqual(narrate.mixed_token_it("k8s"), "cappa otto esse")
        self.assertEqual(narrate.mixed_token_it("ext4"), "ext quattro")
        self.assertEqual(narrate.mixed_token_it("x86_64"), "ics ottantasei sessantaquattro")
        self.assertEqual(narrate.mixed_token_it("ttyS0"), "tty esse zero")
        self.assertEqual(narrate.mixed_token_it("md0"), "emme di zero")
        self.assertEqual(narrate.mixed_token_it("WSL2"), "doppia vu esse elle due")
        self.assertEqual(narrate.spoken("MicroK8s su k8s-lab-main, disco vda1 in ext4.", "it"),
                         "micro cappa otto esse su cappa otto esse-lab-main, disco vda uno in ext quattro,")
        self.assertEqual(narrate.spoken("lo snap di microk8s", "it"), "lo snap di micro cappa otto esse,")
        self.assertEqual(narrate.spoken("Il wg0.conf del client, taggato v1.0, con fail2ban e resize2fs.", "it"),
                         "Il doppia vu gi zero punto conf del claient, taggato vu uno punto zero, con fail due ban e resize due effe esse,")

    def test_english_keeps_its_own_table(self):
        self.assertEqual(narrate.spoken("Ubuntu 24.04 with vmctl and 2 VMs.", "en"), "Ubuntu 24.04 with vm control and 2 V Ms,")


if __name__ == "__main__":
    unittest.main()
