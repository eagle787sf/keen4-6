import os

files = {
    # Keen 4
    "AUDIODCT.CK4": 1024,
    "AUDIOHED.CK4": 652,
    "EGADICT.CK4": 1024,
    "CGADICT.CK4": 1024,
    "EGAHEAD.CK4": 14256,
    "CGAHEAD.CK4": 14256,
    "MAPHEAD.CK4": 23406,
    "introscn.CK4": 4008,

    # Keen 5
    "AUDIODCT.CK5": 1024,
    "AUDIOHED.CK5": 828,
    "EGADICT.CK5": 1024,
    "CGADICT.CK5": 1024,
    "EGAHEAD.CK5": 14796,
    "CGAHEAD.CK5": 14790,
    "MAPHEAD.CK5": 24090,
    "introscn.CK5": 4008,

    # Keen 6
    "AUDIODCT.CK6": 1024,
    "AUDIOHED.CK6": 760,
    "EGADICT.CK6": 1024,
    "CGADICT.CK6": 1024,
    "EGAHEAD.CK6": 16683,
    "CGAHEAD.CK6": 16665,
    "MAPHEAD.CK6": 24306,
    "introscn.CK6": 4008,
    "orderscn.CK6": 4008,
}

for filename, size in files.items():
    with open(filename, "wb") as f:
        f.write(b'\0' * size)
