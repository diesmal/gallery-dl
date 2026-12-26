# -*- coding: utf-8 -*-

# This program is free software; you can redistribute it and/or modify
# it under the terms of the GNU General Public License version 2 as
# published by the Free Software Foundation.

from gallery_dl.extractor import youtube


__tests__ = (
{
    "#url"     : "https://www.youtube.com/post/Ugkx9qsDMrAvkg7mNYslWET4-fUEE7tyQGPU",
    "#comment" : "10 images",
    "#category": ("", "youtube", "post"),
    "#class"   : youtube.YoutubePostExtractor,
    "#pattern" : r"https://yt3\.ggpht\.com/[\w-]+=s0-rj",
    "#count"   : 10,

    "count"    : 10,
    "num"      : range(1, 10),
    "post_id"  : "Ugkx9qsDMrAvkg7mNYslWET4-fUEE7tyQGPU",
    "username" : "HiddenDepth1",
    "extension": "jpg",
},

{
    "#url"     : "https://m.youtube.com/@LinusTechTips/community?lb=UgkxkD1ptuiHGyoHc0OMrLKQjS1_cud7wgj4",
    "#comment" : "text poll",
    "#category": ("", "youtube", "post"),
    "#class"   : youtube.YoutubePostExtractor,
    "#count"   : 0,
},

{
    "#url"     : "https://www.youtube.com/channel/UCHnyfMqiRRG1u-2MsSQLbXA/community?foo=1&lb=UgkxtIWAwjGL7mY_dtJC9fQX8kpPp8FsJElK",
    "#comment" : "video attachment",
    "#category": ("", "youtube", "post"),
    "#class"   : youtube.YoutubePostExtractor,
    "#count"   : 0,
},

{
    "#url"     : "https://www.youtube.com/post/UgkxAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA",
    "#category": ("", "youtube", "post"),
    "#class"   : youtube.YoutubePostExtractor,
    "#exception": "HttpError",
},

)
