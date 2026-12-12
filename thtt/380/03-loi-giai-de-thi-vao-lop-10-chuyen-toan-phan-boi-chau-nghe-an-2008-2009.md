---
layout: thtt_article
title: "Lời giải đề thi vào lớp 10 chuyên Toán trường THPT chuyên Phan Bội Châu, Nghệ An năm học 2008 – 2009"
slug: "03-loi-giai-de-thi-vao-lop-10-chuyen-toan-phan-boi-chau-nghe-an-2008-2009"
section: "Lời giải đề thi"
author: "Thái Việt Thảo (Sở GD&ĐT Nghệ An) giới thiệu"
issue: 380
month: "02"
year: 2009
magazine_pages: "4–5"
pages: "4–5"
lang: vi
permalink: /thtt/380/03-loi-giai-de-thi-vao-lop-10-chuyen-toan-phan-boi-chau-nghe-an-2008-2009/
---

*(Đề thi đã đăng trên THTT số 378, tháng 12 năm 2008)*

### Câu 1

Điều kiện $1 \le x, y \le 9$ với $x, y \in \mathbb{Z}$. Từ giả thiết $\overline{xxyy} = \overline{xx}^2 + \overline{yy}^2$ ta có:

$$11(100x + y) = 11^2(x^2 + y^2) \Leftrightarrow 99x + x + y = 11(x^2 + y^2) \Rightarrow (x + y) \vdots 11.$$

*(Lưu ý: $\overline{xxyy} = 1100x + 11y = 11(99x + x + y)$.)* Vì $2 \le x + y \le 18$ nên $x + y = 11$. Các cặp $(x; y)$ khả dĩ là $(2; 9), (9; 2), (3; 8), (8; 3), (4; 7), (7; 4), (5; 6), (6; 5)$. Thử trực tiếp thấy duy nhất $(x; y) = (8; 3)$ thỏa mãn. Vậy số cần tìm là **$83$**.

### Câu 2

Điều kiện $x \ge -1$. Phương trình tương đương với $10\sqrt{x + 1}\sqrt{x^2 - x + 1} = 3(x^2 + 2)$ $(*)$.

Đặt $u = \sqrt{x + 1} \ge 0$, $v = \sqrt{x^2 - x + 1} > 0$, ta có $u^2 + v^2 = x^2 + 2$ nên $(*)$ trở thành:

$$10uv = 3(u^2 + v^2) \Leftrightarrow (3u - v)(u - 3v) = 0 \Leftrightarrow u = 3v \text{ hoặc } 3u = v.$$

- Với $u = 3v$: $\sqrt{x + 1} = 3\sqrt{x^2 - x + 1} \Leftrightarrow 9x^2 - 10x + 8 = 0$ (vô nghiệm).
- Với $3u = v$: $3\sqrt{x + 1} = \sqrt{x^2 - x + 1} \Leftrightarrow x^2 - 10x - 8 = 0 \Leftrightarrow x = 5 \pm \sqrt{33}$ (cả hai đều thỏa mãn $x \ge -1$).

Vậy phương trình có hai nghiệm $x = 5 - \sqrt{33}$ và $x = 5 + \sqrt{33}$.

### Câu 3

Vì phương trình $f(x) = x$ vô nghiệm nên hàm liên tục $f(x) - x$ không đổi dấu trên $\mathbb{R}$, tức $f(x) > x$ với mọi $x \in \mathbb{R}$, hoặc $f(x) < x$ với mọi $x \in \mathbb{R}$.

- Nếu $f(x) > x$ với mọi $x \in \mathbb{R}$ thì $a[f(x)]^2 + bf(x) + c = f\bigl(f(x)\bigr) > f(x) > x$ với mọi $x \in \mathbb{R}$.
- Nếu $f(x) < x$ với mọi $x \in \mathbb{R}$ thì $a[f(x)]^2 + bf(x) + c = f\bigl(f(x)\bigr) < f(x) < x$ với mọi $x \in \mathbb{R}$.

Vậy phương trình $a[f(x)]^2 + bf(x) + c = x$ vô nghiệm.

### Câu 4

Từ $xy + yz + zx = xyz \Leftrightarrow \dfrac{1}{x} + \dfrac{1}{y} + \dfrac{1}{z} = 1$. Đặt $a = \dfrac{1}{x}, b = \dfrac{1}{y}, c = \dfrac{1}{z}$ ($a, b, c > 0$ và $a + b + c = 1$). Bất đẳng thức cần chứng minh trở thành:

$$\frac{a^2}{b} + \frac{b^2}{c} + \frac{c^2}{a} \ge 3(a^2 + b^2 + c^2). \qquad (2)$$

Nhờ $a + b + c = 1$, ta biến đổi $(2)$ tương đương với:

$$\left(\frac{a^2}{b} - 2a + b\right) + \left(\frac{b^2}{c} - 2b + c\right) + \left(\frac{c^2}{a} - 2c + a\right) \ge 3(a^2 + b^2 + c^2) - (a + b + c)^2$$

$$\Leftrightarrow \frac{(a - b)^2}{b} + \frac{(b - c)^2}{c} + \frac{(c - a)^2}{a} \ge (a - b)^2 + (b - c)^2 + (c - a)^2$$

$$\Leftrightarrow \frac{a + c}{b}(a - b)^2 + \frac{b + a}{c}(b - c)^2 + \frac{c + b}{a}(c - a)^2 \ge 0.$$

Bất đẳng thức cuối hiển nhiên đúng vì $a, b, c > 0$. Đẳng thức xảy ra khi và chỉ khi $a = b = c = \dfrac{1}{3}$, hay $x = y = z = 3$.

### Câu 5

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/380/figures/03-hinh-1.svg' | relative_url }}" alt="Hình 1 — Đường tròn (O) tiếp xúc AB, AC tại E, F và tiếp tuyến MN tại H">
  <figcaption>Hình 1</figcaption>
</figure>

**a)** Theo tính chất hai tiếp tuyến cắt nhau, $\widehat{MON} = \dfrac{1}{2}\widehat{EOF}$ và $\widehat{OEA} = \widehat{OFA} = 90^\circ \Rightarrow \widehat{BAC} + \widehat{EOF} = 180^\circ$. Do đó

$$\widehat{MON} = \frac{180^\circ - \widehat{BAC}}{2} = \widehat{ABC} = \widehat{ACB}.$$

Suy ra $\widehat{MOB} = 180^\circ - \widehat{BMO} - \widehat{ABC} = 180^\circ - \widehat{OMN} - \widehat{MON} = \widehat{ONM} = \widehat{ONC}$, dẫn tới $\triangle MOB \backsim \triangle ONC$ (g.g).

**b)** Từ $\triangle MOB \backsim \triangle ONC$ suy ra $\dfrac{MB}{OC} = \dfrac{OB}{NC}$, nên $BM \cdot CN = OB \cdot OC = \dfrac{BC^2}{4}$ (không đổi).

**c)** Vì $S_{AMN} = S_{ABC} - S_{BMNC}$ nên $S_{AMN}$ lớn nhất khi và chỉ khi $S_{BMNC}$ nhỏ nhất. Ta có:

$$S_{BMNC} = S_{BOM} + S_{MON} + S_{NOC} = \frac{1}{2}R(BM + MN + CN)$$

$$= \frac{1}{2}R(BM + CN + BM - BE + CN - CF) = R(BM + CN - BE) \quad (\text{do } BE = CF)$$

$$\ge R\bigl(2\sqrt{BM \cdot CN} - BE\bigr) = R(BC - BE).$$

Vậy $S_{BMNC}$ nhỏ nhất bằng $R(BC - BE)$ (và $S_{AMN}$ đạt cực đại tương ứng) khi $BM = CN$, tức $H$ là điểm chính giữa cung nhỏ $EF$.

### Câu 6

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/380/figures/03-hinh-2.svg' | relative_url }}" alt="Hình 2 — Lưới 16 hình vuông đơn vị và hình vuông MNPQ chứa ba điểm A, B, C">
  <figcaption>Hình 2</figcaption>
</figure>

Chia hình vuông cạnh $4$ thành $16$ hình vuông đơn vị cạnh $1$ (Hình 2). Vì $33 > 16 \cdot 2$ nên theo nguyên lí Dirichlet tồn tại ít nhất $3$ điểm $A, B, C$ nằm trong hoặc trên cạnh của một hình vuông đơn vị $MNPQ$.

Do đường chéo $MP = \sqrt{2}$, với mọi điểm $E$ thuộc hình vuông $MNPQ$ ta đều có $AE \le MP = \sqrt{2}$, nên hình tròn $(A; \sqrt{2})$ phủ trọn hình vuông $MNPQ$. Tương tự hai hình tròn $(B; \sqrt{2})$ và $(C; \sqrt{2})$ cũng chứa toàn bộ hình vuông $MNPQ$. Vậy cả ba điểm $A, B, C$ cùng nằm trong phần chung của ba hình tròn $(A; \sqrt{2})$, $(B; \sqrt{2})$ và $(C; \sqrt{2})$.
