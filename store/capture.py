"""Capture the real Checksum Checker window in a few states (store screenshots + banner).

Run in devbox under Xvfb with the app's PyQt6 (6.5.0) and QT_SCALE_FACTOR=2:
    Xvfb :81 -screen 0 2560x1600x24 & DISPLAY=:81 QT_SCALE_FACTOR=2 v/bin/python capture.py FILE OUTDIR
FILE is the file to check (we use the snap itself, under /home/user/Downloads so
no real home path shows). Writes OUTDIR/{empty,generate,verify-ok,banner,verify-fail}.png.
"""
import hashlib, os, sys
from importlib.machinery import SourceFileLoader
from PyQt6.QtWidgets import QApplication

here = os.path.dirname(os.path.abspath(__file__))
app_mod = SourceFileLoader("cc", os.path.join(here, "..", "scripts", "checksum_checker")).load_module()
target, out = sys.argv[1], sys.argv[2]

app = QApplication(sys.argv)
app.setApplicationName("Checksum Checker")
w = app_mod.ChecksumCheckerWindow()
w.resize(760, 440)
w.show()

def settle():
    for _ in range(20):
        app.processEvents()

def shot(name):
    settle()
    w.grab().save(os.path.join(out, name + ".png"))

def algo(name):
    w.algo_combo.setCurrentIndex(w.algo_combo.findText(name))

shot("empty")

w.file_input.setText(target)
algo("sha256")
w.generate_checksum(); shot("generate")

good = hashlib.sha256(open(target, "rb").read()).hexdigest()
w.checksum_input.setText(good)
w.verify_checksum(); shot("verify-ok")

# a smaller window for the banner, so its text is readable at banner scale
w.resize(600, 300); shot("banner")
w.resize(760, 440)

algo("sha512")
w.checksum_input.setText(hashlib.sha512(b"not the same file").hexdigest())
w.verify_checksum(); shot("verify-fail")
