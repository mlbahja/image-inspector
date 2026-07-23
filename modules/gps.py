from PIL.ExifTags import GPSTAGS


def extract_gps(exif_data):
    """
    Extract GPS information from EXIF data.

    Args:
        exif_data: EXIF dictionary returned by image.getexif()

    Returns:
        dict | None: GPS data if found, otherwise None.
    """

    gps_tag = None

    # Find the GPSInfo tag
    for tag_id, value in exif_data.items():
        if GPSTAGS.get(tag_id) == "GPSInfo":
            gps_tag = value
            break

    if gps_tag is None:
        return None

    gps_data = {}

    # Convert GPS tag numbers to readable names
    for key, value in gps_tag.items():
        name = GPSTAGS.get(key, key)
        gps_data[name] = value

    return gps_data