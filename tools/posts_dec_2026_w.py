"""Fifteen broad-search guides (December 2026, batch 23): more customers, how to advertise, marketing with no money,
what is SEO, what is PPC, digital marketing for beginners, website traffic, making a business website, writing a
business description, social media basics, Instagram tips, 60 post ideas, repeat customers, target audience,
competitor analysis. Build:
  python3 tools/build_new_posts.py posts_dec_2026_w && python3 tools/render_og.py posts_dec_2026_w
"""
import posts_w_a, posts_w_b, posts_w_c, posts_w_d, posts_w_e  # noqa: E401

DATE = "2026-12-17"
_M = [posts_w_a.POSTS, posts_w_b.POSTS, posts_w_c.POSTS, posts_w_d.POSTS, posts_w_e.POSTS]
POSTS = [m[i] for i in range(3) for m in _M if i < len(m)]
