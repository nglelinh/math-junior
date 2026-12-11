---
layout: thtt_article
title: "Lời giải Đề thi vào lớp 10 chuyên Toán, trường THPT chuyên Lam Sơn, Thanh Hóa, năm học 2008 – 2009"
slug: "03-loi-giai-de-thi-vao-lop-10-chuyen-lam-son-thanh-hoa-2008-2009"
section: "Đề thi & Lời giải"
author: "Phạm Ngọc Quang (Sở GD & ĐT Thanh Hóa) giới thiệu"
issue: 386
month: "08"
year: 2009
magazine_pages: "4–5"
pages: "4–5"
lang: vi
permalink: /thtt/386/03-loi-giai-de-thi-vao-lop-10-chuyen-lam-son-thanh-hoa-2008-2009/
---

*(Đề thi đã đăng trên THTT số 385, tháng 7 năm 2009)*

**Câu 1.** Quy đồng mẫu số rồi rút gọn ta được

$$M = -\frac{1}{a} \quad \left(a \ge \frac{1}{2},\; a \neq 1\right).$$

Mặt khác, theo giả thiết ta có

$$\frac{7}{x + z} = \frac{a}{x + y} = \frac{7 - a}{z - y} = \frac{7 + a}{2x + y + z}.$$

Suy ra

$$\frac{49}{(x + z)^2} = \frac{7}{x + z}\cdot\frac{7}{x + z} = \frac{7 - a}{z - y}\cdot\frac{7 + a}{2x + y + z} = \frac{49 - a^2}{(z - y)(2x + y + z)} = \frac{13}{(z - y)(2x + y + z)}.$$

Do đó $49 - a^2 = 13 \Leftrightarrow a^2 = 36$. Kết hợp với điều kiện ban đầu ta được $a = 6$. Do đó $M = -\dfrac{1}{6}$.

**Câu 2.** Giả sử ngược lại, trong ba số $a, b, c$ có một số không dương. Không giảm tính tổng quát, giả sử $a \le 0$. Do $abc > 0$ nên $a < 0$ và $bc < 0$.

Có hai trường hợp: hoặc $a < 0, b < 0, c > 0$; hoặc $a < 0, b > 0, c < 0$.

Xét $a < 0, b < 0, c > 0$ (trường hợp $a < 0, b > 0, c < 0$ hoàn toàn tương tự).

Ta có $a + b < 0$; $c > -(a + b) > 0$. Do đó $c(a + b) < -(a + b)^2$ hay $ca + cb < -(a + b)^2$. Suy ra

$$ab + bc + ca < -\left[\left(a + \frac{b}{2}\right)^2 + \frac{3}{4}b^2\right] < 0,$$

mâu thuẫn với giả thiết. Vậy cả ba số $a, b, c$ đều dương.

**Câu 3.** Trên tia đối của tia $BA$ lấy điểm $E$ sao cho $BE = DN$ (Hình 1).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/386/figures/03-hinh-1.svg' | relative_url }}" alt="Hình 1 — Câu 3 đề thi chuyên Lam Sơn 2008–2009">
  <figcaption>Hình 1</figcaption>
</figure>

Ta có $\triangle NDC = \triangle EBC$ (c.g.c), suy ra $CN = CE$ và $\widehat{NCE} = 90^\circ$.

Chu vi $\triangle AMN$ bằng $AN + AM + MN = 2 = AD + AB = AM + MB + AN + ND$, suy ra $MN = MB + ND = MB + BE = ME$. Do đó $\triangle CMN = \triangle CME$ (c.c.c). Vậy $\widehat{MCN} = \widehat{MCE} = 45^\circ$.

**Câu 4.** Vì $AD \cdot BE = a^2 = AB^2$ nên $\dfrac{BE}{AB} = \dfrac{AB}{AD}$. Lại có $\widehat{BAD} = \widehat{EBA} = 60^\circ$ nên $\triangle BAD \backsim \triangle EBA$. Suy ra $\widehat{AEB} = \widehat{DBA}$. Do $\widehat{DBA} + \widehat{DBC} = \widehat{AEB} + \widehat{CAE} = 60^\circ$ nên $\widehat{DBC} = \widehat{CAE}$, suy ra tứ giác $ABCM$ nội tiếp được trong đường tròn.

Dựng tam giác đều $MBF$ (Hình 2).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/386/figures/03-hinh-2.svg' | relative_url }}" alt="Hình 2 — Câu 4 đề thi chuyên Lam Sơn 2008–2009">
  <figcaption>Hình 2</figcaption>
</figure>

Ta có $\widehat{ABM} + \widehat{MBC} = 60^\circ = \widehat{MBC} + \widehat{CBF} \Rightarrow \widehat{ABM} = \widehat{CBF}$. Từ đó $\triangle ABM = \triangle CBF$ (c.g.c), suy ra $MA = CF$. Vậy $MA + MC = CF + MC = MF = MB$.

**Câu 5.** Giả sử thương của phép chia $x^2 + y^2 + 6$ cho $xy$ là $m$ ($m$ nguyên dương), suy ra

$$x^2 + y^2 + 6 = mxy \quad \text{hay} \quad x^2 - mxy + y^2 + 6 = 0. \qquad (1)$$

Trong tất cả các cặp số nguyên dương $(x;\, y)$ thỏa mãn $(1)$, giả sử $(x_0;\, y_0)$ là cặp có $x_0 + y_0$ bé nhất. Không giảm tính tổng quát giả sử $x_0 \le y_0$. Xét phương trình

$$y^2 - mx_0 y + x_0^2 + 6 = 0. \qquad (2)$$

Rõ ràng $y_0$ là một nghiệm của PT $(2)$. Gọi $y_1$ là nghiệm còn lại của PT $(2)$. Theo định lí Viète ta có

$$y_0 + y_1 = mx_0; \qquad y_0 y_1 = x_0^2 + 6. \qquad (3)$$

Do $(x_0;\, y_0)$ và $(x_0;\, y_1)$ đều thỏa mãn PT $(1)$ mà $x_0 + y_0$ bé nhất nên $0 < x_0 \le y_0 \le y_1$.
- Nếu $x_0 = y_0$ thì từ $(1)$ ta có $m = 2 + \dfrac{6}{x_0^2}$ nguyên dương. Suy ra $x_0 = 1$; $m = 8$.
- Nếu $y_0 = y_1$ thì từ $(3)$ ta có $(y_0 - x_0)(y_0 + x_0) = 6$. Điều này không xảy ra vì $(y_0 - x_0)$ và $(y_0 + x_0)$ cùng tính chẵn lẻ.
- Nếu $x_0 < y_0 < y_1$ thì $y_0 \ge x_0 + 1$ và $y_1 \ge x_0 + 2$. Từ $(3)$ suy ra $x_0^2 + 6 \ge (x_0 + 1)(x_0 + 2) \Leftrightarrow 4 \ge 3x_0$. Suy ra $x_0 = 1$. Do đó $y_0 y_1 = 7$ nên $y_0 = 1$ và $y_1 = 7$ (mâu thuẫn với giả thiết $x_0 < y_0 < y_1$).

Vậy thương của phép chia $x^2 + y^2 + 6$ cho $xy$ là $8$.
