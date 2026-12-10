---
layout: thtt_article
title: "Hướng dẫn giải Đề thi chọn học sinh giỏi môn Toán lớp 9 tỉnh Vĩnh Phúc, năm học 2015–2016"
slug: "02-huong-dan-giai-de-thi-hsg-lop-9-vinh-phuc-2015-2016"
section: "Hướng dẫn giải đề thi"
author: "Trần Mạnh Cường (GV THCS Kim Xá, Vĩnh Tường, Vĩnh Phúc) giới thiệu"
issue: 475
month: 1
year: 2017
magazine_pages: "5–6"
lang: vi
permalink: /thtt/475/02-huong-dan-giai-de-thi-hsg-lop-9-vinh-phuc-2015-2016/
---

*(Đề thi đăng trên TH&TT số 474, tháng 12 năm 2016)*

**Câu 1.**
a) ĐK: $x \ge 0$ và $x \ne 4$. Ta rút gọn được:
$$A = \frac{2}{(2 - \sqrt{x})(\sqrt{x} + 3)}.$$

b) Nếu $x \in \mathbb{N}$ mà $x$ không phải số chính phương thì $(2 - \sqrt{x})(\sqrt{x} + 3) = (6 - x) - \sqrt{x}$ là số vô tỉ $\implies A \notin \mathbb{Z}$. Do đó để $A \in \mathbb{Z}$ thì $x$ là số chính phương. Khi đó $(2 - \sqrt{x})(\sqrt{x} + 3) \in \mathbb{Z}$ nên
$$A \in \mathbb{Z} \iff (2 - \sqrt{x})(\sqrt{x} + 3) \in \text{Ư}(2) = \{\pm 1; \pm 2\} \iff x \in \varnothing.$$
Vậy không tồn tại $x$ nguyên để $A$ nguyên.

---

**Câu 2.**
a) PT đã cho tương đương với
$$(x^2 + 7x + 6)(x^2 - 5x + 6) = 45x^2.$$
Nhận thấy $x = 0$ không là nghiệm của PT nên PT trên tương đương với:
$$\left(x + \frac{6}{x} - 5\right)\left(x + \frac{6}{x} + 7\right) = 45.$$
Đặt $t = x + \frac{6}{x} + 1$, ta được: $t^2 - 81 = 0 \iff t = \pm 9$.

PT có $4$ nghiệm: $x = 4 \pm \sqrt{10}$; $x = -5 \pm \sqrt{19}$.

b) $x(x^2 + x + 1) = 4^y - 1 \iff (x + 1)(x^2 + 1) = 4^y$. Do $x, y \in \mathbb{Z} \implies x, y \ge 0$.
- Nếu $x = 0 \implies y = 0 \implies (0; 0)$ là nghiệm của PT.
- Nếu $x > 0 \implies y > 0 \implies x + 1$ chẵn, đặt $x = 2k + 1$, $k \ge 0$. Khi đó $(k + 1)(2k^2 + 2k + 1) = 4^{y - 1}$. Do $2k^2 + 2k + 1$ là số lẻ $\implies k = 0 \implies x = 1 \implies y = 1$. Suy ra $(1; 1)$ là nghiệm của PT.

PT đã cho có nghiệm $(x; y) = (0; 0)$; $(x; y) = (1; 1)$.

---

**Câu 3.** Do $3x + 2y = 1$ suy ra $x, y$ trái dấu.
$$3x + 2y = 1 \iff y = -x + \frac{1 - x}{2} \implies \frac{1 - x}{2} = t \in \mathbb{Z} \implies x = 1 - 2t; \; y = 3t - 1.$$
Khi đó $H = t^2 - 3t + |t| - 1$.
- Nếu $t \ge 0 \implies H = (t - 1)^2 - 2 \ge -2$, đẳng thức xảy ra khi $t = 1$.
- Nếu $t < 0 \implies H = t^2 - 4t - 1 > -1 > -2$.

Vậy $\min H = -2$ khi $t = 1 \iff \begin{cases} x = -1 \\ y = 2 \end{cases}$.

---

**Câu 4.** (h.1)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/475/figures/hinh-vp-1.svg' | relative_url }}" alt="Hình 1 — Câu 4 Đề thi HSG lớp 9 tỉnh Vĩnh Phúc">
  <figcaption>Hình 1</figcaption>
</figure>

a) Từ giả thiết, có $CE > CD$.
$$\frac{CE}{CB} = \frac{CA}{CD} = \sqrt{3}; \quad \widehat{DCA} = \widehat{BCE} = 90^\circ$$
suy ra hai tam giác $ADC, EBC$ đồng dạng $\implies \widehat{ADC} = \widehat{EBC}$ $(1)$.

Do tứ giác $AHDC$ nội tiếp, suy ra $\widehat{AHC} = \widehat{ADC}$ $(2)$.

Do tứ giác $BCHE$ nội tiếp, suy ra $\widehat{EBC} + \widehat{CHE} = 180^\circ$ $(3)$.

Từ $(1), (2), (3)$ suy ra: $\widehat{AHC} + \widehat{CHE} = 180^\circ \implies$ đpcm.

b) Ta có: $\tan\widehat{ADC} = \dfrac{AC}{CD} = \sqrt{3} \implies \widehat{ADC} = 60^\circ \implies \widehat{EBC} = 60^\circ$.

Nếu $AD \perp HC$ thì $\widehat{ACH} = \widehat{ADC} = 60^\circ$. Lại có tứ giác $BCHE$ nội tiếp $\implies \widehat{AEB} = \widehat{HCA} = 60^\circ$. Suy ra $\triangle ABE$ đều $\implies C$ là trung điểm của $AB$.

c) Do $\widehat{AHB} = 90^\circ \implies H$ thuộc đường tròn đường kính $AB$ cố định. Kéo dài $HC$ cắt đường tròn đường kính $AB$ tại điểm thứ hai $I$ ($I$ khác $H$). Suy ra $\widehat{AHI} = 60^\circ \implies \widehat{ABI} = 60^\circ \implies I$ là điểm cố định.

---

**Câu 5.** Đặt $x + y = 2a$; $y + z = 2b$; $z + x = 2c \implies a, b, c \ge 0$; $a + b + c = 2$.

BĐT trở thành: $a + b \ge 4abc$.

Ta có: $2 = a + b + c \ge 2\sqrt{(a + b)c}$ (đẳng thức xảy ra $\iff a + b = c$) $\implies 1 \ge (a + b)c \implies a + b \ge (a + b)^2 c \ge 4abc$.

Dấu "$=$" xảy ra $\iff \begin{cases} a = b \\ a + b = c \\ a + b + c = 2 \end{cases} \iff \begin{cases} a = b = \dfrac{1}{2} \\ c = 1 \end{cases}$.

Vậy $x + 2y + z \ge (2 - x)(2 - y)(2 - z)$. Dấu "$=$" xảy ra $\iff \begin{cases} x = z = 1 \\ y = 0 \end{cases}$.

---

**Câu 6.** Từ $5$ điểm có $4 + 3 + 2 + 1 = 10$ đoạn thẳng tạo thành. Do đó có ít nhất một đoạn thẳng có độ dài nhỏ nhất. Giả sử $5$ điểm là $A, B, C, D, E$ và độ dài $AB$ nhỏ nhất. Khi đó $3$ điểm $C, D, E$ còn lại có hai khả năng sau:

**TH1.** Cả ba điểm này nằm cùng phía nửa mặt phẳng bờ $AB$ (h.2).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/475/figures/hinh-vp-2.svg' | relative_url }}" alt="Hình 2 — Trường hợp 1 Câu 6">
  <figcaption>Hình 2</figcaption>
</figure>

Vì không có $4$ điểm nào cùng thuộc một đường tròn nên $C, D, E$ nhìn $AB$ dưới các góc nhọn khác nhau.

Giả sử $\widehat{ACB} > \widehat{ADB} > \widehat{AEB}$, khi đó đường tròn đi qua ba điểm $A, B, D$ chứa điểm $C$ bên trong và điểm $E$ bên ngoài.

**TH2.** Có một điểm khác phía hai điểm khác ở hai nửa mặt phẳng bờ $AB$. Giả sử $E$ khác phía hai điểm $C, D$ (h.3).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/475/figures/hinh-vp-3.svg' | relative_url }}" alt="Hình 3 — Trường hợp 2 Câu 6">
  <figcaption>Hình 3</figcaption>
</figure>

Vì không có $4$ điểm nào cùng thuộc một đường tròn nên $C, D$ nhìn $AB$ dưới các góc nhọn khác nhau.

Giả sử $\widehat{ACB} > \widehat{ADB}$, khi đó đường tròn đi qua ba điểm $A, B, D$ chứa điểm $C$ bên trong và điểm $E$ bên ngoài. Vậy luôn có một đường tròn thỏa mãn điều kiện đề bài.
