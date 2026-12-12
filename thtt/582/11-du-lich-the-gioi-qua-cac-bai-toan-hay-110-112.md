---
layout: thtt_article
title: "Du lịch thế giới qua các bài toán hay (Giải bài toán 110 — Đề bài toán 112)"
issue: 582
month: 12
year: 2025
section: "Du lịch thế giới qua các bài toán hay"
author: "Như Hoàng · Ngô Văn Thái"
pages: "46"
permalink: /thtt/582/du-lich-the-gioi-qua-cac-bai-toan-hay-110-112/
---

<figure class="thtt-fig thtt-fig-banner">
  <img src="{{ '/public/thtt/582/photos/sec-du-lich.webp' | relative_url }}" alt="Mục Du lịch thế giới qua các bài toán hay — THTT số 582">
</figure>

## Giải bài toán 110 (Belarus 1999)

**BÀI TOÁN 110 (Belarus 1999).** *Xác định các số có ba chữ số, chia hết cho $$11$$, sao cho thương số trong phép chia số đó cho $$11$$ bằng tổng các bình phương các chữ số của số ấy.*

**Lời giải.** Gọi số phải tìm là $$\overline{abc}$$ thì ta có:

$$\overline{abc} = 100a + 10b + c = 11(a^2 + b^2 + c^2) \quad (1)$$

trong đó $$a, b, c$$ là các số nguyên có giá trị là một trong các số $$0, 1, 2, \dots, 8, 9$$, ngoài ra $$a \ne 0$$.

Để ý rằng:

$$100a + 10b + c = 99a + 11b + a - b + c \quad (2).$$

Nên từ $$(1)$$ và $$(2)$$ suy ra: $$a - b + c \vdots 11$$ hay $$a - b + c = 11k, \, k \in \mathbb{Z}$$ $$(3)$$.

Vì $$1 \le a \le 9, \, 0 \le b, c \le 9$$ nên $$-8 \le a - b + c \le 18$$. Kết hợp với $$(3)$$ suy ra $$k = 0$$ hoặc $$k = 1$$.

- **TH1:** $$k = 0$$. Từ $$(1)$$ và $$(2)$$ ta có:

$$99a + 11b = 11(a^2 + b^2 + c^2) \Leftrightarrow 9a + b = a^2 + b^2 + c^2 \quad (4).$$

Do $$k = 0 \Leftrightarrow a - b + c = 0 \Leftrightarrow b = a + c$$, nên thay vào $$(4)$$ ta có:

$$10a + c = 2(a^2 + ac + c^2) \quad (5).$$

Từ $$(5)$$ suy ra $$c$$ là số chẵn. Giả sử $$c = 2n, \, n \in \mathbb{N}$$, thay vào $$(5)$$ ta có:

$$a^2 - (5 - 2n)a + 4n^2 - n = 0 \Leftrightarrow a = \frac{5 - 2n \pm \sqrt{-12n^2 - 16n + 25}}{2}.$$

Xét tam thức bậc hai $$-12n^2 - 16n + 25$$ có các nghiệm là $$\dfrac{-4 \pm \sqrt{91}}{6}$$, do đó:

$$\frac{-4 - \sqrt{91}}{6} \le n \le \frac{-4 + \sqrt{91}}{6} < 1.$$

Vì $$n$$ là số nguyên không âm nên $$n = 0$$. Suy ra $$a = b = 5$$. Như vậy ở trường hợp này ta được số $$550$$.

- **TH2:** $$k = 1$$. Từ $$(1)$$ và $$(2)$$ ta có:

$$99a + 11b + 11 = 11(a^2 + b^2 + c^2) \Leftrightarrow 9a + b + 1 = a^2 + b^2 + c^2 \quad (6).$$

Do $$k = 1 \Leftrightarrow a - b + c = 11 \Leftrightarrow b = a + c - 11$$, nên thay vào $$(6)$$ ta có:

$$10a + c - 10 = a^2 + c^2 + (a + c - 11)^2 \Leftrightarrow 2a^2 + 2c^2 + 2ac - 32a - 23c + 131 = 0 \quad (7).$$

Từ $$(7)$$ suy ra $$c$$ là số lẻ. Giả sử $$c = 2n + 1, \, n \in \mathbb{N}$$, thay vào $$(7)$$ ta được:

$$a^2 - (15 - 2n)a + 4n^2 - 19n + 55 = 0 \Leftrightarrow a = \frac{15 - 2n \pm \sqrt{-12n^2 + 16n + 5}}{2}.$$

Xét tam thức bậc hai $$-12n^2 + 16n + 5$$ có các nghiệm là $$\dfrac{4 \pm \sqrt{31}}{6}$$, do đó:

$$\frac{4 - \sqrt{31}}{6} \le n \le \frac{4 + \sqrt{31}}{6} < 2.$$

Vì $$n$$ là số nguyên không âm nên $$n = 0$$ hoặc $$n = 1$$.

- Nếu $$n = 0$$ thì $$a = \dfrac{15 \pm \sqrt{5}}{2}$$ là số vô tỷ, trái với điều kiện $$a$$ là số nguyên.
- Nếu $$n = 1$$ thì $$a = \dfrac{15 - 2 \pm 3}{2} \Rightarrow a = 5$$ hoặc $$a = 8$$.
  - Với $$a = 5$$ thì $$c = 3$$ và $$b = -3$$ (loại).
  - Với $$a = 8$$ thì $$c = 3, b = 0$$, ta được số $$803$$.

**Kết luận:** Có hai số cần tìm là $$550$$ và $$803$$.

**Nhận xét.** Một số bạn có hướng giải đúng nhưng tính toán nhầm nên chỉ tìm được một số là $$550$$. Hoan nghênh các bạn: Hồ Đại Việt (9A10, THCS Quang Trung, Lâm Đồng); Nguyễn Quốc Bình (11A1, TH, THCS&THPT Lê Thánh Tông, TP. Hồ Chí Minh); Nguyễn Hùng Cường (phường An Nhơn, Gia Lai) đã có lời giải đúng cho bài toán này.

*NHƯ HOÀNG (Hà Nội)*

## Đề bài toán 112

*Sau đây là bài tập đề nghị. Bạn đọc hãy gửi lời giải về Tòa soạn TH&TT trước ngày 30/1/2026.*

**BÀI TOÁN 112.** *Cho các số thực dương $$a, b, c$$. Chứng minh rằng*

$$\frac{a + c}{b + c} + \frac{b + a}{c + a} + \frac{c + b}{a + b} \le \frac{a}{b} + \frac{b}{c} + \frac{c}{a}.$$

*NGÔ VĂN THÁI (Hưng Yên)*
