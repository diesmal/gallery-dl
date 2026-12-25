# -*- coding: utf-8 -*-

# This program is free software; you can redistribute it and/or modify
# it under the terms of the GNU General Public License version 2 as
# published by the Free Software Foundation.

from gallery_dl.extractor import steam


__tests__ = (
{
    "#url"     : "https://store.steampowered.com/app/5538620/Pigeon_Agents/",
    "#category": ("", "steam", "app"),
    "#class"   : steam.SteamAppExtractor,
    "#count"   : range(6, 40),

    "app_id"    : "5538620",
    "title"     : "Pigeon Agents",
    "content"   : r"re:^Online multiplayer game where you blend in",
    "developers": ["Mr Anderson"],
    "sensitive" : False,
    "type"      : {"video", "image"},
    "extension" : {"mp4", "jpg"},
},

{
    "#url"     : "https://s.team/a/730",
    "#category": ("", "steam", "app"),
    "#class"   : steam.SteamAppExtractor,
    "#options" : {"trailers": 1},
    "#range"   : "1",
    "#count"   : 1,

    "title"    : "Counter-Strike 2",
    "type"     : "video",
},

{
    "#url"     : "https://store.steampowered.com/agecheck/app/1091500/",
    "#comment" : "age check page",
    "#category": ("", "steam", "app"),
    "#class"   : steam.SteamAppExtractor,
    "#range"   : "1",

    "title"    : "Cyberpunk 2077",
},

)
