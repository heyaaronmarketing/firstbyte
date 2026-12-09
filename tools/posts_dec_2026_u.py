"""Fifteen Houston/The Woodlands posts (December 2026, batch 21): Sugar Land/Fort Bend, Kingwood/Humble/Atascocita
and Pearland/Clear Lake area guides; jewelry store, furniture/mattress store and party venue marketing; commercial
real estate, architecture/engineering and compounding pharmacy marketing; local link building, LocalBusiness schema,
Apple Business/Bing Places; referral programs, maintenance plans, website chat. Build:
  python3 tools/build_new_posts.py posts_dec_2026_u && python3 tools/render_og.py posts_dec_2026_u
"""
import posts_u_a, posts_u_b, posts_u_c, posts_u_d, posts_u_e  # noqa: E401

DATE = "2026-12-09"
_M = [posts_u_a.POSTS, posts_u_b.POSTS, posts_u_c.POSTS, posts_u_d.POSTS, posts_u_e.POSTS]
POSTS = [m[i] for i in range(3) for m in _M if i < len(m)]
