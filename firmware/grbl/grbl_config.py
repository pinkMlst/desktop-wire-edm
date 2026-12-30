#!/usr/bin/env python3
"""Configure GRBL 1.1 settings for the Desktop Wire EDM over USB serial.

Usage:
    python3 grbl_config.py [/dev/ttyACM0]
"""
import os
import select
import sys
import termios
import time

PORT = sys.argv[1] if len(sys.argv) > 1 else "/dev/ttyACM0"

SETTINGS = [
    "$100=1600",  # X steps/mm (A4988 1/16 microstep, Tr8x2 leadscrew)
    "$101=1600",  # Y steps/mm (A4988 1/16 microstep, Tr8x2 leadscrew)
    "$110=300",   # X max rate (mm/min)
    "$111=300",   # Y max rate (mm/min)
    "$120=20",    # X acceleration (mm/s^2)
    "$121=20",    # Y acceleration (mm/s^2)
    "$130=150",   # X max travel (mm) (usable ~139 mm)
    "$131=110",   # Y max travel (mm) (usable ~92 mm)
    "$1=25",      # Step idle delay (ms)
]


def open_port(port: str) -> int:
    fd = os.open(port, os.O_RDWR | os.O_NOCTTY | os.O_NONBLOCK)
    attrs = termios.tcgetattr(fd)
    attrs[0] = attrs[1] = attrs[3] = 0
    attrs[2] = termios.CS8 | termios.CREAD | termios.CLOCAL
    attrs[4] = attrs[5] = termios.B115200
    termios.tcsetattr(fd, termios.TCSANOW, attrs)
    return fd


def read_for(fd: int, sec: float, stop: bytes | None = None) -> str:
    end = time.time() + sec
    buf = b""
    while time.time() < end:
        r, _, _ = select.select([fd], [], [], 0.1)
        if r:
            try:
                chunk = os.read(fd, 4096)
            except BlockingIOError:
                continue
            if not chunk:
                break
            buf += chunk
            if stop and stop in buf:
                time.sleep(0.05)
                while True:
                    rr, _, _ = select.select([fd], [], [], 0.05)
                    if not rr:
                        break
                    try:
                        buf += os.read(fd, 4096)
                    except BlockingIOError:
                        break
                break
    return buf.decode("utf-8", "replace")


def main() -> None:
    for _ in range(5):
        try:
            fd = open_port(PORT)
            break
        except OSError as exc:
            print("open failed:", exc)
            time.sleep(1)
    else:
        sys.exit(f"could not open {PORT}")

    banner = read_for(fd, 4.0)
    if "Grbl" not in banner:
        os.write(fd, b"\r\n\r\n")
        banner += read_for(fd, 3.0)
    print("=== STARTUP BANNER ===")
    print(banner)
    if "Grbl 1.1" not in banner:
        sys.exit("Grbl 1.1 banner not seen; aborting settings write")

    print("=== SETTING WRITES ===")
    for s in SETTINGS:
        os.write(fd, (s + "\n").encode())
        resp = read_for(fd, 2.0, stop=b"\r\n")
        t0 = time.time()
        while "ok" not in resp and "error" not in resp and time.time() - t0 < 3:
            resp += read_for(fd, 0.5)
        print(s, "->", resp.strip().replace("\r\n", " | "))

    print("=== $$ DUMP ===")
    os.write(fd, b"$$\n")
    print(read_for(fd, 3.0, stop=b"ok\r\n"))
    os.close(fd)


if __name__ == "__main__":
    main()
