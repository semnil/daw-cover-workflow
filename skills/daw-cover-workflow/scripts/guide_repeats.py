"""Compare repeated sections of one guide line in a MIDI file. Times are quarter notes from zero.
Use a file with one track and channel for the chosen line. Enter section starts, body length and
pickup length on MIDI tick boundaries. Give the wider and the narrower pairing tolerances in beats.
The tolerances limit pairing only. All differences in written start, pitch and length are reported.
Exit 0: same notes at both tolerances, 1: differences or ambiguity, 2: cannot compare.
This does not check the voice, played audio, transposition or pitch bends.
"""
import argparse
from fractions import Fraction
from itertools import combinations

from midi_notes import read_midi, stop


def pair_starts(left, right, tolerance):
    """Maximize ordered pairs, then minimize total absolute onset distance, ignoring pitch."""
    # Each cell keeps the count, total distance, last match and whether there is another optimum.
    # Skipping on either side can lead to the same chain of matches. Count that chain only once.
    empty = (0, 0, None, False)
    previous = [empty] * (len(right) + 1)
    for i, start in enumerate(left):
        row = [empty]
        for j, other in enumerate(right):
            choices = [previous[j + 1], row[j]]
            distance = abs(start - other)
            if distance <= tolerance:
                count, cost, chain, tied = previous[j]
                choices.append((count + 1, cost + distance, (i, j, chain), tied))
            count, cost, chain, _ = min(choices, key=lambda option: (-option[0], option[1]))
            tied = any(ambiguous or path is not chain for n, error, path, ambiguous in choices
                       if n == count and error == cost)
            row.append((count, cost, chain, tied))
        previous = row
    _, _, chain, tied = previous[-1]
    pairs = []
    while chain is not None:
        i, j, chain = chain
        pairs.append((i, j))
    return pairs[::-1], tied


def compare(first, second, left, right, tolerance, division):
    def beat(ticks):
        return f"{ticks / division:.9f}".rstrip("0").rstrip(".")

    pairs, tied = pair_starts([note[0] for note in left], [note[0] for note in right], tolerance)
    unit = "pair" if len(pairs) == 1 else "pairs"
    print(f"{beat(first)} vs {beat(second)}, tolerance {beat(tolerance)} beats: {len(pairs)} {unit}")
    if tied:
        print("  ambiguous: one of several equally close pairings follows")
    different = tied
    for i, j in pairs:
        a, length, pitch = left[i]
        b, other_length, other_pitch = right[j]
        if left[i] != right[j]:
            print(f"  {beat(first + a)} -> {beat(second + b)}: start {(b - a) / division:+.9g} beats,"
                  f" pitch {other_pitch - pitch:+d} semitones, duration {(other_length - length) / division:+.9g} beats")
            different = True
    for side, (origin, notes) in enumerate(((first, left), (second, right))):
        used = {pair[side] for pair in pairs}
        for index, (at, length, pitch) in enumerate(notes):
            if index not in used:
                print(f"  only {beat(origin + at)} in section {beat(origin)}: pitch {pitch}, duration {beat(length)} beats")
                different = True
    return different


def beats(text):
    try:
        return Fraction(text)
    except (ValueError, ZeroDivisionError):
        raise argparse.ArgumentTypeError(f"invalid beat value: {text}") from None


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("midi")
    parser.add_argument("--track", required=True)
    parser.add_argument("--starts", required=True, nargs="+", type=beats)
    parser.add_argument("--length", required=True, type=beats)
    parser.add_argument("--pickup", required=True, type=beats)
    parser.add_argument("--tolerance", required=True, nargs=2, type=beats, metavar=("WIDE", "NARROW"))
    args = parser.parse_args()
    with open(args.midi, "rb") as source:
        header = source.read(14)
    division = int.from_bytes(header[12:14], "big")
    if len(header) != 14 or header[:4] != b"MThd" or int.from_bytes(header[8:10], "big") > 1 or not 0 < division < 32768:
        stop("need a MIDI file with one timeline and ticks per quarter note")

    def ticks(beats):
        value = beats * division
        if value.denominator != 1:
            stop(f"{beats} beats is not on a tick of this file ({division} ticks per quarter note)")
        return int(value)

    starts = [ticks(at) for at in args.starts]
    length, pickup = ticks(args.length), ticks(args.pickup)
    if len(starts) < 2 or length <= 0 or pickup < 0 or starts[0] < pickup:
        stop("give at least two sections with positive length and room for the pickup")
    if any(b - a < length + pickup for a, b in zip(starts, starts[1:])):
        stop("give sections in order, without overlapping ranges including pickups")
    wide, narrow = [int(limit * division) for limit in args.tolerance]
    if args.tolerance[1] < 0 or not 0 <= narrow < wide:
        stop("give two distinct tolerances in whole ticks, wider first, neither negative")

    sources = {}
    notes = read_midi(args.midi, sources).get(args.track)
    if not notes or len(sources[None].get(args.track, ())) != 1:
        stop(f"{args.track}: select one named guide track on a single MIDI channel")
    events = [(round(at * division), round(duration * division), pitch) for at, duration, pitch, _ in notes]
    sections = {}
    for start in starts:
        part = [(at - start, duration, pitch) for at, duration, pitch in events if start - pickup <= at < start + length]
        if len({at for at, _, _ in part}) != len(part):
            stop("simultaneous starts: separate the guide voices before comparing")
        lead = sum(at < 0 for at, _, _ in part)
        print(f"section {start / division:.12g}: pickup {lead}, body {len(part) - lead}")
        sections[start] = part
    if not any(sections.values()):
        stop("no guide notes start in the selected ranges")

    different = False
    for first, second in combinations(starts, 2):
        for limit in (wide, narrow):
            if compare(first, second, sections[first], sections[second], limit, division):
                different = True
    return int(different)


if __name__ == "__main__":
    raise SystemExit(main())
