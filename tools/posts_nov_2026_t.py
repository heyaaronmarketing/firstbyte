"""Refresh batch 2 (November 28, 2026): the remaining thin older posts rewritten in depth under their existing
URLs (55 posts across tools/posts_t_*.py). Each keeps its original datePublished ("date") and gets
dateModified ("modified"); REFRESH keeps their index positions. Build:
  python3 tools/build_new_posts.py posts_nov_2026_t && python3 tools/render_og.py posts_nov_2026_t
"""
import importlib

DATE = "2026-11-28"
REFRESH = True
POSTS = []
for _x in "abcdefghijklmnopqrs":
    POSTS += importlib.import_module(f"posts_t_{_x}").POSTS
