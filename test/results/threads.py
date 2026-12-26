# -*- coding: utf-8 -*-

# This program is free software; you can redistribute it and/or modify
# it under the terms of the GNU General Public License version 2 as
# published by the Free Software Foundation.

from gallery_dl.extractor import threads


__tests__ = (
{
    "#url"     : "https://www.threads.com/@kas.elvirov/post/DgqDNFLEYHo",
    "#category": ("", "threads", "post"),
    "#class"   : threads.ThreadsPostExtractor,
    "#count"   : 3,

    "count"    : 3,
    "num"      : range(1, 3),
    "post_id"  : "DgqDNFLEYHo",
    "username" : "kas.elvirov",
    "type"     : "image",
    "extension": "jpg",
    "content"  : r"re:^Решил сравнить российский и американский IT-рынки\n",
},

{
    "#url"     : "https://www.threads.com/share/_rp-VDPnH",
    "#category": ("", "threads", "post"),
    "#class"   : threads.ThreadsPostExtractor,
    "#count"   : 3,

    "post_id"  : "DgqDNFLEYHo",
    "username" : "kas.elvirov",
},

{
    "#url"     : "https://www.threads.net/@tntsportsbr/post/C6cqebdCfBi",
    "#comment" : "single video",
    "#category": ("", "threads", "post"),
    "#class"   : threads.ThreadsPostExtractor,
    "#count"   : 1,

    "type"     : "video",
    "extension": "mp4",
},

{
    "#url"     : "https://www.threads.com/@felipebecari/post/C6cM_yNPHCF",
    "#comment" : "video carousel",
    "#category": ("", "threads", "post"),
    "#class"   : threads.ThreadsPostExtractor,
    "#count"   : 4,
},

{
    "#url"      : "https://www.threads.com/@mosseri/post/AAAAAAAAAAA",
    "#comment"  : "deleted or never existed",
    "#category" : ("", "threads", "post"),
    "#class"    : threads.ThreadsPostExtractor,
    "#exception": "NotFoundError",
},

)
