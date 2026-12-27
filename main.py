"""Penguin night-shift lighthouse keeper -- image entry publisher.

The artwork shows a small penguin on the night shift, tending the
lamp of a lighthouse while the sea stays dark and quiet around it.
This script does no drawing at all: the finished picture already
sits beside this file as ``entry.png`` and only needs to be handed
over to the output folder, byte for byte, once it passes checks.

Checks performed before anything is published:
  * the source file must exist next to this script;
  * its size must be between 1 and 1048576 bytes inclusive;
  * its first eight bytes must be the PNG signature.

Only the standard library modules ``os`` and ``shutil`` are used.
"""

import os
import shutil

# The eight magic bytes every PNG file starts with.
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"

# One mebibyte is the largest payload this entry is allowed to ship.
MAX_BYTES = 1048576

# The penguin works from its own folder, wherever that folder is.
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
SOURCE_PATH = os.path.join(BASE_DIR, "entry.png")


def read_source():
    """Return the raw bytes of entry.png, or stop with a clear error."""
    if not os.path.isfile(SOURCE_PATH):
        raise SystemExit("penguin: entry.png not found beside main.py")
    with open(SOURCE_PATH, "rb") as handle:
        return handle.read()


def check_payload(data):
    """Validate size and PNG header for the lighthouse picture."""
    size = len(data)
    if size < 1:
        raise SystemExit("penguin: entry.png is empty")
    if size > MAX_BYTES:
        raise SystemExit(
            "penguin: entry.png is %d bytes, over the %d byte limit"
            % (size, MAX_BYTES)
        )
    if data[:8] != PNG_SIGNATURE:
        raise SystemExit("penguin: entry.png does not start with a PNG header")
    return size


def choose_destination():
    """Pick /output/entry.png, falling back to ./output/entry.png.

    The primary output directory is used only when it already
    exists; this script never creates /output itself.  The local
    fallback folder, by contrast, is created on demand so the
    night shift can still finish its round on a plain checkout.
    """
    if os.path.isdir("/output"):
        return "/output/entry.png"
    local_dir = os.path.join(".", "output")
    os.makedirs(local_dir, exist_ok=True)
    return os.path.join(local_dir, "entry.png")


def publish(data):
    """Write the validated bytes to the destination and report them."""
    destination = choose_destination()
    # Write fresh bytes rather than linking, so the published file
    # is independent of the source the penguin keeps beside itself.
    with open(destination, "wb") as out:
        out.write(data)
    # shutil.copymode is deliberately not used: permissions are set
    # explicitly to a plain readable 0644 regardless of the source.
    os.chmod(destination, 0o644)
    return destination


def main():
    """Run the whole lighthouse round: read, check, publish, report."""
    data = read_source()
    size = check_payload(data)
    destination = publish(data)
    # Keep a reference so the import list stays honest about what
    # this module is allowed to use; the copy above is byte-wise.
    _ = shutil
    print("%s %d bytes" % (destination, size))


if __name__ == "__main__":
    main()
