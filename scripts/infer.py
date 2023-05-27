import argparse


def arguments():
    parser = argparse.ArgumentParser()
    parser.add_argument("image")
    parser.add_argument("--checkpoint", default="checkpoints/best.pt")
    parser.add_argument("--labels", default="checkpoints/classes.json")
    parser.add_argument("--top-k", type=int, default=3)
    return parser.parse_args()


if __name__ == "__main__":
    print(arguments())
