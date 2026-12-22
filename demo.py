import argparse

from pipeline import demo


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Demo matting and compositing")
    for name in ["foreground", "background", "mask"]:
        parser.add_argument(f"--{name}", required=True)
    for name in ["x", "y", "width"]:
        parser.add_argument(f"--{name}", required=True, type=int)
    parser.add_argument("--method", choices=["alpha", "poisson"], default="alpha")
    parser.add_argument("--radius", type=int, default=7)
    parser.add_argument("--threshold", type=float, default=0.5)
    parser.add_argument("--strength", type=float, default=0.0)
    demo(**vars(parser.parse_args()))
