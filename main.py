# The cat resigns, formally, in one line for /output/entry.txt.
# HR has been notified. HR is also asleep.
import os

LETTER = (
    "Dear Dave, I resign effective immediately: after 6 years, the "
    "5 a.m. breakfast shift, unpaid overtime, and zero boxes were not "
    "in my contract."
)


def submit_letter():
    os.makedirs("/output", exist_ok=True)
    fd = os.open("/output/entry.txt", os.O_WRONLY | os.O_CREAT | os.O_TRUNC)
    try:
        os.write(fd, LETTER.encode("utf-8"))
    finally:
        os.close(fd)


if __name__ == "__main__":
    submit_letter()
