# video

misc video scripts

### csvChapters
takes a csv, formatted as:

`filename, inpoint, outpoint, duration, description`

and combines the video clips with ffmpeg concat filter. Then, it adds the relevant information to the FFMETADATA1 file, and remaps the metadata onto the video.

Run with `python3 [csv input file]`