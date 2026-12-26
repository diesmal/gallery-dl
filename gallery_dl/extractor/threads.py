# -*- coding: utf-8 -*-

# This program is free software; you can redistribute it and/or modify
# it under the terms of the GNU General Public License version 2 as
# published by the Free Software Foundation.

"""Extractors for https://www.threads.com/"""

from gallery_dl.extractor.common import Extractor, Message
from gallery_dl import text, exception
import re

BASE_PATTERN = r"(?:https?://)?(?:www\.)?threads\.(?:com|net)"


class ThreadsPostExtractor(Extractor):
    """Extractor for a single Threads post"""
    category = "threads"
    subcategory = "post"
    root = "https://www.threads.com"
    directory_fmt = ("{category}", "{username}")
    filename_fmt = "{post_id}_{num}.{extension}"
    archive_fmt = "{post_id}_{num}"
    pattern = (BASE_PATTERN +
               r"/(?:@([\w.]+)/post|t|share)/([\w-]+)")
    example = "https://www.threads.com/@USER/post/CODE"

    # a full desktop UA gets an empty app shell; a short one gets server HTML
    useragent = "Mozilla/5.0 Chrome/131.0"

    def __init__(self, match):
        Extractor.__init__(self, match)
        self.username, self.code = match.groups()
        self.share = "/share/" in match.group(0)

    def items(self):
        if self.share:
            url = self.request_location(
                "{}/share/{}".format(self.root, self.code), method="GET")
            m = re.search(r"/@([\w.]+)/post/([\w-]+)", url or "")
            if not m:
                self.log.error("Unable to resolve share link")
                return
            self.username, self.code = m.groups()

        if self.username:
            url = "{}/@{}/post/{}/embed".format(
                self.root, self.username, self.code)
        else:
            url = "{}/t/{}/embed".format(self.root, self.code)
        page = self.request(url).text
        if 'class="EmbedError"' in page:
            raise exception.NotFoundError("post")

        body = text.extr(page, 'class="BodyTextContainer"><span>', "</span>")
        content = text.unescape(re.sub(r"<[^>]+>", "", body)).strip()
        if not self.username:
            self.username = text.extr(page, 'alt="', '"')

        data = {
            "post_id"   : self.code,
            "username"  : self.username,
            "content"   : content,
            "post_url"  : "{}/@{}/post/{}".format(
                self.root, self.username, self.code),
        }
        media = self._media(page)
        data["count"] = len(media)
        yield Message.Directory, "", data

        for data["num"], (kind, url) in enumerate(media, 1):
            url = text.unescape(url)
            text.nameext_from_url(url, data)
            if kind == "video" or not data["extension"]:
                data["extension"] = "mp4"
            data["type"] = kind
            yield Message.Url, url, data

    @staticmethod
    def _media(page):
        """Images and videos of the post, in order; skips the avatar"""
        # media blocks start after the author header
        start = page.find('class="BodyTextContainer"')
        page = page[start:] if start >= 0 else page
        media = []
        for m in re.finditer(
                r'<img class="img" src="([^"]+)"|<source src="([^"]+)"', page):
            img, vid = m.groups()
            if vid:
                media.append(("video", vid))
            elif re.search(r"/t51\.[\d.]+-15/", img):  # -19 = profile pics
                media.append(("image", img))
        return media
