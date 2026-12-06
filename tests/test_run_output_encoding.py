"""`runtime.run` with a log must survive output that is not UTF-8.

An Italian Windows prints `dir` in its OEM code page: "Il volume nell'unit\x85 C" (cp850 `à`). The
reader threads decoded strictly, died on that byte, the pipe filled up and ssh ended with 255: the
post-install of windows-10-cisco failed although every step inside the guest had passed (2026-12-06).
"""

import io
import sys
from unittest import mock

from _common import BaseVmctlTestCase

# The line of an Italian `dir`, then enough output to fill a pipe that nobody reads any more.
CHILD = (
    "import sys; "
    "out = sys.stdout.buffer; "
    "out.write(b\"Il volume nell'unit\\x85 C non ha etichetta.\\r\\n\"); "
    "out.write(b'riga ' * 40000 + b'\\n'); "
    "out.write(b'fine\\n'); out.flush()"
)


class RunOutputEncodingTests(BaseVmctlTestCase):
    def test_a_byte_that_is_not_utf8_neither_kills_the_reader_nor_the_command(self):
        log = self.root / "logs" / "post.log"
        with mock.patch("sys.stdout", new_callable=io.StringIO) as shown:
            self.vmctl.run([sys.executable, "-c", CHILD], stdout_log=log, timeout_sec=20)
        text = log.read_text(encoding="utf-8")
        self.assertIn("Il volume nell'unit� C non ha etichetta.", text)
        self.assertTrue(text.rstrip().endswith("fine"), "the reader stopped before the end")
        self.assertIn("fine", shown.getvalue())

    def test_the_same_byte_on_stderr_is_survived_too(self):
        child = CHILD.replace("sys.stdout.buffer", "sys.stderr.buffer")
        with mock.patch("sys.stdout", new_callable=io.StringIO), \
                mock.patch("sys.stderr", new_callable=io.StringIO) as shown:
            self.vmctl.run([sys.executable, "-c", child], stdout_log=self.root / "logs" / "a.log",
                           stderr_log=self.root / "logs" / "a.err", timeout_sec=20)
        self.assertIn("fine", shown.getvalue())
