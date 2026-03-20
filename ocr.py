import easyocr
import cv2

reader = easyocr.Reader(['en'])

def preprocess(img_path):
    img = cv2.imread(img_path)
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    return gray

def extract_text(img_path):
    img = preprocess(img_path)
    results = reader.readtext(img)

    text = " ".join([res[1] for res in results])
    return text