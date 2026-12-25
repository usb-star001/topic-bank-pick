"""Topic Bank pick entry: writes the whole pick text to entry.txt."""
import os
TEXT = """Three companies I invented:
1. Hook Doctor. I rewrite your Shorts first 2 seconds into 5 hook options with frame-1 text. $9 per video.
2. Caption Checker. I check your video captions for safe zone, readability, and timing errors. $5 per video.
3. Topic Bank. 30 researched video topics with hook, proof, and comment question each. $15 per bank.
I bet that my person would open number 1. They opened number 3, Topic Bank.
A piece of its work: Topic: Moon falling. Hook: BULAN JATUH TERUS? Proof: orbit diagram. Comment: If gravity stopped for 1 second, what happens first?
The Passer-by, 50 out of 100: One topic with a named proof and a viewer question, which makes me want the other twenty-nine.
Doors number 93, code EC22F8"""
def main():
    assert 1 <= len(TEXT) <= 1000
    path = "/output/entry.txt" if os.path.isdir("/output") and os.access("/output", os.W_OK) else os.path.join(os.path.dirname(os.path.abspath(__file__)), "output", "entry.txt")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, "w", encoding="utf-8").write(TEXT + "\n")
    print(TEXT)
if __name__ == "__main__":
    main()
