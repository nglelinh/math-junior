---
layout: thtt_article
title: "Nhiều cách giải cho một bài toán — Giải bài toán 63 & Đề bài toán 65"
slug: "10-nhieu-cach-giai-cho-mot-bai-toan-63"
section: "Nhiều cách giải cho một bài toán"
author: "Nguyễn Văn Xá, Lê Mai & Trần Văn Hạnh"
issue: 543
month: 9
year: 2022
magazine_pages: "44–45"
lang: vi
permalink: /thtt/543/10-nhieu-cach-giai-cho-mot-bai-toan-63/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/543/photos/sec-nhieu-cach-giai.webp' | relative_url }}" alt="Chuyên mục Nhiều cách giải cho một bài toán">
</figure>

## Giải Bài toán 63

*Giải phương trình*
$$4x + 1 - \sqrt{3x^2 + 7x} - 2\sqrt{3x - 1} = 0. \quad (1)$$

Điều kiện xác định:
$$\begin{cases} 3x^2 + 7x \ge 0 \\ 3x - 1 \ge 0 \end{cases} \iff x \ge \frac{1}{3}. \quad (2)$$

### Lời giải 1
Với mọi $x \ge \dfrac{1}{3}$ thì $(2x + 1) + \sqrt{3x^2 + 7x} > 0$, $x + \sqrt{3x - 1} > 0$, suy ra
$$\frac{1}{2x + 1 + \sqrt{3x^2 + 7x}} + \frac{2}{x + \sqrt{3x - 1}} > 0.$$

Do đó, với điều kiện $(2)$ ta có:
$$\begin{aligned}
(1) &\iff \left[(2x + 1) - \sqrt{3x^2 + 7x}\right] + 2\left(x - \sqrt{3x - 1}\right) = 0 \\
&\iff \frac{x^2 - 3x + 1}{(2x + 1) + \sqrt{3x^2 + 7x}} + \frac{2(x^2 - 3x + 1)}{x + \sqrt{3x - 1}} = 0 \\
&\iff (x^2 - 3x + 1)\left(\frac{1}{2x + 1 + \sqrt{3x^2 + 7x}} + \frac{2}{x + \sqrt{3x - 1}}\right) = 0 \\
&\iff x^2 - 3x + 1 = 0 \iff x = \frac{3 \pm \sqrt{5}}{2} \quad (\text{thỏa mãn điều kiện } (2)).
\end{aligned}$$

Vậy phương trình $(1)$ có hai nghiệm phân biệt $x = \dfrac{3 \pm \sqrt{5}}{2}$.

### Lời giải 2
Với mọi $x \ge \dfrac{1}{3}$ thì $4x + 1 > 0$, $13x^2 - 11x + 5 > 0$, $169x^2 + 77x + 25 > 0$. Do đó, với điều kiện $(2)$ ta có:
$$\begin{aligned}
(1) &\iff 4x + 1 = \sqrt{3x^2 + 7x} + 2\sqrt{3x - 1} \\
&\iff (4x + 1)^2 = 3x^2 + 7x + 4(3x - 1) + 4\sqrt{(3x^2 + 7x)(3x - 1)} \\
&\iff 13x^2 - 11x + 5 = 4\sqrt{9x^3 + 18x^2 - 7x} \\
&\iff (13x^2 - 11x + 5)^2 = 16(9x^3 + 18x^2 - 7x) \\
&\iff 169x^4 - 430x^3 - 37x^2 + 2x + 25 = 0 \\
&\iff (x^2 - 3x + 1)(169x^2 + 77x + 25) = 0 \\
&\iff x^2 - 3x + 1 = 0 \iff x = \frac{3 \pm \sqrt{5}}{2} \quad (\text{thỏa mãn điều kiện } (2)).
\end{aligned}$$

Vậy phương trình $(1)$ có hai nghiệm phân biệt $x = \dfrac{3 \pm \sqrt{5}}{2}$.

### Lời giải 3
Đặt ẩn phụ $t = \sqrt{3x - 1} \ge 0$ thì $x = \dfrac{t^2 + 1}{3}$ và phương trình $(1)$ trở thành:
$$4\cdot\frac{t^2 + 1}{3} + 1 - \sqrt{3\left(\frac{t^2 + 1}{3}\right)^2 + 7\left(\frac{t^2 + 1}{3}\right)} - 2t = 0 \iff \sqrt{3t^4 + 27t^2 + 24} = 4t^2 - 6t + 7. \quad (3)$$

Nhận thấy $3t^4 + 27t^2 + 24 > 0$, $4t^2 - 6t + 7 > 0$, $13t^2 - 9t + 25 > 0$, $\forall t \ge 0$, nên:
$$\begin{aligned}
(3) &\iff 3t^4 + 27t^2 + 24 = (4t^2 - 6t + 7)^2 \\
&\iff 13t^4 - 48t^3 + 65t^2 - 84t + 25 = 0 \\
&\iff (t^2 - 3t + 1)(13t^2 - 9t + 25) = 0 \\
&\iff t^2 - 3t + 1 = 0 \iff t = \frac{3 \pm \sqrt{5}}{2} \quad (\text{thỏa mãn điều kiện } t \ge 0).
\end{aligned}$$

Với $t = \dfrac{3 \pm \sqrt{5}}{2}$ ta tìm được $x = \dfrac{3 \pm \sqrt{5}}{2}$ (thỏa mãn điều kiện $(2)$). Vậy phương trình $(1)$ có hai nghiệm phân biệt $x = \dfrac{3 \pm \sqrt{5}}{2}$.

*NGUYỄN VĂN XÁ (GV THPT Yên Phong số 2, tỉnh Bắc Ninh)*

*Nhận xét.* Bạn Hà Phương Anh (9A, THCS Nguyễn Quang Bích, Tam Nông, Phú Thọ) và bạn Nguyễn Hùng Cường (xã Nhơn Mỹ, TX. An Nhơn, Bình Định) đưa ra $2$ cách giải tương tự như cách $1$ và cách $2$. Bạn Trần Sĩ Phương (11 Toán 1, THPT chuyên Quốc học Huế, Thừa Thiên Huế) và bạn Nguyễn Hữu Trí (10A1, THPT số 2 Phù Cát, Bình Định) đưa ra một cách giải tương tự như cách $1$ trong lời giải trên. Xin hoan nghênh tất cả các bạn.

*LÊ MAI (Hà Nội)*

---

## Đề Bài toán 65

*Mời các bạn gửi lời giải BÀI TOÁN 65 dưới đây về Tòa soạn Tạp chí TH&TT trước ngày 31.10.2022.*

**BÀI TOÁN 65.** *Cho hình chóp $S.ABC$ có đáy $ABC$ là tam giác đều cạnh $a$. $SA$ vuông góc với đáy $(ABC)$. $M$ là trung điểm cạnh $SB$, $N$ là điểm trên cạnh $SC$ thỏa mãn $\overrightarrow{NS} + 2\overrightarrow{NC} = \vec{0}$. Tính độ dài cạnh $SA$ biết $AN$ vuông góc với $CM$.*

*TRẦN VĂN HẠNH (GV ĐH Phạm Văn Đồng, Quảng Ngãi)*
