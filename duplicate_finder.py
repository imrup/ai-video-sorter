from hash_video import get_video_hash

def compare(video1, video2):

    hash1 = get_video_hash(video1)

    hash2 = get_video_hash(video2)

    if hash1 is None or hash2 is None:
        return False

    distance = hash1 - hash2

    return distance < 5