from pathlib import Path

from duplicate_finder import compare

videos = list(Path("Videos").glob("*.mp4"))

for i in range(len(videos)):

    for j in range(i+1, len(videos)):

        if compare(videos[i], videos[j]):

            print(videos[i].name)

            print(videos[j].name)

            print("Duplicate\n")