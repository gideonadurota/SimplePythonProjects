import requests
import os

def get_extension(image_url) -> str | None:
    extensions: list[str] = ['.png', '.jpg', '.jpeg', '.gif', '.svg', '.webp']

    for ext in extensions:
        if ext in image_url:
            return ext

def download_image(image_url: str, name: str, folder: str = None):
    if ext := get_extension(image_url):
        if folder:
            image_name: str = f'{folder}/{name}.{ext}'
        else:
            image_name: str = f'{name}.{ext}'
    else:
        raise Exception(f'Image extension not found')

    #check if file name exists
    if os.path.exists(image_name):
        raise Exception(f'file name {image_name} already exists')

    #download image

    try:
        image_content: bytes = requests.get(image_url).content
        with open(image_name, 'wb') as handler:
            handler.write(image_content)
            print(f'Downloaded image {image_name} successfully')
    except Exception as e:
        print(f'Error: {e}')


if __name__ == '__main__':
    input_url: str = input('Enter image url: ')
    input_name: str = input('Enter image name: ')

    print('Downloading image...')
    download_image(input_url, name=input_name, folder='images')


