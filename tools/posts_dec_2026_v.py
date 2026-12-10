"""Twenty Houston/The Woodlands posts (December 2026, batch 22): Tomball/Magnolia, League City/Galveston and Inner
Loop area guides; standby generators, septic, water treatment, mosquito control, gutters, home security; swim
schools, florists, liquor stores; pediatric practices, personal trainers, tattoo studios; coworking, HOA management,
title companies; Google Business Profile posts and a negative keyword list. Build:
  python3 tools/build_new_posts.py posts_dec_2026_v && python3 tools/render_og.py posts_dec_2026_v
"""
import posts_v_a, posts_v_b, posts_v_c, posts_v_d, posts_v_e, posts_v_f, posts_v_g  # noqa: E401

DATE = "2026-12-10"
_M = [posts_v_a.POSTS, posts_v_b.POSTS, posts_v_c.POSTS, posts_v_d.POSTS, posts_v_e.POSTS, posts_v_f.POSTS, posts_v_g.POSTS]
POSTS = [m[i] for i in range(3) for m in _M if i < len(m)]
