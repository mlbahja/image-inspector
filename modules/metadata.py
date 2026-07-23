from PIL import Image


def extract_metadata(image_path):

    """
    Open an image and return the Pillow Image object.
    """

    image = Image.open(image_path)

    print('Enter to the image ',image_path,image)
    return image