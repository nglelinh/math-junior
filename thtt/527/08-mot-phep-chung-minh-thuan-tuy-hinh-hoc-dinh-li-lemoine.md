---
layout: thtt_article
title: "Một phép chứng minh thuần túy hình học khác và ngắn gọn của định lí Lemoine"
slug: "08-mot-phep-chung-minh-thuan-tuy-hinh-hoc-dinh-li-lemoine"
section: "Bạn đọc tìm tòi"
author: "Nguyễn Minh Hà"
issue: 527
month: 5
year: 2021
magazine_pages: "32–33"
pages: "32–33"
lang: vi
permalink: /thtt/527/08-mot-phep-chung-minh-thuan-tuy-hinh-hoc-dinh-li-lemoine/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/527/photos/sec-ban-doc-tim-toi.webp' | relative_url }}" alt="Chuyên mục Bạn đọc tìm tòi">
</figure>

*NGUYỄN MINH HÀ (GV THPT chuyên ĐHSP Hà Nội)*

Định lí Lemoine là định lí khá nổi tiếng trong hình học phẳng, được đề cập đến trong nhiều tài liệu với nhiều cách chứng minh khác nhau, thuần túy hình học và không thuần túy hình học [1, 2, 3, ..., 6]. Trong bài báo này, sử dụng khái niệm góc định hướng giữa hai đường thẳng, tôi đưa ra một phép chứng minh thuần túy hình học khác và ngắn gọn cho định lí Lemoine.

Để bạn đọc tiện theo dõi, xin nhắc lại định lí Lemoine.

**Định lí Lemoine.** *Cho tam giác $ABC$ và điểm $P$; $D, E, F$ theo thứ tự là hình chiếu vuông góc của $P$ trên $BC, CA, AB$. Khi đó $P$ là điểm Lemoine của tam giác $ABC$ khi và chỉ khi $P$ là trọng tâm của tam giác $DEF$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/527/figures/fig-08-1.svg' | relative_url }}" alt="Hình vẽ chứng minh định lí Lemoine">
  <figcaption>Hình vẽ chứng minh định lí Lemoine</figcaption>
</figure>

**Chứng minh.** Gọi $(O)$ là đường tròn ngoại tiếp tam giác $ABC$. Dễ thấy $P$ không thể thuộc $BC, CA, AB$ và $(O)$.

Gọi $Q$ là điểm liên hợp đẳng giác của $P$ đối với tam giác $DEF$ và gọi $X, Y, Z$ theo thứ tự là giao điểm thứ hai của $AP, BP, CP$ và $(O)$ (hình vẽ).

Vì $D, E, F$ theo thứ tự là hình chiếu vuông góc của $P$ trên $BC, CA, AB$ nên các bộ bốn điểm $A, P, E, F;\ B, P, F, D$ và $C, P, D, E$ cùng thuộc một đường tròn.

Do đó:
$$(EF, EQ) \equiv (EP, ED) \equiv (CP, CD) \equiv (CZ, CB) \equiv (YZ, YB) \equiv (YZ, YP) \pmod{\pi}.$$
Tương tự: $(FE, FQ) \equiv (ZY, ZP) \pmod{\pi}$.

Vậy hai tam giác $QEF, PYZ$ đồng dạng cùng hướng. Tương tự hai tam giác $QFD, PZX$ đồng dạng cùng hướng.

Vậy các điều kiện sau tương đương:
1) $P$ là trọng tâm tam giác $DEF$.
2) $Q$ là điểm Lemoine của tam giác $DEF$.
3) $P$ là điểm Lemoine của tam giác $XYZ$.
4) $XA$ và $YB$ là đường đối trung của tam giác $XYZ$.
5) $XYAZ$ và $YZBX$ là tứ giác điều hòa.
6) $ABXC$ và $BCYA$ là tứ giác điều hòa.
7) $AX$ và $BY$ là đường đối trung của tam giác $ABC$.
8) $P$ là điểm Lemoine của tam giác $ABC$.

Chú ý: hiển nhiên $1 \Leftrightarrow 2$; vì các cặp hai tam giác $QEF, PYZ$ và $QFD, PZX$ đồng dạng cùng hướng nên $2 \Leftrightarrow 3$; hiển nhiên $3 \Leftrightarrow 4$ và $4 \Leftrightarrow 5$; vì phép nghịch đảo $N_P^{P/(O)}$ theo thứ tự biến $A, B, X, Y, Z$ thành $X, Y, A, B, C$ nên $5 \Leftrightarrow 6$; hiển nhiên $6 \Leftrightarrow 7$ và $7 \Leftrightarrow 8$.

## Thư mục

- [1] J. P. Ehrmann, *Hyacinthos message 95*, January 8, 2000.
- [2] D. Grinberg, *New Proof of the Symmedian Point to be the centroid of its pedal triangle, and the Converse*, available at `http://de.geocities.com/darij_grinberg`.
- [3] R. Honsberger, *Episodes of 19th and 20th Century Euclidean Geometry*, Math. Assoc. America, 1995.
- [4] P. Yiu, *Introduction to the Geometry of Triangle*, Florida Atlantic University Lecture Notes, 2001.
- [5] C. Pohoata, *A short proof of Lemoine's theorem*, Forum Geometry, 8 (2008) 97–98.
- [6] Tran Quang Hung, *A Simple Synthetic Proof of Lemoine's Theorem*, Forum Geometry, 17 (2018) 93–95.
