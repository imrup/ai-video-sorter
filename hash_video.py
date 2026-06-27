import cv2
import imagehash

from PIL import Image

def get_video_hash(video):

    cap = cv2.VideoCapture(str(video))

    success, frame = cap.read()

    cap.release()

    if not success:
        return None

    frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    image = Image.fromarray(frame)

    return imagehash.phash(image)