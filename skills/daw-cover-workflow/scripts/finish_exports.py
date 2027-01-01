#!/usr/bin/env python3
"""Make the files that a singer practises with: the guide alone, and the backing with the guide. Needs Python 3 and ffmpeg.

usage: finish_exports.py VERSION --backing backing.wav --guide NAME=guide.wav [--guide NAME=guide.wav ...] --out FOLDER [--gain DB]
                         [--alone NAME=sound.wav ...] [--together LEFT RIGHT ...] [--midi song.mid --notes guides.mid]
       finish_exports.py v02 --backing out/backing-v02.wav --guide GUIDE-A=a.wav --guide GUIDE-B=b.wav --alone HARMONY=h.wav --gain -4 --out out
Only for guides without an effect and without a volume that moves: they are laid over the finished backing by adding, so the backing stays
the sound that was accepted.
All sounds begin at the shared origin (including any pickup) and are 48 kHz stereo (--rate for another rate). NAME is the name of the track.
--gain    dB that the guide files still lack. A track bounced alone can hold its own fader, but not that of the output of the DAW: with
          the output at -4, write --gain -4. A region exported from its track can lack both: add the fader of the track too. Default 0
--alone   a part that is written alone and is in no mix, such as a harmony guide. --gain counts for it too
--together   also make backing-guides-VERSION.wav. Give a pair of dB gains (left, right) per --guide in order.
          Example for two guides: --together 2.5 -7.5 -7.5 2.5. Choose the layout before export.
--midi    the exported MIDI file. Give --notes with the approved tracks named by --guide and --alone.
          Keep matching guides, including short linear bend steps, and fill gaps only. Omit a trailing version in NAME: kick-v3 becomes kick.
Written to FOLDER, with NAME in small letters: NAME-VERSION.wav (alone, as long as the backing and as loud as in the
individual mix), backing-NAME-VERSION.wav for each --guide, and song-VERSION.mid when requested.
Never overwrites, and leaves nothing behind when it stops halfway.
Exit status: 0 made and checked, 2 something is wrong with the input or the result.
"""
import argparse, json, math, os, re, signal, struct, subprocess, sys, tempfile
from midi_notes import BEND_TOLERANCE, bend_step, read_midi, stop

def sound(path):
    done = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a:0", "-show_entries",
                           "stream=codec_name,sample_rate,channels,bits_per_raw_sample,duration:format=duration", "-of", "json", path], capture_output=True)
    data = json.loads(done.stdout or b"{}")
    if done.returncode or not data.get("streams"): stop(f"cannot read {path}")
    info = data["streams"][0]
    if "duration" not in info and "duration" in data.get("format", {}):
        info["duration"] = data["format"]["duration"]
    return info

def fits(path, rate):
    info = sound(path)
    if (info["sample_rate"], info["channels"]) != (str(rate), 2): stop(f"{path}: must be {rate} Hz stereo")
    if "duration" not in info: stop(f"{path}: cannot measure duration")
    return info

def peak(path):
    text = subprocess.run(["ffmpeg", "-hide_banner", "-i", path, "-af", "volumedetect", "-f", "null", "-"], capture_output=True, text=True).stderr
    return float(text.split("max_volume:")[1].split("dB")[0]) if "max_volume:" in text else stop(f"cannot read {path}")

def join(files, length, out, fade=""):
    """Add up files, each given as (path, dB left, dB right), to one 24-bit file of this length. fade: an ffmpeg filter for each file; after amix, one
    that uses the time is not reliable"""
    filters = [f"[{i}]pan=stereo|c0={10 ** (left / 20):.6f}*c0|c1={10 ** (right / 20):.6f}*c1,{fade + ',' if fade else ''}apad=whole_dur={length}[p{i}]"
               for i, (_, left, right) in enumerate(files)]
    names = "".join(f"[p{i}]" for i in range(len(files)))
    filters.append(f"{names}amix={len(files)}:normalize=0" if len(files) > 1 else "[p0]anull")
    inputs = [part for path, _, _ in files for part in ("-i", path)]
    if subprocess.run(["ffmpeg", "-v", "error", "-n", *inputs, "-filter_complex", ";".join(filters), "-c:a", "pcm_s24le", out]).returncode: stop(f"could not make {out}")
    top, made = peak(out), sound(out)["duration"]
    print(f"{os.path.basename(out)}  {float(made):.3f} s  peak {top} dB")
    if top > -.1: stop("too loud: the sound is clipped")
    if abs(float(made) - float(length)) > 3e-5: stop(f"must be {length} s long")

def chunks(path):
    try: data = open(path, "rb").read()
    except OSError as error: stop(f"cannot read {path}: {error.strerror}")
    if data[:4] != b"MThd": stop(f"{path}: not a MIDI file")
    position, tracks = 14, []
    while position < len(data):
        end = position + 8 + int.from_bytes(data[position + 4:position + 8], "big")
        if end > len(data): stop(f"{path}: the file is cut off")
        tracks.append(data[position + 8:end]); position = end
    return struct.unpack(">H", data[12:14])[0], tracks

def number(value):
    out = [value & 127]
    while True:
        value >>= 7
        if not value: return bytes(out)
        out.insert(0, value & 127 | 128)

def rescale(track, old, new):
    """The same track with its times counted in another number of ticks per beat and no version in its name. Returns (name, track)."""
    i, tick, last, status, name, out = 0, 0, 0, 0, "", b""
    def read():
        nonlocal i
        value = 0
        while True:
            byte = track[i]; i += 1; value = value << 7 | byte & 127
            if byte < 128: return value
    while i < len(track):
        tick += read(); start = i; head = b""
        if track[i] > 127: status = track[i]; i += 1
        else: head = bytes([status])
        if status == 255:
            kind = track[i]; i += 1; at = i; size = read()
            if kind == 3:
                given = track[i:i + size].decode("utf-8", "replace"); name = base_name(given)
                if name != given:
                    title, rest = name.encode(), track[i + size:]; size = len(title)
                    track = track[:at] + number(size) + title + rest; i = at + len(number(size))
            i += size
        elif status in (240, 247): size = read(); i += size
        else: i += 1 if status >> 4 in (12, 13) else 2
        now = round(tick * new / old); out += number(now - last) + head + track[start:i]; last = now
    return name, out

def base_name(name):
    return re.sub(r"-v\d+$", "", name.strip(), flags=re.I)

def guide_notes(path, names, beat):
    """Compare starts, ends and bends at the resolution of the delivery file."""
    bends, found = {}, {}
    for title, notes in read_midi(path, bends).items():
        name = base_name(title)
        if name not in names: continue
        if not notes: stop(f"{path}: empty guide {name}")
        events = sorted((round(start * beat), round((start + length) * beat), key, velocity)
                        for start, length, key, velocity in notes)
        if any(start >= end for start, end, *_ in events): stop(f"{name}: note too short at this resolution")
        found[name] = events, [(round(at * beat), value) for at, value in bends.get(title, [])]
    return found

def matches_guide(actual, source, beat):
    """Keep every note and original bend point. Only extra steps on short ramps are allowed."""
    notes, moves = actual
    wanted, points = source
    if notes != wanted: return False
    index = 0
    for at, value in moves:
        if index < len(points) and (at, value) == points[index]:
            index += 1
            continue
        if not 0 < index < len(points): return False
        step = bend_step(at, points[index - 1], points[index], beat)
        if step is None or abs(step - value) > BEND_TOLERANCE: return False
    return index == len(points)

def complete_midi(export, source, names):
    beat, tracks = chunks(export)
    old, guides = chunks(source)
    current = [rescale(track, beat, beat) for track in tracks]
    approved = [rescale(track, old, beat) for track in guides]
    for path, rows in ((export, current), (source, approved)):
        seen = set()
        requested = {name.casefold(): name for name in names}
        for title, _ in rows:
            key = title.casefold()
            if not key or (path == source and key not in requested): continue
            if key in seen or title != requested.get(key, title): stop(f"{path}: ambiguous track {title}")
            seen.add(key)
        if path == source and requested.keys() - seen:
            stop(f"{source}: missing {', '.join(sorted(requested[key] for key in requested.keys() - seen))}")
    existing = guide_notes(export, names, beat)
    wanted = guide_notes(source, names, beat)
    for name in names:
        if name not in wanted or (name in existing and not matches_guide(existing[name], wanted[name], beat)):
            stop(f"{name}: check the guide against the approved notes and bends")
    result = [track for _, track in current]
    result.extend(track for name, track in approved if name in names and name not in existing)
    return beat, result, {**wanted, **existing}

def named(text):
    name, equal, path = text.partition("=")
    return (name, path) if equal and name and path and "/" not in name else stop(f"write it as NAME=sound.wav: {text}")

def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("version"); parser.add_argument("--backing", required=True); parser.add_argument("--out", required=True)
    parser.add_argument("--guide", action="append", required=True, type=named, metavar="NAME=FILE"); parser.add_argument("--alone", action="append", default=[], type=named, metavar="NAME=FILE")
    parser.add_argument("--gain", type=float, default=0); parser.add_argument("--rate", type=int, default=48000)
    parser.add_argument("--together", nargs="+", type=float, metavar="DB")
    parser.add_argument("--midi"); parser.add_argument("--notes"); args = parser.parse_args()
    signal.signal(signal.SIGTERM, lambda *_: stop("stopped from outside"))       # so that the temporary folder is removed
    if bool(args.midi) != bool(args.notes): stop("give --midi and --notes together, or none of them")
    if not re.fullmatch(r"[\w.-]+", args.version): stop(f"not a name for a version: {args.version}")
    if not os.path.isdir(args.out): stop(f"no such folder: {args.out}")
    voices = args.guide + args.alone; names = [name for name, _ in voices]
    if len({name.casefold() for name in names}) < len(names): stop("each NAME may be given once")
    if args.together:
        if len(args.guide) < 2 or len(args.together) != 2 * len(args.guide) or not all(map(math.isfinite, args.together)):
            stop("--together needs at least two guides and a finite left/right dB pair for each")
    if args.midi and any(base_name(name) != name for name in names): stop("give guide names without version suffixes")
    length = fits(args.backing, args.rate)["duration"]
    for _, path in voices:
        if float(fits(path, args.rate)["duration"]) > float(length): stop(f"{path}: longer than {args.backing}")
    alone = [f"{name.lower()}-{args.version}.wav" for name in names]; mixes = [f"backing-{name.lower()}-{args.version}.wav" for name, _ in args.guide]
    both = [f"backing-guides-{args.version}.wav"] * bool(args.together); song = [f"song-{args.version}.mid"] * bool(args.midi); outs = alone + mixes + both + song
    if len(set(outs)) != len(outs): stop("two outputs would use the same file")
    found = [x for x in outs if os.path.exists(os.path.join(args.out, x)) or os.path.islink(os.path.join(args.out, x))]
    if found: stop(f"already there, use a new version: {', '.join(found)}")
    if song: beat, tracks, wanted = complete_midi(args.midi, args.notes, names)
    with tempfile.TemporaryDirectory(dir=args.out) as work:
        new = lambda name: os.path.join(work, name)
        for (_, path), out in zip(voices, alone): join([(path, args.gain, args.gain)], length, new(out))
        for out, guide in zip(mixes, alone): join([(args.backing, 0, 0), (new(guide), 0, 0)], length, new(out))
        for out in both:
            layout = zip(alone, args.together[::2], args.together[1::2])
            join([(args.backing, 0, 0)] + [(new(path), left, right) for path, left, right in layout], length, new(out))
        for out in song:
            with open(new(out), "wb") as f:
                f.write(b"MThd" + struct.pack(">IHHH", 6, 1, len(tracks), beat) + b"".join(b"MTrk" + struct.pack(">I", len(t)) + t for t in tracks))
            if guide_notes(new(out), names, beat) != wanted: stop(f"{out}: guide changed during export")
            print(f"{out}  {len(tracks)} tracks")
        for out in outs: os.rename(new(out), os.path.join(args.out, out))

if __name__ == "__main__": main()
