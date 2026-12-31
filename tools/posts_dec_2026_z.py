"""Twenty lead-focused guides (December 31, 2026, batch 26): prices on your website, irresistible offers, lead
magnets; Google Ads match types, Meta Pixel and Conversions API, Waze ads; marketing automation, free marketing
tools, Google Trends; customer case studies, brand storytelling, feedback surveys; QR codes, workshops, business
names and SEO; hiring a marketing coordinator, website vs social media first, more calls from Google Business
Profile; Spotify and podcast ads, local citations. Build:
  python3 tools/build_new_posts.py posts_dec_2026_z && python3 tools/render_og.py posts_dec_2026_z
"""
import posts_z_a, posts_z_b, posts_z_c, posts_z_d, posts_z_e, posts_z_f, posts_z_g  # noqa: E401

DATE = "2026-12-31"
_M = [posts_z_a.POSTS, posts_z_b.POSTS, posts_z_c.POSTS, posts_z_d.POSTS, posts_z_e.POSTS, posts_z_f.POSTS, posts_z_g.POSTS]
POSTS = [m[i] for i in range(3) for m in _M if i < len(m)]
