#!/usr/bin/env python3
"""How the voice (XTTS-v2) should say what is written: spoken(text, "it" | "en").

One table for every video: words chosen by ear by Manzolo, plus numbers, versions, file names and
acronyms. A script keeps only the words that are its own. Standard library only.

    spoken.py it "Apri la console su GitHub."     print what the voice will be given

The original is in Manzolo's mbot (mbot/local-ai/voice/spoken.py); the one in qemu-iso-lab
(tools/tour/spoken.py) is a copy of it, kept identical: edit the original, then copy it.
"""
import re
import sys

# What the subtitles write and the voice should say instead.
SPOKEN = {
    "en": [(r"qemu-iso-lab", "QEMU ISO Lab"), (r"\bvmctl\b", "vm control"), (r"Ctrl\+Alt\+Del", "Control Alt Delete"),
           (r"…", ","), (r"\bVMs\b", "V Ms"), (r"\bVM\b", "V M"), (r"\bHA\b", "H A"),
           # The Keycloak lab (2026-10-20): the acronym and the admin CLI, letter by letter.
           (r"\bPKCE\b", "P K C E"), (r"\bkcadm\b", "K C admin"), (r"\bkc-lab\b", "K C lab"), (r"\bPostgreSQL\b", "Postgres"),
           # The ZFS course (2026-10-07): options, paths and column names as one says them.
           (r"(?<![\w-])-nv\b", "dash n v"), (r"(?<![\w-])-([ri])\b", r"dash \1"), (r"\.zfs\b", "dot Z F S"),
           (r"/srv/web\b", "slash srv slash web"), (r"\bCKSUM\b", "checksum"), (r"\blz4\b", "L Z four"),
           (r"\blsblk\b", "L S block"), (r"\bDISKS\b", "disks"), (r"\bmkfs\b", "make F S"), (r"\bfstab\b", "F S tab"), (r"\bdb\b", "D B"), (r"\bvdevs?\b", lambda m: "V devs" if m.group(0).endswith("s") else "V dev")],
    # Italian words that XTTS reads the English way: console -> consolle (con-SOL-le), never the
    # buttons' own names (Open console, Consoles), which are English on the screen too.
    # console/consoles/GitHub: "consolle" and the English spelling both came out wrong in the
    # showcase (Manzolo, 2026-10-07): say them the way an Italian says the English word.
    "it": [(r"\b[Cc]onsoles?\b", "consòl"), (r"\bGitHub\b", "ghit-hab"), (r"qemu-iso-lab", "QEMU ISO Lab"), (r"\bvmctl\b", "vm control"), (r"Ctrl\+Alt\+Canc", "Control Alt kanch"),
           # Manzolo, 2026-10-07: CPU, setup and Canc came out wrong in Italian.
           # proxmox-lab (2026-10-07): HA would be the verb "ha" (a silent h), and "acca a" did not
           # convince Manzolo either: say it in full, as the cues do. IT-Tools would be the pronoun "it".
           # SSH as one word: letter by letter, "esse esse acca" stumbled (Manzolo, 2026-10-19).
           (r"\bSSH\b", "essesseacca"),
           # Alpine as "alpain": "àlpain" and "èlpain" came out "aplein"; "àlpàin" chosen by ear (Manzolo, 2026-10-19).
           (r"\bAlpine\b", "àlpàin"),
           # The Keycloak lab (2026-10-20): PKCE, kcadm and kc-lab would be read as words.
           (r"\bPKCE\b", "pi cappa ci e"), (r"\bkcadm\b", "cappa ci àdmin"), (r"\bkc-lab\b", "cappa ci lab"),
           # PostgreSQL and realm came out wrong in the Keycloak lesson (Manzolo, 2026-10-20): as an Italian says them.
           (r"\bPostgreSQL\b", "Postgres"), (r"\b[Rr]ealms?\b", "rialm"),
           # Lesson 2 of the Keycloak lab (2026-10-20): the English words of a client's card, as an Italian says them.
           (r"\bCredentials\b", "credènscials"), (r"\bclaims?\b", "clèim"), (r"\bcallback\b", "colbek"), (r"\bid\b", "i di"), (r"\bPython\b", "pàiton"),
           (r"\b[Ll]ogout\b", "logaut"),  # Manzolo, 2026-10-20: «logout si deve leggere logaut»
           (r"\bbassa\b", "bàssa"), (r"\bBassa\b", "Bàssa"),  # came out "bassà"; chosen by ear among three samples (Manzolo, 2026-12-26)
           (r"\bADK\b", "addichèi"),  # Manzolo, 2026-12-12: "a di ka" came out "adicà", "a, di, kappa" too slow
           (r"\bHA\b", "alta affidabilità"), (r"\bIT-Tools\b", "ai ti tùls"), (r"\bshutdown\b", "sciatdàun"),
           # The ZFS course (2026-10-07): the commands in lower case, the options, paths and columns,
           # and the English words an Italian voice reads letter by letter.
           (r"\bzpool\b", "zeta pool"), (r"(?<![\w.])zfs\b", "zeta effe esse"), (r"\.zfs\b", "punto zeta effe esse"),
           (r"(?<![\w-])-nv\b", "meno enne vu"), (r"(?<![\w-])-r\b", "meno erre"), (r"(?<![\w-])-i\b", "meno i"),
           (r"/srv/web\b", "slash esse erre vu slash web"), (r"\bCKSUM\b", "checksum"), (r"\bRAIDZ\b", "raid zeta"),
           (r"\bvdevs?\b", "vidèv"), (r"\bmirror\b", "mìrror"), (r"\bbus\b", "bas"),  # sample A, chosen by ear (2026-10-07)
           # These five sat inside the comment above, so they never ran until 2026-12-26.
           (r"\blsblk\b", "elle esse blok"), (r"\bDISKS\b", "disks"), (r"\bmkfs\b", "make effe esse"), (r"\bfstab\b", "effe esse tab"), (r"\bdb\b", "di bi"),
           (r"\b[Cc]ontainers?\b", "contèinar"), (r"\bundo\b", "andù"), (r"\b[Ss]ecrets\b", "sìcrets"), (r"\b[Ss]ecret\b", "sìcret"), (r"\bMariaDB\b", "maria di bi"),  # Manzolo, 2026-10-07
           (r"\b[Ss]ervices\b", "sèrvisis"), (r"\b[Ss]ervice\b", "sèrvis"),  # Kubernetes' Service, as an Italian says the English word (Manzolo, 2026-10-07)
           (r"\bspare\b", "spèr"), (r"\bscrub\b", "scràb"), (r"\bresilver\b", "risìlver"),
           (r"\bCPUs?\b", "ci pi ù"), (r"\b[Ss]etup\b", "setàp"), (r"\bCanc\b", "kanch"),  # the soft final c: "kanch" chosen by ear among three samples
           (r"…", ","), (r"\bVM\b", "V M"), (r"\bMy VMs\b", "My V Ms"),
           (r"(?i)\bmicrok8s\b", "micro k8s"),  # then the mixed-token rule spells k8s
           # English loanwords read letter by letter in Italian: "file" came out as "fi-le" (Manzolo, 2026-10-05).
           (r"\bfiles?\b", "fàil"), (r"\b[Cc]lients?\b", "claient"),  # read as Italian letters otherwise (2026-10-05)
           # The pxe-lab lesson (2026-10-16): network-boot names as an Italian says them.
           (r"\biPXE\b", "ai pìxi"), (r"\bPXE\b", "pìxi"), (r"\bpxelinux\b", "pìxi lìnux"), (r"\bdnsmasq\b", "di enne esse masc"),
           (r"\bnginx\b", "engine ics"), (r"\binitrd\b", "init erre di"), (r"\blease\b", "lìis"),
           (r"\bbroadcast\b", "bròdcast"), (r"\bdiscover\b", "discàver"), (r"\brequest\b", "riquèst"), (r"\backnowledge\b", "acnòlleg"),
           (r"/proc\b", "proc"), (r"\by\b", "ipsilon"), (r"\bkvm\b", "KVM"),
           (r"\bv(\d+(?:\.\d+)*)\b", r"vu \1"),  # a tag v1.0: "vu uno punto zero" (the version rule takes the rest)
           # Enclitic imperatives get the stress wrong ("aprìlo"): say them in two words (Manzolo, 2026-10-05).
           (r"\baprilo\b", "apri il fàil"), (r"\bchiudilo\b", "chiudi il fàil"),
           # The other imperatives with an attached pronoun get their stress written (Manzolo chose
           # the accent over two words by ear, 2026-10-07): "Lancialo" was read lan-CIA-lo.
           *[(rf"\b{w[0]}(?i:{w[1:]})\b", s) for w, s in (("Lancialo", "Làncialo"), ("lancialo", "làncialo"),
             ("Allargalo", "Allàrgalo"), ("allargalo", "allàrgalo"), ("Formattalo", "Formàttalo"), ("formattalo", "formàttalo"),
             ("Montalo", "Mòntalo"), ("montalo", "mòntalo"), ("Riassemblalo", "Riassèmblalo"), ("riassemblalo", "riassèmblalo"),
             ("Tiralo", "Tìralo"), ("tiralo", "tìralo"), ("Toglilo", "Tòglilo"), ("toglilo", "tòglilo"),
             ("Fattelo", "Fàttelo"), ("fattelo", "fàttelo"), ("Segnalo", "Ségnalo"), ("segnalo", "ségnalo"))]],
}


# File extensions the Italian voice must spell: "setup.sh" read raw came out as a made-up word.
EXTENSIONS_IT = {"sh": "esse acca", "json": "jason", "iso": "iso", "md": "emme di", "exe": "exe", "cmd": "ci emme di",
                 "ps1": "pi esse uno", "qcow2": "qcow due", "py": "pi greco", "txt": "ti ics ti", "yaml": "yaml", "toml": "toml",
                 "conf": "conf", "cfg": "ci effe gi", "log": "log", "service": "service", "img": "img", "pdf": "pi di effe",
                 "html": "acca ti emme elle", "csv": "ci esse vu", "gif": "gif", "mp4": "emme pi quattro"}

_UNITS_IT = ["zero", "uno", "due", "tre", "quattro", "cinque", "sei", "sette", "otto", "nove", "dieci", "undici", "dodici",
             "tredici", "quattordici", "quindici", "sedici", "diciassette", "diciotto", "diciannove"]
_TENS_IT = ["", "", "venti", "trenta", "quaranta", "cinquanta", "sessanta", "settanta", "ottanta", "novanta"]


def number_it(digits: str) -> str:
    """An integer in Italian words. A leading zero is read digit by digit ("04" -> "zero quattro",
    the way Ubuntu's 24.04 is said); five digits or more are read digit by digit too."""
    if digits.startswith("0") and len(digits) > 1 or len(digits) > 4:
        return " ".join(_UNITS_IT[int(c)] for c in digits)
    n = int(digits)
    if n < 20:
        return _UNITS_IT[n]
    if n < 100:
        tens, unit = divmod(n, 10)
        word = _TENS_IT[tens]
        if unit in (1, 8):
            word = word[:-1]  # ventuno, ventotto
        return word + (_UNITS_IT[unit] if unit else "")
    if n < 1000:
        hundreds, rest = divmod(n, 100)
        word = ("cento" if hundreds == 1 else _UNITS_IT[hundreds] + "cento")
        if rest and rest // 10 == 8:
            word = word[:-1]  # centottanta
        return word + (number_it(str(rest)) if rest else "")
    thousands, rest = divmod(n, 1000)
    word = "mille" if thousands == 1 else number_it(str(thousands)) + "mila"
    return word + (number_it(str(rest)) if rest else "")


_LETTERS_IT = {"a": "a", "b": "bi", "c": "ci", "d": "di", "e": "e", "f": "effe", "g": "gi", "h": "acca", "i": "i", "j": "i lunga",
               "k": "cappa", "l": "elle", "m": "emme", "n": "enne", "o": "o", "p": "pi", "q": "cu", "r": "erre", "s": "esse",
               "t": "ti", "u": "u", "v": "vu", "w": "doppia vu", "x": "ics", "y": "ipsilon", "z": "zeta"}


CONSONANT_ACRONYM = re.compile(r"\b[B-DF-HJ-NP-TV-Z]{2,5}\b")  # KVM, WSL, SSH, TCP, DNS, VPN, ZFS, LVM, DHCP, HTTP...


def spell_it(letters: str) -> str:
    """Letter names, the Italian way."""
    return " ".join(_LETTERS_IT[c] for c in letters.lower())


def mixed_token_it(token: str) -> str:
    """A word with digits inside, the way an Italian would say it: `microk8s` -> "micro kappa otto
    esse", `ext4` -> "ext quattro", `x86_64` -> "ics ottantasei sessantaquattro", `ttyS0` -> "tty esse
    zero". Runs of three letters or more stay words, shorter ones are spelled with the Italian letter
    names; XTTS given "microk8s" raw produced something unintelligible (Manzolo, 2026-10-05)."""
    parts = []
    # Letter runs split where the case changes too: MicroK8s -> Micro, K, 8, s; ttyS0 -> tty, S, 0.
    for run in re.findall(r"[A-Z]?[a-z]+|[A-Z]+|\d+", token):
        if run.isdigit():
            parts.append(number_it(run))
        elif len(run) >= 3 and not CONSONANT_ACRONYM.fullmatch(run):
            parts.append(run)
        else:
            parts.append(spell_it(run))  # WSL2 -> vu esse elle due
    return " ".join(parts)


def spoken(text: str, lang: str) -> str:
    """What XTTS is given for a cue: the subtitle text rewritten the way the voice should say it.

    Read it before anything is synthesized (`narrate.py --show <clip>` prints it per cue): the
    Italian voice read a sentence-ending full stop aloud and invented words for "24.04" and
    "setup.sh" (Manzolo, 2026-10-05), so every number, dotted version and file name is spelled
    out in words here, and no full stop is left for the model to pronounce."""
    for pattern, repl in SPOKEN[lang]:
        text = re.sub(pattern, repl, text)
    if lang == "it":
        text = re.sub(r"\b(\w+)\.(" + "|".join(EXTENSIONS_IT) + r")\b",
                      lambda m: f"{m.group(1)} punto {EXTENSIONS_IT[m.group(2)]}", text)
        # An upper-case acronym without a vowel cannot be read as a word: KVM, WSL, SSH, TCP, DNS, VPN
        # ("KVM" and "WSL" came out unintelligible, Manzolo 2026-10-05); QEMU, ISO, NAT stay words.
        text = CONSONANT_ACRONYM.sub(lambda m: spell_it(m.group(0)), text)
        # Letters and digits in one word: microk8s, k8s, ext4, x86_64, ttyS0, md0.
        text = re.sub(r"\b(?=[A-Za-z0-9_]*\d)(?=[A-Za-z0-9_]*[A-Za-z])[A-Za-z0-9_]+\b",
                      lambda m: mixed_token_it(m.group(0)), text)
        # Versions and decimals: 24.04 -> ventiquattro punto zero quattro, 3.0.1 -> tre punto zero punto uno.
        text = re.sub(r"\b\d+(?:\.\d+)+\b", lambda m: " punto ".join(number_it(p) for p in m.group(0).split(".")), text)
        text = re.sub(r"\b\d+\b", lambda m: number_it(m.group(0)), text)
    # XTTS reads a sentence-ending full stop aloud ("punto", "dot"): a comma instead, between
    # sentences and before a closing quote or bracket. The cue still ends with a soft mark (a comma
    # if it has none), the convention of manzolo/poetry-voice's ensure_soft_punctuation.
    text = re.sub(r"\.(?=[\s\"”»')\]]|$)", ",", text)
    text = re.sub(r"\s+,", ",", text).strip()
    text = text.strip(",").strip()  # a cue that continues the previous one starts with "…"
    return text if text.endswith((";", ":", "!", "?")) else text + ","


if __name__ == "__main__":
    if len(sys.argv) != 3 or sys.argv[1] not in SPOKEN:
        sys.exit(__doc__)
    print(spoken(sys.argv[2], sys.argv[1]))
