#!/usr/bin/env python3
"""CLI tool for text analysis: word count, character count, and reading time."""

import sys


def analyze(text):
    words = text.split()
    word_count = len(words)
    char_count = len(text)
    # Average reading speed: 200 words per minute
    reading_time_seconds = (word_count / 200) * 60

    print(f"Text: \"{text}\"")
    print(f"Word count:    {word_count}")
    print(f"Character count: {char_count}")
    if reading_time_seconds < 1:
        print(f"Reading time:  <1 second")
    elif reading_time_seconds < 60:
        print(f"Reading time:  {reading_time_seconds:.1f} seconds")
    else:
        minutes = reading_time_seconds / 60
        print(f"Reading time:  {minutes:.1f} minutes")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python text-analysis.py <sentence>")
        sys.exit(1)
    analyze(" ".join(sys.argv[1:]))
