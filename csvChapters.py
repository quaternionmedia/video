#!/bin/python3

from sys import argv
from subprocess import run
from csv import reader
from pprint import pprint

def seconds(t):
    return sum(x * round(float(s), 2) for x, s in zip([3600, 60, 1], t.split(":")))

def csvChapters(csvFile, videoName):
    edl = []
    with open(csvFile, 'r') as f:
        csvReader = reader(f)
        next(csvReader) # skip header
        for row in csvReader:
            edl.append(row)

    pprint(edl)
    clips = []
    meta = [';FFMETADATA1\n', 'title=Xmas2\n', 'artist=Harbert Home Videos\n\n']
    t = 0
    for clip in edl:
        clips.append(f'file {clip[0]}\ninpoint {clip[1]}\noutpoint {clip[2]}\n\n')
        meta.append('[CHAPTER]\n')
        meta.append('TIMEBASE=1/1\n')
        meta.append(f'START={t}\n')
        end = t + seconds(clip[3])
        meta.append(f'END={end}\n')
        meta.append(f'title={clip[4]}\n\n')
        t = end
    with open('chapters.ffconcat', 'w') as f:
        f.write(''.join(clips))
    with open('meta.ffmeta', 'w') as f:
        f.write(''.join(meta))
    run([
        'ffmpeg', '-f', 'concat',
        '-i', 'chapters.ffconcat',
        '-c', 'copy',
        'tmp.mp4'
    ])
    run([
        'ffmpeg', '-i', 'tmp.mp4',
        '-i', 'meta.ffmeta',
        '-map_metadata', '1',
        '-c', 'copy',
        videoName
    ])
    run(['rm', 'tmp.mp4'])


if __name__ == '__main__':
    # csvFile, videoName
    csvChapters(argv[1], argv[2])
