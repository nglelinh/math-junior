---
layout: thtt_article
title: "Đại số hóa lượng giác"
slug: "06-dai-so-hoa-luong-giac"
section: "Phương pháp giải toán"
author: "Huỳnh Lâm Linh (SV lớp Toán 1A, ĐHSP TP. Hồ Chí Minh)"
issue: 364
month: "10"
year: 2007
magazine_pages: "12–13, 2"
pages: "12–13, 2"
lang: vi
permalink: /thtt/364/06-dai-so-hoa-luong-giac/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/364/photos/banner-ppgt.webp' | relative_url }}" alt="Chuyên mục Phương pháp giải toán">
</figure>

Trong tam giác $ABC$ ($BC = a, AC = b, AB = c$; nửa chu vi $p$, bán kính nội tiếp $r$, ngoại tiếp $R$), đặt $x = \sin\dfrac{A}{2}$, $y = \sin\dfrac{B}{2}$, $z = \sin\dfrac{C}{2}$. Ta có ba hệ thức cơ bản:

1. $x^2 + y^2 + z^2 + 2xyz = 1$.
2. $\sqrt{(1 - x^2)(1 - y^2)} = z + xy$ và các hệ thức tương tự.
3. $\sqrt{2(1 - x)(1 - y)(1 - z)} = x + y + z - 1$.

### Bài toán 1 (Bất đẳng thức Emmirich)

*Cho tam giác $ABC$ không nhọn. Chứng minh rằng $R \ge (\sqrt{2} + 1)r$.*

**Lời giải.** Dùng $\dfrac{r}{R} = 4\sin\dfrac{A}{2}\sin\dfrac{B}{2}\sin\dfrac{C}{2} = 4xyz$, ta cần chứng minh $xyz \le \dfrac{\sqrt{2} - 1}{4}$.

Ta có $1 - x^2 = y^2 + z^2 + 2xyz \ge 2yz(1 + x) \Rightarrow 1 - x \ge 2yz$ (*). Giả sử $A \ge 90^\circ \Rightarrow x \ge \dfrac{1}{\sqrt{2}} > y$. Khi đó:

$$xyz \le \frac{x(1 - x)}{2} = \frac{1}{2}\left(x - \frac{\sqrt{2}}{2}\right)\left(\frac{2 - \sqrt{2}}{2} - x\right) + \frac{\sqrt{2} - 1}{4} \le \frac{\sqrt{2} - 1}{4}. \quad \square$$

### Bài toán 2 (Jack Garfulkel)

*Cho $\triangle ABC$ thỏa mãn $A \le \dfrac{\pi}{3} \le B \le C$. Chứng minh $h_a + h_b + h_c \ge 7r + R$.*

**Lời giải.** Trước hết chứng minh $\sqrt{3}(1 + 4xyz) \le 4\sqrt{(1 - x^2)(1 - y^2)(1 - z^2)}$ (1). Theo hệ thức 2, (1) tương đương với $3(1 + 4xyz)^2 \le 16(x + yz)(y + zx)(z + xy) \Leftrightarrow 64\left(x^2 - \dfrac{1}{4}\right)\left(y^2 - \dfrac{1}{4}\right)\left(z^2 - \dfrac{1}{4}\right) \le 0$, đúng vì $A \le \dfrac{\pi}{3} \le B \le C$. Khi đó:

$$\frac{h_a + h_b + h_c}{R} = 8\big(xy(z + xy) + yz(x + yz) + zx(y + zx)\big) = 8\big((1 - x^2)(1 - y^2)(1 - z^2) + (xyz)^2 + xyz\big)$$

$$\ge 8\left(\frac{3}{16}(1 + 4xyz)^2 + (xyz)^2 + xyz\right) = 28xyz + 1 + 2\left(4xyz - \frac{1}{2}\right)^2 \ge 28xyz + 1 = \frac{7r + R}{R}. \quad \square$$

### Bài toán 3 (Bất đẳng thức Walker)

*Cho tam giác $ABC$ nhọn. Chứng minh $p^2 \ge 2R^2 + 8Rr + 3r^2$.*

**Lời giải.** Dùng $2(ab + ac + bc) = a^2 + b^2 + c^2 + 4r(r + 4R)$ và $\cos A + \cos B + \cos C = 1 + \dfrac{r}{R}$, quy về $(\cos A + \cos B + \cos C)^2 \le \sin^2 A + \sin^2 B + \sin^2 C$. Đặt $\dfrac{A'}{2} = \dfrac{\pi}{2} - A$, tương tự $B', C'$, và đặt $x', y', z'$ ứng với $\triangle A'B'C'$, bất đẳng thức trở thành:

$$1 + 4x'y'z' \ge 2(x'y' + y'z' + z'x') \qquad (2)$$

Trong ba số $x', y', z'$ có hai số cùng $\ge \dfrac{1}{2}$ hoặc cùng $\le \dfrac{1}{2}$, giả sử $y', z'$, suy ra $x'(2y' - 1)(2z' - 1) \ge 0$. Cộng với $1 - x' - 2y'z' \ge 0$ (theo (*)) thu được (2). $\square$

### Bài toán 4 (Jack Garfulkel)

*Cho $\triangle ABC$. Chứng minh $\cos\dfrac{A - B}{2} + \cos\dfrac{B - C}{2} + \cos\dfrac{C - A}{2} \ge \dfrac{2}{\sqrt{3}}(\sin A + \sin B + \sin C)$.*

**Lời giải.** Theo hệ thức 2, bất đẳng thức tương đương $\sqrt{3}(2xy + 2yz + 2zx + x + y + z) \ge 8\sqrt{(1 - x^2)(1 - y^2)(1 - z^2)}$. Từ (2) có $2(xy + yz + zx) \ge 2(x + y + z)^2 - 3$, dẫn tới chỉ cần chứng minh $\sqrt{3}(2x + 2y + 2z + 3) \ge 4\sqrt{2(1 + x)(1 + y)(1 + z)}$ (3).

Từ (*) suy ra $x + y + z \ge 1 + 4xyz$, và do $xyz \le \dfrac{1}{8}$ nên $4(x + y + z) \ge 1 + 40xyz$. Lại có $12(x + y + z)^2 - 32(xy + yz + zx) \ge 4(x^2 + y^2 + z^2) = 4 - 8xyz$. Do đó:

$$3(2x + 2y + 2z + 3)^2 = 12(x + y + z)^2 + 36(x + y + z) + 27 \ge 32(xy + yz + zx) + 4 - 8xyz + 32(x + y + z) + 1 + 40xyz + 27 = 32(1 + x)(1 + y)(1 + z). \quad \square$$

### Bài toán 5 (Jack Garfulkel)

*Cho $\triangle ABC$. Chứng minh $\tan^2\dfrac{A}{2} + \tan^2\dfrac{B}{2} + \tan^2\dfrac{C}{2} + 8\sin\dfrac{A}{2}\sin\dfrac{B}{2}\sin\dfrac{C}{2} \ge 2$.*

**Lời giải.** Quy về $\dfrac{1}{1 - x^2} + \dfrac{1}{1 - y^2} + \dfrac{1}{1 - z^2} \ge 5 - 8xyz \Leftrightarrow \dfrac{(1 + xyz)^2}{(1 - x^2)(1 - y^2)(1 - z^2)} \ge 4(1 - 2xyz)$ (6). Khai triển $4(1 - x^2)(1 - y^2)(1 - z^2) = 1 + 4xyz - x^4 - y^4 - z^4 + 2(x^2 y^2 + y^2 z^2 + z^2 x^2)$, biến đổi (6) tương đương với:

$$9(xyz)^2 \ge (x^2 + y^2 + z^2)\big(2(x^2 y^2 + y^2 z^2 + z^2 x^2) - x^4 - y^4 - z^4\big) \qquad (7)$$

Đặt $a = \dfrac{x^2}{x^2 + y^2 + z^2}$, $b = \dfrac{y^2}{x^2 + y^2 + z^2}$, $c = \dfrac{z^2}{x^2 + y^2 + z^2}$ ($a + b + c = 1$), (7) trở thành $ab + bc + ca - \dfrac{9}{4}abc \le \dfrac{1}{4}$ (8). Bất đẳng thức (8) suy trực tiếp từ $(b + c - a)(c + a - b)(a + b - c) \le abc \Leftrightarrow (1 - 2a)(1 - 2b)(1 - 2c) \le abc$. $\square$

### Bài tập tự luyện

- **Bài tập 6 (Jack Garfulkel).** Cho $\triangle ABC$ nhọn. Chứng minh:
  a) $\sin\dfrac{A}{2} + \sin\dfrac{B}{2} + \sin\dfrac{C}{2} \ge \dfrac{4}{3}\left(1 + \sin\dfrac{A}{2}\sin\dfrac{B}{2}\sin\dfrac{C}{2}\right)$;
  b) $\cos\dfrac{A}{2} + \cos\dfrac{B}{2} + \cos\dfrac{C}{2} \ge \dfrac{4}{\sqrt{3}}\left(1 + \sin\dfrac{A}{2}\sin\dfrac{B}{2}\sin\dfrac{C}{2}\right)$.
- **Bài tập 7 (TST USA 2003).** Cho $\triangle ABC$. Chứng minh $\sin\dfrac{3A}{2} + \sin\dfrac{3B}{2} + \sin\dfrac{3C}{2} \le \cos\dfrac{A - B}{2} + \cos\dfrac{B - C}{2} + \cos\dfrac{C - A}{2}$.
- **Bài tập 8.** Cho $\triangle ABC$ không nhọn. Chứng minh $\dfrac{a + b + c}{8} \le (\sqrt{2} + 1)R$.
