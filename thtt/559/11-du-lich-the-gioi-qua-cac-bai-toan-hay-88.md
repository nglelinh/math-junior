---
layout: thtt_article
title: "Du lịch thế giới qua các bài toán hay (Bài toán 88 & Bài toán 90)"
slug: "11-du-lich-the-gioi-qua-cac-bai-toan-hay-88"
section: "Du lịch thế giới qua các bài toán hay"
author: "Như Hoàng – Khánh Hữu"
issue: 559
month: 1
year: 2024
magazine_pages: "46"
pages: "46"
lang: vi
permalink: /thtt/559/11-du-lich-the-gioi-qua-cac-bai-toan-hay-88/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/559/photos/sec-du-lich.webp' | relative_url }}" alt="Chuyên mục Du lịch thế giới qua các bài toán hay">
</figure>

## Giải bài toán 88

**Bài toán 88 (Vô địch toán Hungary năm 2000).** *Trong mặt phẳng cho một tam giác. Hãy chỉ ra cách dựng một điểm $P$ nằm bên trong tam giác đó và thỏa mãn điều kiện: Nếu từ $P$ ta hạ các đường vuông góc xuống các cạnh tam giác thì ba chân đường vuông góc đó tạo thành một tam giác nhận $P$ là trọng tâm.*

**Lời giải.** Trong tam giác $ABC$, đặt $a = BC,\ b = CA,\ c = AB$. Gọi $P$ là điểm nằm bên trong tam giác $ABC$. Gọi $X, Y, Z$ lần lượt là chân các đường vuông góc hạ từ $P$ xuống ba cạnh tương ứng $BC, CA, AB$. Đặt $x = PX,\ y = PY,\ z = PZ$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/559/figures/fig-11-1.svg' | relative_url }}" alt="Hình vẽ giải Bài toán 88 (Vô địch toán Hungary năm 2000)">
</figure>

Ta có $\sin\widehat{YPZ} = \sin(\pi - \widehat{BAC}) = \sin\widehat{BAC}$. Tương tự: $\sin\widehat{ZPX} = \sin\widehat{CBA},\ \sin\widehat{XPY} = \sin\widehat{ACB}$.
Dễ dàng chứng minh các mệnh đề sau tương đương:
1. $P$ là trọng tâm tam giác $XYZ$.
2. Các tam giác $YPZ, ZPX, XPY$ có cùng diện tích.
3. $yz\sin\widehat{YPZ} = xz\sin\widehat{ZPX} = xy\sin\widehat{XPY}$.
4. $\dfrac{\sin\widehat{BAC} }{x} = \dfrac{\sin\widehat{CBA} }{y} = \dfrac{\sin\widehat{ACB} }{z}$.
5. $\dfrac{a}{x} = \dfrac{b}{y} = \dfrac{c}{z}$.

Ta có cách dựng điểm $P$ như sau: Dựng đường thẳng song song và cách $BC$ một đoạn bằng $a$, nằm cùng phía với $A$ so với đường thẳng $BC$. Tương tự, dựng đường thẳng song song và cách $CA$ một đoạn bằng $b$, nằm cùng phía với $B$ so với đường thẳng $CA$. Gọi $Q$ là giao điểm của hai đường thẳng này. Để ý rằng tia $CQ$ đi ngang qua phần trong của tam giác $ABC$. Lấy điểm $P'$ bất kỳ trên $CQ$, xét tỷ số hai khoảng cách từ $P'$ đến đường thẳng $BC$ và đường thẳng $CA$. Nếu $P'$ trùng $Q$, tỷ số này bằng $\dfrac{a}{b}$. Vì tất cả các điểm $P'$ đều là ảnh của nhau qua phép vị tự tâm $C$ nên tỷ số này độc lập với $P'$ và luôn bằng $\dfrac{a}{b}$.

Cũng theo cách như vậy, từ $A$ ta cũng dựng được tia hướng vào tam giác $ABC$ sao cho với mọi điểm $P'$ nằm trên tia này thì tỷ số hai khoảng cách từ $P'$ đến đường thẳng $AB$ và đường thẳng $CA$ luôn bằng $\dfrac{c}{b}$.

Hai tia nói trên cắt nhau tại một điểm $P$ nằm bên trong tam giác. Kí hiệu các khoảng cách như trên, ta có $\dfrac{a}{x} = \dfrac{b}{y}$ và $\dfrac{b}{y} = \dfrac{c}{z}$. Từ đó theo $5$ mệnh đề tương đương trên, $P$ là điểm phải dựng.

*Nhận xét (Như Hoàng):* Rất tiếc là không có bạn nào tham gia giải bài này.

## Bài tập đề nghị

*Bạn đọc hãy gửi lời giải về Tòa soạn TH&TT trước ngày 29.2.2024.*

**Bài toán 90.** *Tìm tất cả các giá trị của tham số thực $p$ để miền giá trị của hàm số*
$$f(x) = \frac{2(1 - p) + \cos x}{p - \sin^2 x}$$
*chứa đoạn $[1; 2]$.*

*Khánh Hữu (Hà Nội)*
