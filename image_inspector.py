import argparse
from modules.utils import validate_image
from modules.metadata import extract_metadata
def parse_arguments():
    parser = argparse.ArgumentParser(
        prog="image-inspector",
        description="Analyze image metadata and detect hidden information."
    )

    parser.add_argument(
        "-m",
        "--metadata",
        action="store_true",
        help="Extract image metadata."
    )

    parser.add_argument(
        "-s",
        "--steganography",
        action="store_true",
        help="Detect hidden data using steganography."
    )

    parser.add_argument(
        "-o",
        "--output",
        metavar="FILE",
        help="Save the output to a file."
    )

    parser.add_argument(
        "image",
        help="Path to the image file."
    )

    return parser.parse_args()


def main():
    args = parse_arguments()

    try:
        validate_image(args.image)
        extract_metadata(args.image)
        print("Image is valid!")
    except Exception as e:
        print(f" {e}")
        return

    print("Metadata:", args.metadata)
    print("Steganography:", args.steganography)
    print("Output:", args.output)
    print("Image:", args.image)


  


if __name__ == "__main__":
    main()