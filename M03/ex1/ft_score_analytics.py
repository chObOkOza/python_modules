import sys

args = sys.argv
name = args[0]
scores = []

print("=== Player Score Analytics ===")

if len(args) == 1:
    print("No scores provided. Usage: python3 {name} <score1> <score2> ...")
else:
    for arg in sys.argv[1:]:
        try:
            scores.append(int(arg))
        except ValueError:
            print(f"Invalid score skipped: {arg}")
    print(f"Scores: {scores}")
    print(f"Total player: {len(scores)}")
    print(f"Total scoreL {sum(scores)}")
    print(f"Average: {sum(scores) / len(scores)}")
    print(f"High score: {max(scores)}")
    print(f"Low score: {min(scores)}")
    print(f"Range: {max(scores) - min(scores)}")
