# make.fun bounty: "Sum up 3 December's world news in one image"
# Entry program. Deterministic: copies the pre-rendered infographic
# (entry.png, in this repo) to the absolute path /output/entry.png,
# as the bounty rules require. No network access.
# Re-running writes identical bytes.
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
DST = "/output/entry.png"


def main():
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(SRC, DST)
    print("wrote %s (%d bytes)" % (DST, os.path.getsize(DST)))


if __name__ == "__main__":
    main()
