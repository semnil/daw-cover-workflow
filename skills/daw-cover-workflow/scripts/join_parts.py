#!/usr/bin/env python3
"""Make the finished backing from the parts that were accepted by ear, or lay one more part over a finished backing. Needs Python 3 and ffmpeg.

usage: join_parts.py OUT.wav part.flac[@BAR1][=DB] [part.flac[@BAR1][=DB] ...] [--gain DB] [--length SECONDS] [--fade FROM+LONG] [--rate 48000]
       join_parts.py backing-v01.wav parts/*.flac --gain -6 --length 210 --fade 201.5+3
       join_parts.py backing-v02.wav backing-v01.wav voice.wav@-90            a new part that begins 90 s after bar 1
A synthesizer begins its waves at another point every time it plays, so another export from the DAW is not the sound that was accepted. The parts
are the tracks bounced one by one. They must hold their fader and pan, and begin at bar 1 or have an @. Only for a project without an effect on its output.
@BAR1     where bar 1 begins in that file, in seconds, default 0; negative when the file starts later
=DB       dB for this part only, default 0
--gain    dB for all parts: the fader of the output of the DAW. Leave it out when the parts passed the output, and --fade too: both would be in twice
--length  length of OUT.wav in seconds, default: that of the longest part
--fade    where the song fades out at its end, and for how long. The output does that in the DAW for the ear, a part bounced alone rings on
OUT.wav has 24 bits and begins at bar 1. It is never overwritten, and nothing is left behind when a step fails or the sum is too loud.
mix_parts.py makes a sum for measuring, with the pan knob and without a limit of loudness. finish_exports.py adds the guides.
Exit status: 0 made and checked, 2 something is wrong with the input or the result.
"""
import argparse, os, re, subprocess, tempfile
from finish_exports import fits, join
from midi_notes import stop
from sound import source

def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("out"); parser.add_argument("parts", nargs="+"); parser.add_argument("--gain", type=float, default=0)
    parser.add_argument("--length", type=float); parser.add_argument("--fade", default=""); parser.add_argument("--rate", type=int, default=48000); args = parser.parse_args()
    if os.path.splitext(args.out)[1] != ".wav": stop("OUT must end in .wav")
    if os.path.exists(args.out): stop(f"already there, use a new version: {args.out}")
    fade = re.fullmatch(r"(\d+(?:\.\d+)?)\+(\d+(?:\.\d+)?)", args.fade) if args.fade else None
    if args.fade and not fade: stop(f"--fade {args.fade}: write FROM+LONG in seconds, for example 201.5+3")
    parts, ends = [], []
    for text in args.parts:
        place, equal, own = text.rpartition("=")
        try: gain = float(own) if equal else 0
        except ValueError: place, equal, gain = text, "", 0
        path, bar1 = source(place if equal else text); info = fits(path, args.rate)
        if info["codec_name"] not in ("flac", "pcm_s24le", "pcm_s16le"): stop(f"{path}: make a FLAC of it first (to_flac.py): a file with decimal numbers can be too loud for one")
        parts.append((path, bar1, args.gain + gain))
        ends.append(float(info["duration"]) - bar1)
    if len({os.path.realpath(path) for path, _, _ in parts}) < len(parts): stop("a part is given twice")
    longest = max(ends); length = round((longest if args.length is None else args.length) * args.rate) / args.rate
    if longest > length + 1e-6: stop(f"a part is {longest:g} s long, longer than --length {length:g}")
    with tempfile.TemporaryDirectory(dir=os.path.dirname(os.path.abspath(args.out))) as work:
        files = []
        for k, (path, bar1, gain) in enumerate(parts):
            if bar1:         # moved by whole samples before the sum
                moved, by = os.path.join(work, f"{k}.wav"), round(abs(bar1) * args.rate)
                change = f"atrim=start_sample={by},asetpts=PTS-STARTPTS" if bar1 > 0 else f"adelay={by}S:all=1"
                if subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-af", change, "-c:a", "pcm_s24le", moved]).returncode: stop(f"cannot read {path}")
                path = moved
            files.append((path, gain, gain))
        new = os.path.join(work, os.path.basename(args.out))
        join(files, f"{length:.6f}", new, f"afade=t=out:st={fade[1]}:d={fade[2]}:curve=qua" if fade else ""); os.rename(new, args.out)
    print(f"{len(parts)} parts")

if __name__ == "__main__": main()
