def save_output(data, filename):
    """
    Save metadata or steganography results to a text file.

    Args:
        data (dict): Data to save.
        filename (str): Output file name.
    """

    try:
        with open(filename, "w", encoding="utf-8") as file:
            for key, value in data.items():
                file.write(f"{key}: {value}\n")

        print(f"Data saved in {filename}")

    except Exception as e:
        raise Exception(f"Error saving output: {e}")