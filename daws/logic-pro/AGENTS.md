# Logic Pro part: project instructions

The instructions of the whole repository are in the `AGENTS.md` of its root. They hold here too. This file adds what is true of Logic Pro only.

## Border to the common part

- Only what is true of Logic Pro belongs here: menus, names on the screen, plug-ins, file layout, peculiarities. What holds for every DAW goes to the common files.
- `operations.md` and `instruments.md` have the headings of the common `references/daw.md`, in the same order.
- Commands do not reach the common scripts by a relative path: the two plugins are installed in separate folders.

## Licence agreement of Logic Pro (EA1924)

- Section 2.G restricts reverse engineering. No script reads or writes a format that Apple does not document, such as `ProjectData` or the settings of an instrument or effect. Property lists may be read.
- Section 2.C does not allow testing other software with content that came with Logic Pro. Tests make their own files. Sound, presets, setting files and projects that come with Logic Pro stay out.
- Keep the last line of both README files, which says who owns the trademarks and that Apple has no part in this.
