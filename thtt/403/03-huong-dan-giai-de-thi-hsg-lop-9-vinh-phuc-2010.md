---
layout: thtt_article
title: "Hướng dẫn giải Đề thi chọn học sinh giỏi lớp 9 tỉnh Vĩnh Phúc – năm 2010"
slug: "03-huong-dan-giai-de-thi-hsg-lop-9-vinh-phuc-2010"
section: "Kì thi học sinh giỏi"
author: "Tạ Minh Hiếu (GV Trường THCS Yên Lạc, Vĩnh Phúc) giới thiệu"
issue: 403
month: "01"
year: 2011
magazine_pages: "3"
pages: "3"
lang: vi
permalink: /thtt/403/03-huong-dan-giai-de-thi-hsg-lop-9-vinh-phuc-2010/
---

*(Đề thi đã đăng trên THTT số 402, tháng 12 năm 2010)*

**Câu 1.** Viết lại PT thứ hai của hệ về dạng

$$y^2 - (4x + 8)y + (16 + 16x - 5x^2) = 0.$$

Coi đây là PT bậc hai ẩn $y$, $x$ là tham số. Có $\Delta' = 9x^2$. Từ đó, tìm được $y = 4 - x$ và $y = 5x + 4$.

*ĐS.* $(x; y) \in \{(0; 4); (-2; 6); (-2; -6); (-5; 9); (19; 99)\}$.

---

**Câu 2.** Gọi $a$ là số lẻ lớn nhất mà $a^2 \le n$. Khi ấy $n < (a + 2)^2$. Nếu $a \ge 7$ thì $a - 4$, $a - 2$, $a$ là các ước lẻ của $n$ nên $n \;\vdots\; a(a - 2)(a - 4)$. Suy ra

$$a(a - 2)(a - 4) \le n < (a + 2)^2 \Rightarrow a^3 - 7a^2 + 4a - 4 < 0 \Rightarrow a^2(a - 7) + 4(a - 1) < 0,$$

vô lí (vì $a \ge 7$). Do đó $a = 1$ hoặc $a = 3$ hoặc $a = 5$.

- Nếu $a = 1$ thì $1^2 \le n < 3^2$.
- Nếu $a = 3$ thì $3^2 \le n < 5^2$ và $n \;\vdots\; 3$.
- Nếu $a = 5$ thì $5^2 \le n < 7^2$ và $n \;\vdots\; 3$, $n \;\vdots\; 5$.

*ĐS.* $n \in \{1; 2; 3; 4; 5; 6; 7; 8; 9; 12; 15; 18; 21; 24; 30; 45\}$.

---

**Câu 3.**

1) Do các tứ giác $AMBC$ và $BFEC$ nội tiếp nên $GF \cdot GE = GM \cdot GA \; (= GB \cdot GC)$, do đó tứ giác $AMFE$ nội tiếp.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/403/figures/03-cau-3.svg' | relative_url }}" alt="Hình vẽ Câu 3 đề thi HSG lớp 9 tỉnh Vĩnh Phúc 2010">
  <figcaption>Hình vẽ Câu 3</figcaption>
</figure>

2) Từ các tứ giác $AEMF$ và $AEHF$ nội tiếp suy ra điểm $M$ nằm trên đường tròn đường kính $AH$, do đó $HM \perp MA$. Tia $MH$ cắt lại đường tròn $(O)$ tại $K$, do $\widehat{AMK} = 90^\circ$ nên $AK$ là đường kính của $(O)$. Suy ra $KC \perp CA$, $KB \perp BA$. Dẫn đến $KC \parallel BH$, $KB \parallel CH$, do đó $BHCK$ là hình bình hành. Suy ra $KH$ đi qua điểm $N$. Khi đó ba điểm $M, H, N$ thẳng hàng. Trong tam giác $GAN$ có hai đường cao $AD$, $NM$ cắt nhau tại $H$, nên $H$ là trực tâm. Suy ra $GH \perp AN$ (đpcm).

---

**Câu 4.** Dễ thấy $(a + b)(b + c)(c + a) = c^2(a + b) + a^2(b + c) + b^2(c + a) + 2abc$.

Áp dụng BĐT Cauchy – Bunyakovsky – Schwarz, ta có

$$\bigl(c^2(a + b) + a^2(b + c) + b^2(c + a) + 2abc\bigr) \left(\frac{1}{a + b} + \frac{1}{b + c} + \frac{1}{c + a} + \frac{1}{2\sqrt[3]{abc}}\right)$$

$$\ge \left(c\sqrt{a + b} \cdot \frac{1}{\sqrt{a + b}} + a\sqrt{b + c} \cdot \frac{1}{\sqrt{b + c}} + b\sqrt{c + a} \cdot \frac{1}{\sqrt{c + a}} + \sqrt{2abc} \cdot \sqrt{\frac{1}{2\sqrt[3]{abc}}}\right)^2$$

$$= \left(c + a + b + \sqrt[3]{abc}\right)^2.$$

Suy ra đpcm. Đẳng thức xảy ra khi và chỉ khi $a = b = c$.

---

**Câu 5.** Trên mỗi hình vuông con, kích thước $2 \times 2$ chỉ có không quá $1$ số chia hết cho $2$ và có không quá $1$ số chia hết cho $3$.

Chia bảng thành $25$ hình vuông kích thước $2 \times 2$, có nhiều nhất $25$ số chia hết cho $2$ và có nhiều nhất $25$ số chia hết cho $3$. Do đó, có ít nhất $100 - 25 \cdot 2 = 50$ số nguyên tố cùng nhau với $2$ và $3$. Vì vậy chúng phải là một trong các số $1, 5, 7$. Từ đó, theo nguyên lí Dirichlet, có một số xuất hiện ít nhất $17$ lần.
