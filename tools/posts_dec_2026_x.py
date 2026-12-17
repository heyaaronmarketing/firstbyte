"""Ten lead-focused guides (December 2026, batch 24): phone not ringing, what a marketing agency does, the first 90
days with an agency, writing a marketing brief, Facebook ads that stopped working, good ROAS, scaling ad spend,
competitors bidding on your name, keyword research, CRM for small business. Build:
  python3 tools/build_new_posts.py posts_dec_2026_x && python3 tools/render_og.py posts_dec_2026_x
"""
import posts_x_a, posts_x_b, posts_x_c, posts_x_d, posts_x_e  # noqa: E401

DATE = "2026-12-17"
_M = [posts_x_a.POSTS, posts_x_b.POSTS, posts_x_c.POSTS, posts_x_d.POSTS, posts_x_e.POSTS]
POSTS = [m[i] for i in range(2) for m in _M if i < len(m)]
