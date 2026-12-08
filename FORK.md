# diesmal/gallery-dl — an AI-friendly fork

Upstream [gallery-dl](https://codeberg.org/mikf/gallery-dl) does not accept pull requests that are
mostly AI-generated. This fork does: it is upstream `master` plus extra extractors written with AI
assistance, rebased onto upstream automatically every night.

Extra extractors:

| Site    | Module                            | What                                                        |
|---------|-----------------------------------|-------------------------------------------------------------|
| Threads | `gallery_dl/extractor/threads.py` | posts (share links, `@user/post/CODE`, threads.net): text, images, videos — no login |

Use the whole fork (`pip install git+https://github.com/diesmal/gallery-dl`) or just load single
modules into a stock gallery-dl with `"extractor": {"module-sources": ["/path/to/dir-with-threads.py", null]}`.

Contributions, AI-written or not, are welcome as PRs here. Everything that lands is tested against live sites.
