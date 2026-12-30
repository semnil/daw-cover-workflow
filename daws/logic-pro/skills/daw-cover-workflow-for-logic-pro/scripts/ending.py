"""How the scripts of this folder end when something cannot be used. Used by them; not a command of its own."""
import os, sys, traceback

def stop(message): print(message, file=sys.stderr); sys.exit(2)

def unusable(*error):
    """Python ends with 1 after an error, but 1 means "found something" in these scripts: end with 2 instead."""
    traceback.print_exception(*error); print("the input could not be used, see the last line above", file=sys.stderr)
    sys.stdout.flush(); sys.stderr.flush(); os._exit(2)
sys.excepthook = unusable
