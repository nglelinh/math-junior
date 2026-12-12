---
layout: thtt_article
title: "Hướng dẫn giải Đề thi tuyển sinh vào lớp 10 Trường THPT chuyên Lam Sơn, Thanh Hóa năm học 2012 – 2013"
slug: "04-huong-dan-giai-de-thi-vao-lop-10-chuyen-lam-son-thanh-hoa-2012-2013"
section: "Tuyển sinh vào lớp 10"
author: "Phạm Ngọc Quang (Hà Nội) sưu tầm và giới thiệu"
issue: 426
month: "12"
year: 2012
magazine_pages: "7–8"
pages: "7–8"
lang: vi
permalink: /thtt/426/04-huong-dan-giai-de-thi-vao-lop-10-chuyen-lam-son-thanh-hoa-2012-2013/
---

*(Đề thi đã đăng trên TH&amp;TT số 425, tháng 11 năm 2012)*

**Câu 1.** Từ điều kiện bài ra ta có

$$a^2 = x^2 + \frac{1}{x^2} + 2; \qquad b^2 = y^2 + \frac{1}{y^2} + 2; \qquad c^2 = x^2 y^2 + \frac{1}{x^2 y^2} + 2.$$

$$abc = x^2 y^2 + \frac{1}{x^2 y^2} + 2 + x^2 + y^2 + \frac{1}{x^2} + \frac{1}{y^2} = c^2 + a^2 + b^2 - 4.$$

Vậy $A = a^2 + b^2 + c^2 - abc = 4$ không phụ thuộc vào $x, y$.

**Câu 2.** Biến đổi phương trình đã cho về dạng

$$(x^2 - 7x + 6)(x^2 - 5x + 6) = mx^2 \tag{1}$$

$$\Leftrightarrow \left(x + \frac{6}{x} - 7\right)\left(x + \frac{6}{x} - 5\right) = m \quad (\text{vì } x = 0 \text{ không phải là nghiệm}).$$

Đặt $t = x + \dfrac{6}{x}$, phương trình trở thành

$$t^2 - 12t + 35 - m = 0. \tag{2}$$

Giả sử (1) có 4 nghiệm khác $0$ là $x_1, x_2, x_3, x_4$ thì (2) phải có hai nghiệm $t_1, t_2$. Không mất tính tổng quát, giả sử $x_1, x_2$ là hai nghiệm của PT $x + \dfrac{6}{x} = t_1 \Leftrightarrow x^2 - t_1 x + 6 = 0$; còn $x_3, x_4$ là hai nghiệm của PT $x^2 - t_2 x + 6 = 0$.

Theo định lí Viète ta có $\begin{cases} x_1 + x_2 = t_1 \\ x_1 x_2 = x_3 x_4 = 6 \\ x_3 + x_4 = t_2 \\ t_1 + t_2 = 12. \end{cases}$

Khi đó

$$\frac{1}{x_1} + \frac{1}{x_2} + \frac{1}{x_3} + \frac{1}{x_4} = \frac{x_1 + x_2}{x_1 x_2} + \frac{x_3 + x_4}{x_3 x_4} = \frac{t_1 + t_2}{6} = 2,$$

không phụ thuộc vào $m$.

**Câu 3.** Giả sử tồn tại số nguyên dương $n$ sao cho $\dfrac{n(2n - 1)}{26}$ là số chính phương, suy ra $n(2n - 1) = 26k^2$ ($k \in \mathbb{N}^*$) $\Rightarrow n$ chẵn. Đặt $n = 2m$ ($m \in \mathbb{N}^*$). Suy ra $m(4m - 1) = 13k^2$. Xảy ra hai trường hợp:

- *Trường hợp 1:* $\begin{cases} m = 13q^2 \\ 4m - 1 = p^2 \end{cases}$ ($p, q \in \mathbb{N}$). Suy ra $p^2$ chia cho $4$ dư $3$, điều này mâu thuẫn vì bình phương của một số nguyên khi chia cho $4$ dư $0$ hoặc $1$.
- *Trường hợp 2:* $\begin{cases} m = q^2 \\ 4m - 1 = 13p^2 \end{cases}$ ($p, q \in \mathbb{N}$). Suy ra $p$ là số nguyên lẻ, do đó $p = 2a + 1$ ($a \in \mathbb{N}$), dẫn đến $2(m - 13a^2 - 13a) = 7$, điều này mâu thuẫn vì vế trái chẵn còn vế phải lẻ.

Vậy không tồn tại số nguyên dương $n$ sao cho $\dfrac{n(2n - 1)}{26}$ là số chính phương.

**Câu 4.**

1) (h. 1)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/426/figures/fig-04-hinh-1.svg' | relative_url }}" alt="Hình 1 — Câu 4.1 Đề thi vào lớp 10 chuyên Lam Sơn">
  <figcaption>Hình 1</figcaption>
</figure>

a) Ta có $AH \perp BC$ và $I, K$ là tâm đường tròn nội tiếp các tam giác $ABH, ACH$, suy ra $\widehat{BHI} = \widehat{AHK} = 45^\circ$, $\widehat{IBH} = \widehat{KAH}$ (vì $\widehat{ABH} = \widehat{CAH}$). Do đó $\triangle BIH \sim \triangle AKH$ (g.g) nên

$$\frac{IH}{KH} = \frac{BH}{AH}. \tag{1}$$

b) Ta có $\widehat{IHK} = \widehat{BHA} = 90^\circ$, từ (1) suy ra $\triangle IHK \sim \triangle BHA$, nên $\widehat{HIK} = \widehat{HBA}$. Do đó tứ giác $BHIM$ nội tiếp, suy ra $\widehat{AMI} = \widehat{IHB} = 45^\circ$, nên tam giác $AMN$ vuông cân tại $A$, do đó $AM = AN$.

2) (h. 2)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/426/figures/fig-04-hinh-2.svg' | relative_url }}" alt="Hình 2 — Câu 4.2 Đề thi vào lớp 10 chuyên Lam Sơn">
  <figcaption>Hình 2</figcaption>
</figure>

Từ giả thiết suy ra $\widehat{AEC} = \widehat{DEM} = 180^\circ - \widehat{ABC} = \widehat{BAC} + \widehat{BCA} > \widehat{BAC}$.

Trên nửa mặt phẳng bờ $AM$ chứa điểm $C$, kẻ tia $Ex$ cắt $AC$ tại $I$ sao cho $\widehat{xEC} = \widehat{BAC}$. Vì $\widehat{AEC} > \widehat{BAC} = \widehat{xEC}$ nên điểm $I$ thuộc đoạn $AC$ ($I \ne A, I \ne C$).

Từ các tứ giác $BMED, ADEI$ nội tiếp suy ra

$$\begin{cases} CM \cdot CB = CE \cdot CD \\ CE \cdot CD = CI \cdot CA \end{cases} \Rightarrow \frac{BC^2}{2} = CI \cdot CA \Rightarrow BC^2 < 2CA^2 \Rightarrow BC < AC\sqrt{2}.$$

**Câu 5.** Đặt $a = x - 1$, $b = y - 1$. Theo giả thiết ta có $a > 0, b > 0$ và $a + b \le 2$.

Ta có $a + 1 \ge 2\sqrt{a} \Rightarrow (a + 1)^4 \ge 16a^2$, tương tự $(b + 1)^4 \ge 16b^2$. Suy ra

$$P = \frac{(a + 1)^4}{b^3} + \frac{(b + 1)^4}{a^3} \ge \frac{16a^2}{b^3} + \frac{16b^2}{a^3} \ge 2\sqrt{\frac{16a^2}{b^3} \cdot \frac{16b^2}{a^3}} = 32\sqrt{\frac{1}{ab}}.$$

Ta có $2 \ge a + b \ge 2\sqrt{ab} \Rightarrow ab \le 1$, suy ra $P \ge 32$.

Với $a = b = 1 \Leftrightarrow x = y = 2$ thì $P = 32$. Vậy giá trị nhỏ nhất của $P$ bằng $32$, đạt được khi và chỉ khi $x = y = 2$.
