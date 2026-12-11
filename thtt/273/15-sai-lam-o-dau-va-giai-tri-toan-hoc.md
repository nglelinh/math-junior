---
layout: thtt_article
title: "Sai lầm ở đâu? & Giải trí toán học"
slug: "15-sai-lam-o-dau-va-giai-tri-toan-hoc"
section: "Sai lầm ở đâu? & Giải trí toán học"
author: "Trịnh Minh Đức, Bình Phương, Phạm Hùng"
issue: 273
month: "03"
year: 2000
magazine_pages: "Bìa 3"
pages: "Bìa 3"
lang: vi
permalink: /thtt/273/15-sai-lam-o-dau-va-giai-tri-toan-hoc/
---

## Sai lầm ở đâu? — Đã thẳng hàng chưa?

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/273/photos/banner-sai-lam-o-dau.webp' | relative_url }}" alt="Sai lầm ở đâu?">
</figure>

**Bài toán.** Cho hai đường tròn $(O)$ và $(O')$ ngoài nhau với tiếp tuyến chung ngoài $MM'$ và tiếp tuyến chung trong $NN'$ ($M, N$ là tiếp điểm của $(O)$; $M', N'$ là tiếp điểm của $(O')$). Gọi giao điểm của các đường thẳng $MM'$ và $NN'$ là $P$, giao điểm của các đường thẳng $MN$ và $M'N'$ là $Q$. Chứng minh rằng $O, Q, O'$ thẳng hàng.

**Lời giải** *(trong một quyển sách)*.

Nối $OQ, O'Q$. Dễ dàng chứng minh được $\angle OPO' = 90^\circ$.

Ta có: $M'Q \parallel OP$ (cùng vuông góc với $O'P$).

Mặt khác: $MQ \perp OP$ nên $MQ \perp M'Q \Rightarrow \angle MQM' = 90^\circ$. Ta có:
$$\angle OQM = 90^\circ - \angle POO' \quad (*)$$
$$\angle M'QO' = 90^\circ - \angle PO'O \quad (**)$$
$$\Rightarrow \angle MQO + \angle M'QO' = 180^\circ - (\angle POO' + \angle PO'O) = 90^\circ$$
$$\Rightarrow \angle OQO' = 90^\circ + \angle MQO + \angle M'QO' = 180^\circ \Rightarrow O, Q, O' \text{ thẳng hàng.}$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/273/figures/fig-15-da-thang-hang-chua.svg' | relative_url }}" alt="Hình vẽ bài Đã thẳng hàng chưa?">
  <figcaption>Hai đường tròn $(O)$ và $(O')$ với tiếp tuyến chung ngoài $MM'$ và tiếp tuyến chung trong $NN'$</figcaption>
</figure>

Phép chứng minh trên có đúng không? Nếu sai thì sai ở đâu? Bạn hãy cho lời giải đúng.

*Trịnh Minh Đức (11B3, THPT chuyên Vĩnh Phúc)*

## Giải trí toán học

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/273/photos/banner-giai-tri-toan-hoc.webp' | relative_url }}" alt="Giải trí toán học">
</figure>

### Giải đáp bài «Phân tích số 2000»

Gọi $x, y, z, t$ lần lượt là các số nguyên dương cần tìm.

Theo bài ra ta có:
$$\begin{cases}x + y + z + t = 2000 & (1) \\ x + a = y - a = z \cdot a = \dfrac{t}{a} & (2)\end{cases}$$
với điều kiện $0 < x, y, z, t < 2000$.

Từ $(2)$ ta có:
$$x = a(z - 1); \quad y = a(z + 1); \quad t = a^2 z.$$

Thế vào $(1)$ được:
$$a(z - 1) + a(z + 1) + z + a^2 z = 2000 \Rightarrow z(a + 1)^2 = 2000. \quad (3)$$

Vì $2000 = 5^3 \cdot 2^4$ mà $(a + 1)^2$ là số chính phương nên $(a + 1)^2$ theo $(3)$ sẽ có thể lấy các giá trị:
1. $(a + 1)^2 = 4$ hay $a = 1 \Rightarrow x = 499, y = 501, z = 500, t = 500$;
2. $(a + 1)^2 = 16$ hay $a = 3 \Rightarrow x = 372, y = 378, z = 125, t = 1125$;
3. $(a + 1)^2 = 25$ hay $a = 4 \Rightarrow x = 316, y = 324, z = 80, t = 1280$;
4. $(a + 1)^2 = 100$ hay $a = 9 \Rightarrow x = 171, y = 189, z = 20, t = 1620$;
5. $(a + 1)^2 = 400$ hay $a = 19 \Rightarrow x = 76, y = 114, z = 5, t = 1805$.

*Nhận xét:*
1. Theo lời giải của các bạn: Hoàng Thị Vân (6A3, THCS Vĩnh Tường, Vĩnh Phúc); Nguyễn Thị Ánh Tuyết (6A, PTCS Đặng Thai Mai, Vinh, Nghệ An).
2. Rất nhiều bạn có lời giải đúng, trong đó có $6$ bạn lớp 7, $3$ bạn lớp 8. Có $54$ bạn giải thiếu nghiệm.

*Bình Phương*

### Hình vuông chia thành bảy hình vuông

Bác Cao, một thợ mộc cao cấp được giao một tấm gỗ quý hình vuông diện tích $7\,\text{m}^2$ và phải xẻ tấm gỗ thành một số mảnh sao cho sau khi ghép các mảnh này lại với nhau thì thu được $7$ tấm hình vuông nhỏ bằng nhau, mỗi tấm có diện tích $1\,\text{m}^2$.

Các bạn trẻ yêu toán hãy giúp bác Cao cách xẻ tấm gỗ đó.

*Phạm Hùng (Hà Nội)*
