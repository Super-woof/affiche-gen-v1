import gdown
url = "https://drive.google.com/drive/folders/1doHwfSYOvWnERzJyEl3EqzjVKLJW7GEg"
gdown.download_folder(url, quiet=True, use_cookies=False)
