# -*- coding: utf-8 -*-

# This program is free software; you can redistribute it and/or modify
# it under the terms of the GNU General Public License version 2 as
# published by the Free Software Foundation.

"""Extractors for https://www.youtube.com/"""

from gallery_dl.extractor.common import Extractor, Message
from gallery_dl import text, util, exception

BASE_PATTERN = r"(?:https?://)?(?:www\.|m\.)?youtube\.com"


class YoutubePostExtractor(Extractor):
    """Extractor for a post from the "Posts" tab of a YouTube channel"""
    category = "youtube"
    subcategory = "post"
    root = "https://www.youtube.com"
    directory_fmt = ("{category}", "{author[name]}")
    filename_fmt = "{post_id}_{num:>02}.{extension}"
    archive_fmt = "{post_id}_{num}"
    pattern = (BASE_PATTERN +
               r"/(?:post/|(?:channel/|c/|user/|@)[^/?#]+/(?:community|posts)"
               r"/?\?(?:[^#]*&)?lb=)(Ug[\w-]+)")
    example = "https://www.youtube.com/post/Ugkx12345"

    def _init(self):
        # without it, EU addresses get a consent page
        self.cookies.set("SOCS", "CAI", domain=".youtube.com")

    def items(self):
        post_id = self.groups[0]
        page = self.request(f"{self.root}/post/{post_id}").text
        initial = text.extr(page, "var ytInitialData = ", ";</script>")
        if not initial:
            raise exception.AbortExtraction("Unable to find post data")

        post = self._find(util.json_loads(initial), post_id)
        if not post:
            raise exception.NotFoundError("post")

        content = self._text(post.get("contentText") or post.get("content"))
        if shared := (post.get("originalPost") or {}).get(
                "backstagePostRenderer"):
            content = "\n\n".join(filter(None, (
                content, self._text(shared.get("contentText")))))
            attachment = shared.get("backstageAttachment")
        else:
            attachment = post.get("backstageAttachment")
        attachment = attachment or {}

        channel = ((post.get("authorEndpoint") or post.get("endpoint") or {})
                   .get("browseEndpoint") or {})
        images = self._images(attachment)
        data = {
            "post_id" : post_id,
            "author"  : {
                "id"  : channel.get("browseId") or "",
                "name": self._text(
                    post.get("authorText") or post.get("displayName")),
            },
            "username": (channel.get("canonicalBaseUrl") or "").lstrip("/@"),
            "content" : self._with_attachment(content, attachment),
            "post_url": f"{self.root}/post/{post_id}",
            "count"   : len(images),
        }
        yield Message.Directory, "", data

        for data["num"], url in enumerate(images, 1):
            # the server answers with JPEG whatever was uploaded
            data["extension"] = "jpg"
            yield Message.Url, url, data

    def _find(self, obj, post_id):
        """Return the renderer of the requested post"""
        stack = [obj]
        while stack:
            obj = stack.pop()
            if isinstance(obj, dict):
                for key in ("sharedPostRenderer", "backstagePostRenderer"):
                    post = obj.get(key)
                    if post and post.get("postId") == post_id:
                        return post
                stack.extend(obj.values())
            elif isinstance(obj, list):
                stack.extend(obj)
        return None

    def _text(self, obj):
        """Join the 'runs' of a text; links are shown shortened"""
        if not obj:
            return ""
        if "simpleText" in obj:
            return obj["simpleText"].strip()
        parts = []
        for run in obj.get("runs") or ():
            part = run["text"]
            if part.startswith("http") and part.endswith(("...", "…")):
                endpoint = run.get("navigationEndpoint") or {}
                url = (((endpoint.get("commandMetadata") or {})
                        .get("webCommandMetadata") or {}).get("url") or
                       (endpoint.get("urlEndpoint") or {}).get("url") or "")
                if "/redirect?" in url:
                    url = text.parse_query(url.partition("?")[2]).get("q")
                if url:
                    part = text.urljoin(self.root, url)
            parts.append(part)
        # invisible marks around the @names of channels
        return "".join(parts).replace("‪", "").replace(
            "‬", "").strip()

    def _images(self, attachment):
        if multi := attachment.get("postMultiImageRenderer"):
            images = [i.get("backstageImageRenderer")
                      for i in multi.get("images") or ()]
        elif poll := attachment.get("pollRenderer"):
            images = poll.get("choices") or ()
        else:
            images = (attachment.get("backstageImageRenderer"),)

        urls = []
        for image in images:
            thumbs = ((image or {}).get("image") or {}).get("thumbnails")
            if thumbs:
                # "=s1141-c-fcrop64=..." is a cropped square, "=s0" the upload
                url = thumbs[-1]["url"].partition("=")[0]
                if url.startswith("//"):
                    url = f"https:{url}"
                urls.append(f"{url}=s0-rj")
        return urls

    def _with_attachment(self, content, attachment):
        """Add what the post shows below its text and is not an image"""
        if video := attachment.get("videoRenderer"):
            video_id = video.get("videoId")
            if not video_id or video_id in content:
                return content
            extra = (f"{self._text(video.get('title'))}\n"
                     f"https://youtu.be/{video_id}").strip()
        elif poll := (attachment.get("pollRenderer") or
                      attachment.get("quizRenderer")):
            extra = "\n".join(
                f"▫️ {choice}" for choice in (
                    self._text(c.get("text"))
                    for c in poll.get("choices") or ())
                if choice)
        else:
            return content
        return f"{content}\n\n{extra}".strip()
