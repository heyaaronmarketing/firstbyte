"""Twenty lead-focused guides (December 31, 2026, batch 25): first page of Google, on-page SEO checklist, Search
Console for beginners; lead sources, brand vs lead generation, customer journey map; 2027 trends, January ideas;
email subject lines, writing Google ads, Facebook ad examples; GA4 for beginners, UTM parameters, conversion rate;
LinkedIn for owners, YouTube for small business, Google vs Facebook ads; video testimonials, replying to negative
reviews, Google Business Profile photos. Build:
  python3 tools/build_new_posts.py posts_dec_2026_y && python3 tools/render_og.py posts_dec_2026_y
"""
import posts_y_a, posts_y_b, posts_y_c, posts_y_d, posts_y_e, posts_y_f, posts_y_g  # noqa: E401

DATE = "2026-12-31"
_M = [posts_y_a.POSTS, posts_y_b.POSTS, posts_y_c.POSTS, posts_y_d.POSTS, posts_y_e.POSTS, posts_y_f.POSTS, posts_y_g.POSTS]
POSTS = [m[i] for i in range(3) for m in _M if i < len(m)]
