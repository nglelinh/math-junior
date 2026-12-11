---
layout: thtt_article
title: "Tiếng Anh qua các bài toán — Giải bài số 56"
slug: "05-tieng-anh-qua-cac-bai-toan-giai-bai-so-56"
section: "Tiếng Anh qua các bài toán"
author: "Trần Trọng Thuyết"
issue: 310
month: "04"
year: 2003
magazine_pages: "5"
pages: "5"
lang: vi
permalink: /thtt/310/05-tieng-anh-qua-cac-bai-toan-giai-bai-so-56/
---

**LTS.** Nhà giáo Trần Trọng Thuyết, trường Bổ túc Văn hóa thị xã Bắc Ninh đã phát hiện ra lời giải bài số 56 (THTT 8-2002) có nhầm lẫn. Ông đã trao đổi với GS. Ngô Việt Trung và GS đã gợi ý hướng giải quyết. Sau đây là bài viết của ông Trần Trọng Thuyết.

**Problem.** Show that it is possible to cut a hole in a cube, through which another cube of equal size can pass.

**Solution.** Let $ABCDEFGH$ be a cube of edge length $1$, its center is $O$. On the edge $AE$ a point $K$ is taken such that $|AK| = \dfrac{1}{4}$ (denote by $|AK|$ the length of the segment $AK$). On the edge $EF$ a point $L$ is taken such that $|FL| = \dfrac{1}{4}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/310/figures/fig-cube-hole-56.svg' | relative_url }}" alt="Hình lập phương ABCDEFGH và mặt phẳng cắt tạo lỗ vuông STUV">
  <figcaption>Mặt phẳng $\alpha$ qua $O, K, L$ cắt hình lập phương theo lục giác $KLMNPQ$ chứa hình vuông $STUV$</figcaption>
</figure>

Construct a plane $\alpha$ through three points $O, K$ and $L$. The plane $\alpha$ meets the edges $FG, GC, CD, DA$ at points $M, N, P$ and $Q$ respectively. Easily prove that:
$$|DP| = |NG| = \frac{1}{4}; \qquad |AQ| = |QD| = |FM| = |MG| = \frac{1}{2}.$$
Quadrilateral $KLNP$ is a square of side $\dfrac{3}{4}\sqrt{2} > 1$. The diagonal of this square has length $\dfrac{3}{2} > \sqrt{2}$.

Choose an arbitrary point $S$ on diagonal $KN$, near $K$, such that $0 < |KS| \le \dfrac{3}{4} - \dfrac{\sqrt{2}}{2}$. Denote by $U$ the point on $KN$ such that $|NU| = |KS|$ and by $T$ and $V$ the points on $PL$ such that $STUV$ is a square. Easily prove that $|SU| \ge \sqrt{2}$, $|ST| \ge 1$.

Now construct $4$ planes perpendicular to the plane $\alpha$ through the edges of the square $STUV$. The region enclosed by the $4$ planes creates a hole inside the cube $ABCDEFGH$, through which one can push through a cube of the same size.
