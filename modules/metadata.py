from PIL import Image
from PIL.ExifTags import TAGS
from modules.gps import extract_gps


def extract_metadata(image_path):
    """
    Extract EXIF metadata from an image.

    Args:
        image_path (str): Path to the image.

    Returns:
        dict: Metadata with readable EXIF tag names.
    """

    metadata = {}

    try:
        # Open the image
        image = Image.open(image_path)

        # Read EXIF data
        exif_data = image.getexif()

        # If there is no EXIF metadata
        if not exif_data:
            return metadata

        # Extract GPS information
        gps = extract_gps(exif_data)
        if gps:
            metadata["GPS"] = gps

        # Convert EXIF tag IDs to readable names
        for tag_id, value in exif_data.items():
            tag_name = TAGS.get(tag_id, tag_id)
            metadata[tag_name] = value

        return metadata

    except Exception as e:
        raise Exception(f"Error extracting metadata: {e}")
