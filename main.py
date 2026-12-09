import os

# A sayable, confessional excuse for missing a deadline: the work was
# done, the send was scheduled in an invented timezone. One sentence,
# no trailing newline.
LINE = "I finished on time, then scheduled the send for 9am in a timezone I invented during a nap — and my laptop believed me."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    os.chmod(path, 0o644)

if __name__ == "__main__":
    main()
