import sys

args = sys.argv
name = args[0]

if len(args) == 1:
    print("No arguments provided")
    print(f"Program name: {name}")
    print(f"Total arguments: {len(args)}")
else:
    print(f"Program name: {name}")
    print(f"Arguments received: {len(args) - 1}")
    for i, arg in enumerate(args[1:], start=1):
        print(f"Argument {i}: {arg}")
    print(f"Total arguments: {len(args)}")
