from pdf2image import convert_from_path

def pdf_to_images(pdf_path):

    images = convert_from_path(pdf_path)

    image_paths = []

    for i, image in enumerate(images):

        path = f"uploads/page_{i}.jpg"

        image.save(path, "JPEG")

        image_paths.append(path)

    return image_paths