---
layout: thtt_article
title: "Toán học muôn màu: Bất đẳng thức đại số theo cách nhìn hình học — Giải đáp bài «Số đa giác»"
slug: "01-bat-dang-thuc-dai-so-theo-cach-nhin-hinh-hoc"
section: "Bìa 2"
author: "Phi Phi"
issue: 284
month: "02"
year: 2001
magazine_pages: "Bìa 2"
pages: "Bìa 2"
lang: vi
permalink: /thtt/284/01-bat-dang-thuc-dai-so-theo-cach-nhin-hinh-hoc/
---

## Bất đẳng thức đại số theo cách nhìn hình học

Với hai số dương $a, b$, ta xét bốn loại số trung bình (TB) quen thuộc:
- Trung bình toàn phương: $p = \sqrt{\dfrac{a^2 + b^2}{2}}$;
- Trung bình cộng: $c = \dfrac{a + b}{2}$;
- Trung bình nhân: $n = \sqrt{ab}$;
- Trung bình điều hòa: $h = \dfrac{2}{\frac{1}{a} + \frac{1}{b}} = \dfrac{2ab}{a + b}$.

Xét cách dựng sau (Hình 1, với $a \ge b$): vẽ nửa đường tròn tâm $O$, đường kính $AB = AD + DB = a + b$; kẻ $DK \perp AB$ ($K$ nằm trên đường tròn), tiếp tuyến $EF \perp OK$ tại $K$, kẻ $DF \perp KF$, và lấy $KE = OD$. Khi đó ta thấy ngay:
$$DF \le DK \le OK \le OE. \qquad (1)$$

Từ (1) kết hợp với $OK = c$, $DK = n$, $DF = h$, $OE = p$ (bạn đọc tự chứng minh) ta thu được chuỗi bất đẳng thức:
$$\frac{2ab}{a + b} \le \sqrt{ab} \le \frac{a + b}{2} \le \sqrt{\frac{a^2 + b^2}{2}}. \qquad (2)$$

Dấu bằng ở mỗi bất đẳng thức xảy ra khi và chỉ khi $a = b$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/284/figures/fig-01-h1.svg' | relative_url }}" alt="Hình 1 — Nửa đường tròn biểu diễn bốn số trung bình h, n, c, p">
  <figcaption>Hình 1</figcaption>
</figure>

### Dành cho bạn đọc

1) Hãy dựng một hình vẽ khác Hình 1 và so sánh độ dài các đoạn thẳng trên đó để rút ra các bất đẳng thức (2).

2) Các Hình 2, 3, 4 minh họa trực quan các bất đẳng thức (2). Hãy giải thích ý nghĩa hình học của chúng.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/284/figures/fig-01-h2.svg' | relative_url }}" alt="Hình 2 — Minh họa hình học bất đẳng thức trung bình">
  <figcaption>Hình 2</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/284/figures/fig-01-h3.svg' | relative_url }}" alt="Hình 3 — Minh họa hình học bất đẳng thức trung bình">
  <figcaption>Hình 3</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/284/figures/fig-01-h4.svg' | relative_url }}" alt="Hình 4 — Minh họa hình học bất đẳng thức trung bình">
  <figcaption>Hình 4</figcaption>
</figure>

---

## Giải đáp bài: Số đa giác

Số tam giác: $T_k = 1 + 2 + \dots + k = \dfrac{k(k + 1)}{2}$; số tứ giác: $V_k = k^2$; số ngũ giác: $N_k = \dfrac{k(3k - 1)}{2}$.

Ta tính số đa giác $n$ đỉnh $D_k^n$ theo các cách sau:

**Cách 1.** Ta có $D_k = D_{k-1} + a_k$ với $D_1 = a_1 = 1$ (Hình 5 với $n = 5$). Do $a_k$ là số điểm trên $n - 2$ cạnh của lớp đa giác thứ $k$ nên $a_k = 1 + (n - 2)(k - 1)$. Suy ra:
$$D_k = a_1 + a_2 + \dots + a_k = k + (n - 2)\bigl(1 + 2 + \dots + (k - 1)\bigr) = k + \frac{(n - 2)k(k - 1)}{2}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/284/figures/fig-01-h5.svg' | relative_url }}" alt="Hình 5 — Các lớp đa giác ngũ giác a1 đến a5">
  <figcaption>Hình 5</figcaption>
</figure>

**Cách 2.** Cấp số cộng $(a_k)$ ($k = 1, 2, \dots$) có tính chất $a_1 + a_k = a_2 + a_{k-1} = \dots = 2 + (n - 2)(k - 1)$. Do đó:
$$2D_k = k\bigl(2 + (n - 2)(k - 1)\bigr) \implies D_k = k + \frac{(n - 2)k(k - 1)}{2}.$$

**Cách 3.** Quan sát Hình 6 ($n = 5$), ta tách được:
$$D_k = k + (n - 2)T_{k-1} = k + (n - 2)\frac{k(k - 1)}{2}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/284/figures/fig-01-h6.svg' | relative_url }}" alt="Hình 6 — Phân chia hình ngũ giác thành các tam giác">
  <figcaption>Hình 6</figcaption>
</figure>

Ngoài ra, có thể chứng minh bằng quy nạp theo $n$ nhờ hệ thức $D_k^n = D_k^{n-1} + T_{k-1}$ (xem Hình 7 với $n = 5$).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/284/figures/fig-01-h7.svg' | relative_url }}" alt="Hình 7 — Quy nạp theo số đỉnh đa giác">
  <figcaption>Hình 7</figcaption>
</figure>

*Các bạn đọc nhận tặng phẩm:* Nguyễn Phúc Thành An (THPT Quốc học Huế), Nguyễn Tiến Việt Hưng (THPT chuyên Nguyễn Trãi, Hải Dương), Lê Xuân Dũng (Hoằng Hóa, Thanh Hóa).
