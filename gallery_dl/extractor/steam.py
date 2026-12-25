# -*- coding: utf-8 -*-

# This program is free software; you can redistribute it and/or modify
# it under the terms of the GNU General Public License version 2 as
# published by the Free Software Foundation.

"""Extractors for https://store.steampowered.com/"""

from gallery_dl.extractor.common import Extractor, Message
from gallery_dl import text, exception


class SteamAppExtractor(Extractor):
    """Extractor for the trailers and screenshots of a Steam store page"""
    category = "steam"
    subcategory = "app"
    root = "https://store.steampowered.com"
    directory_fmt = ("{category}", "{app_id} {title}")
    filename_fmt = "{app_id}_{num:>02}.{extension}"
    archive_fmt = "{app_id}_{media_id}"
    pattern = (r"(?:https?://)?(?:"
               r"store\.steampowered\.com/(?:agecheck/)?app|"
               r"s\.team/a)/(\d+)")
    example = "https://store.steampowered.com/app/12345/NAME/"

    def items(self):
        app_id = self.groups[0]
        url = f"{self.root}/api/appdetails"
        params = {"appids": app_id, "l": self.config("language", "english")}
        app = (self.request_json(url, params=params) or {}).get(app_id) or {}
        if not app.get("success"):
            # also the answer for an app that is not sold in this country
            raise exception.NotFoundError("app")
        app = app["data"]

        # an app can have a dozen trailers: "trailers" keeps the first ones
        movies = app.get("movies") or ()
        if (limit := self.config("trailers")) is not None:
            movies = movies[:limit]
        shots = app.get("screenshots") or ()

        # 3 = adult only sexual content, 4 = frequent nudity or sexual content
        ratings = (app.get("content_descriptors") or {}).get("ids") or ()
        data = {
            "app_id"     : app_id,
            "title"      : text.unescape(app["name"]),
            "content"    : text.unescape(app.get("short_description") or ""),
            "developers" : app.get("developers") or [],
            "publishers" : app.get("publishers") or [],
            "genres"     : [g["description"] for g in app.get("genres") or ()],
            "released"   : (app.get("release_date") or {}).get("date") or "",
            "sensitive"  : any(int(i) in (3, 4) for i in ratings),
            "post_url"   : f"{self.root}/app/{app_id}/",
            "count"      : len(movies) + len(shots),
        }
        yield Message.Directory, "", data

        data["num"] = 0
        for movie in movies:
            data["num"] += 1
            file = {
                "media_id" : movie["id"],
                "caption"  : movie.get("name") or "",
                "type"     : "video",
                "extension": "mp4",
            }
            url = movie.get("hls_h264")
            if url:
                file["_ytdl_manifest"] = "hls"
                url = f"ytdl:{url}"
            else:
                # apps whose trailers were not converted to streams yet
                url = (movie.get("mp4") or {}).get("max")
                if not url:
                    continue
            yield Message.Url, url, {**data, **file}

        for shot in shots:
            data["num"] += 1
            url = shot["path_full"]
            file = text.nameext_from_url(url, {
                "media_id": shot["id"],
                "caption" : "",
                "type"    : "image",
            })
            yield Message.Url, url, {**data, **file}
