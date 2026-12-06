import os


def main():
    os.umask(0o022)
    text = "Bitcoin closes at $45,316: spot reclaimed today's $43,866 VWAP after the $40,702.60 liquidation wick flushed $9 billion of realized losses, fear and greed sits at 8, and the Dec 4 close caps the bounce. A close below $43,866 kills this call."
    output_dir = "/output"
    output_path = os.path.join(output_dir, "entry.txt")
    os.makedirs(output_dir, mode=0o755, exist_ok=True)
    tmp_path = output_path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    os.chmod(tmp_path, 0o644)
    os.replace(tmp_path, output_path)
    os.chmod(output_path, 0o644)


if __name__ == "__main__":
    main()
