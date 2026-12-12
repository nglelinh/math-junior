---
layout: thtt_article
title: "Hướng dẫn giải Đề thi học sinh giỏi lớp 9 tỉnh Hà Tĩnh, năm học 2014 – 2015"
slug: 03-huong-dan-giai-de-thi-hsg-lop-9-tinh-ha-tinh-2014-2015
section: "Hướng dẫn giải đề thi"
author: "Từ Hữu Sơn – Trần Quốc Luật (Hà Tĩnh) giới thiệu"
issue: 464
month: "02"
year: 2016
magazine_pages: "6–7"
pages: [8, 9]
lang: vi
permalink: /thtt/464/03-huong-dan-giai-de-thi-hsg-lop-9-tinh-ha-tinh-2014-2015/
---

*(Đề thi đăng trên TH&TT số 463, tháng 1 năm 2016)*

### Câu 1

**a)** Điều kiện: $x > 0;\; y \ge \dfrac{3}{4}$.

Áp dụng bất đẳng thức Cauchy, ta có:

$$\frac{1}{x} + \frac{1}{y} \ge \frac{2}{\sqrt{xy}} \ge \frac{4}{x+y}.$$

Đẳng thức xảy ra khi và chỉ khi $x = y$. Thay vào PT thứ hai ta có:

$$x^2 = \sqrt{4x - 3} \Leftrightarrow x^2 - 2x + 1 = \sqrt{4x - 3} - 2x + 1$$

$$\Leftrightarrow (x - 1)^2 + \frac{1}{2}\left(\sqrt{4x - 3} - 1\right)^2 = 0 \Leftrightarrow x = 1.$$

Đáp số: $(x; y) = (1; 1)$.

**b)** Đặt $\sqrt{x^2 + y^2} + \sqrt{xy} = F$ ($x \ge 0;\; y \ge 0;\; x + y = 2$).

Dễ thấy $x^2 + y^2 = 4 - 2xy$.

Áp dụng bất đẳng thức Cauchy ta có:

$$F^2 = 4 - xy + 2\sqrt{2xy(2 - xy)} \le 4 - xy + (2xy + 2 - xy) = 6; \qquad (1)$$

Lại có $x^2 + y^2 \ge 2xy \ge \dfrac{xy}{4}$, suy ra

$$F^2 = x^2 + y^2 + xy + 2\sqrt{xy(x^2 + y^2)} \ge x^2 + y^2 + 2xy = 4. \qquad (2)$$

Từ $(1)$ và $(2)$ suy ra $2 \le F \le \sqrt{6}$ (đpcm).

---

### Câu 2

Ta có $1 + 2 + \dots + k = \dfrac{k(k+1)}{2}$ với mọi $k \in \mathbb{Z}^+$

$$\Rightarrow 1 - \frac{1}{1 + 2 + \dots + k} = 1 - \frac{2}{k(k+1)} = \frac{(k - 1)(k + 2)}{k(k + 1)}$$

$$\Rightarrow P_n = \frac{1 \cdot 4}{2 \cdot 3} \cdot \frac{2 \cdot 5}{3 \cdot 4} \cdot \frac{3 \cdot 6}{4 \cdot 5} \cdots \frac{(n - 1)(n + 2)}{n(n + 1)}$$

$$= \frac{[1 \cdot 2 \cdot 3 \cdots (n - 1)] \cdot [4 \cdot 5 \cdot 6 \cdots (n + 2)]}{[2 \cdot 3 \cdot 4 \cdots n] \cdot [3 \cdot 4 \cdot 5 \cdots (n + 1)]} = \frac{n + 2}{3n}.$$

Khi đó $\dfrac{1}{P_n} = 3 - \dfrac{6}{n + 2} \in \mathbb{Z} \Leftrightarrow n + 2 = 6 \Leftrightarrow n = 4$ (do $n \ge 2$).

---

### Câu 3

**a)** *Nhận xét:* Một số chính phương khi chia cho $3$ và chia cho $4$ chỉ có thể dư $0$ hoặc $1$.

- Giả sử $xy$ không chia hết cho $3$ thì $x$ và $y$ đều không chia hết cho $3$, khi đó $x^2$ và $y^2$ chia $3$ dư $1$, suy ra $z^2$ chia $3$ dư $2$, vô lí. Vậy $xy$ chia hết cho $3$.
- Giả sử $xy$ không chia hết cho $4$ thì $x$ và $y$ đều không chia hết cho $4$; $x$ và $y$ không đồng thời chia hết cho $2$. Có hai trường hợp xảy ra:
  - Nếu $x$ và $y$ đều lẻ thì $x^2$ và $y^2$ chia $4$ dư $1$, suy ra $z^2$ chia $4$ dư $2$, vô lí.
  - Nếu $x$ và $y$ có một số chẵn, một số lẻ thì $z$ là số lẻ. Giả sử: $x = 2a;\; y = 2b + 1;\; z = 2c + 1$. Ta có $x^2 + y^2 = z^2 \Rightarrow 4a^2 + (2b + 1)^2 = (2c + 1)^2 \Rightarrow a^2 = c(c + 1) - b(b + 1) \Rightarrow a^2 \vdots 2 \Rightarrow a \vdots 2 \Rightarrow x \vdots 4$, vô lí. Vậy $xy$ chia hết cho $4$.
- Do $(3; 4) = 1$ nên $xy$ chia hết cho $12$ (đpcm).

**b)** *Nhận xét:* Một số chính phương khi chia cho $7$ chỉ có thể dư $0, 1, 2$ hoặc $4$.

Giả sử $x^3y - xy^3 = xy(x^2 - y^2)$ không chia hết cho $7$. Khi đó $x^2$ và $y^2$ đều không chia hết cho $7$ và không có cùng số dư khi chia cho $7$.

- Nếu $x^2$ chia cho $7$ dư $1$ còn $y^2$ chia cho $7$ dư $2$ hoặc ngược lại thì $z^2$ chia cho $7$ dư $3$, vô lí.
- Nếu $x^2$ chia cho $7$ dư $1$ còn $y^2$ chia cho $7$ dư $4$ hoặc ngược lại thì $z^2$ chia cho $7$ dư $5$, vô lí.
- Nếu $x^2$ chia cho $7$ dư $2$ còn $y^2$ chia cho $7$ dư $4$ hoặc ngược lại thì $z^2$ chia cho $7$ dư $6$, vô lí.

Vậy $x^3y - xy^3$ chia hết cho $7$.

---

### Câu 4

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/464/figures/hsg-ha-tinh-cau-4.svg' | relative_url }}" alt="Hình vẽ Câu 4 Đề thi HSG lớp 9 tỉnh Hà Tĩnh">
  <figcaption>Hình minh họa Câu 4</figcaption>
</figure>

**a)** Theo tính chất tam giác cân và góc nội tiếp ta có $\widehat{CEA} = \widehat{CBA} = \widehat{CDA}$ và $\widehat{CED} = \widehat{CDE}$ nên $\widehat{AED} = \widehat{ADE}$, suy ra $AD = AE$, kết hợp với $CD = CE$ suy ra $DE \perp AC$ (đpcm).

**b)** Áp dụng câu a) ta có $\widehat{ADE} = \widehat{AED} = \widehat{ABF}$ (góc nội tiếp chắn cung nhỏ $\overset{\frown}{AF}$). Suy ra $FBD$ là tam giác cân tại $F \Rightarrow FB = FD$. Kết hợp với $CB = CD$ suy ra $CF \perp BD$ hay $CK \perp BG$.

Mặt khác $CB = CE \Rightarrow CO \perp BE$ hay $CG \perp BK$.

Suy ra $G$ là trực tâm của tam giác $BCK$.

Khi đó $\widehat{CKG} = 90^\circ - \widehat{KCB} = \widehat{CBG}$ (đpcm).

---

### Câu 5

**a)** Chia hình chữ nhật đã cho thành $10$ hình chữ nhật có kích thước $2 \times 3$ như hình dưới.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/464/figures/hsg-ha-tinh-cau-5a.svg' | relative_url }}" alt="Hình chia 10 hình chữ nhật 2x3 — Câu 5a">
  <figcaption>Cách chia 10 hình chữ nhật $2 \times 3$ (Câu 5a)</figcaption>
</figure>

Theo nguyên lí Dirichlet, $10$ hình chữ nhật nhỏ chứa $11$ điểm nên luôn tồn tại hai điểm cùng thuộc một hình chữ nhật nhỏ, khoảng cách giữa chúng không lớn hơn đường chéo của hình chữ nhật nhỏ là $\sqrt{2^2 + 3^2} = \sqrt{13}$ (đpcm).

**b)** Khi $n = 10$ kết luận trên vẫn đúng. Thật vậy:

Chia hình chữ nhật đã cho thành $9$ hình như hình dưới.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/464/figures/hsg-ha-tinh-cau-5b.svg' | relative_url }}" alt="Hình chia 9 miền — Câu 5b">
  <figcaption>Cách chia thành 9 miền (Câu 5b)</figcaption>
</figure>

Theo nguyên lí Dirichlet, $9$ hình nhỏ chứa $10$ điểm nên luôn tồn tại hai điểm cùng thuộc một hình nhỏ ở trên, khoảng cách giữa chúng vẫn không lớn hơn $\sqrt{13}$.
