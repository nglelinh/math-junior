---
layout: thtt_article
title: "Nét đẹp của phương trình hệ số đối xứng"
slug: "02-net-dep-cua-phuong-trinh-he-so-doi-xung"
section: "Dành cho Trung học cơ sở"
author: "Nguyễn Anh Tuấn (GV THCS Trần Văn Ơn, Hồng Bàng, Hải Phòng)"
issue: 304
month: "10"
year: 2002
magazine_pages: "1–2"
pages: "1–2"
lang: vi
permalink: /thtt/304/02-net-dep-cua-phuong-trinh-he-so-doi-xung/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/304/photos/banner-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho các bạn Trung học cơ sở">
</figure>

Việc giải phương trình (PT) bậc lớn hơn $2$ thường gây không ít khó khăn cho học sinh giỏi toán, nhưng cũng kích thích sự tìm tòi sáng tạo để tìm ra cách giải chúng. Bài này giới thiệu một số tính chất và cách giải của phương trình có hệ số đối xứng (PT HSĐX).

Phương trình có hệ số đối xứng là PT có dạng $f(x) = 0$, trong đó $f(x)$ là đa thức với đầy đủ các số hạng sắp xếp từ bậc cao tới bậc thấp (kể cả hệ số bằng $0$) sao cho từng cặp hệ số cách đều hai đầu thì bằng nhau, nghĩa là:
$$a_n x^n + a_{n-1} x^{n-1} + \dots + a_1 x + a_0 = 0 \quad \text{với } a_i = a_{n-i}\;(i = 0, 1, 2, \dots, n) \qquad (1)$$
Phương trình $ax^4 + bx^3 + cx^2 + bx + a = 0\;(a \ne 0)$ là PT HSĐX bậc $4$. Phương trình $ax^3 + bx^2 + bx + a = 0\;(a \ne 0)$ là PT HSĐX bậc $3$.

### Một số tính chất của PT HSĐX

**TC1.** *PT HSĐX $(1)$ nếu có nghiệm $x_0$ thì $x_0 \ne 0$ và PT cũng nhận $\dfrac{1}{x_0}$ là nghiệm.*

Thực vậy $f(0) = a_0 = a_n \ne 0$ và từ $(1)$ có $f(x) = x^n \cdot f\!\left(\dfrac{1}{x}\right)$ nên $f(x_0) = 0 \iff f\!\left(\dfrac{1}{x_0}\right) = 0$.

**TC2.** *PT HSĐX bậc lẻ $n = 2k + 1$ nhận $x = -1$ là nghiệm.*

Từ $(1)$ dễ thấy $f(-1) = (a_0 - a_{2k+1}) - (a_1 - a_{2k}) + \dots + (-1)^k(a_k - a_{k+1}) = 0$.

**TC3.** *Nếu $f(x)$ là đa thức bậc lẻ có hệ số đối xứng thì $f(x) = (x + 1)g(x)$, trong đó $g(x)$ là đa thức bậc chẵn có hệ số đối xứng.*

Ta chứng minh cho đa thức $f(x)$ bậc $5$, với bậc cao hơn hoặc bậc $3$ thì biến đổi tương tự:
$$ax^5 + bx^4 + cx^3 + cx^2 + bx + a = (x + 1)\left[ax^4 + (b - a)x^3 + (c + a - b)x^2 + (b - a)x + a\right].$$

Từ đó suy ra tính chất sau:

**TC4.** *PT HSĐX bậc $n$ lẻ có nghiệm $x_0 = -1$ và việc giải nó chuyển về giải PT HSĐX bậc $n - 1$ chẵn.*

### Giải PT hệ số đối xứng

Áp dụng TC4 bao giờ ta cũng giải được PT HSĐX bậc $3$. Ta xét PT HSĐX bậc lớn hơn $3$.

**Ví dụ 1.** *Giải phương trình: $3x^4 + 7x^3 + 7x + 3 = 0\;(2)$.*

Vì $x = 0$ không là nghiệm của phương trình $(2)$, chia cả hai vế của phương trình này cho $x^2$ ta được:
$$3\left(x^2 + \frac{1}{x^2}\right) + 7\left(x + \frac{1}{x}\right) = 0.$$
Đặt ẩn phụ $t = x + \dfrac{1}{x}$, ta có $3t^2 + 7t - 6 = 0$. Giải phương trình bậc hai này ta được $t = -3,\; t = \dfrac{2}{3}$.

- Với $t = -3$, ta có $x + \dfrac{1}{x} = -3$ hay $x^2 + 3x + 1 = 0$. Suy ra $x_1 = \dfrac{-3 + \sqrt{5}}{2},\; x_2 = \dfrac{-3 - \sqrt{5}}{2}$.
- Với $t = \dfrac{2}{3}$, ta có $x + \dfrac{1}{x} = \dfrac{2}{3}$ hay $3x^2 - 2x + 3 = 0$, phương trình này không có nghiệm thực.

Vậy phương trình $3x^4 + 7x^3 + 7x + 3 = 0$ có hai nghiệm: $x_1 = \dfrac{-3 + \sqrt{5}}{2},\; x_2 = \dfrac{-3 - \sqrt{5}}{2}$.

**Cách giải tổng quát:** $ax^4 + bx^3 + cx^2 + bx + a = 0$. Chia cả hai vế cho $x^2$ được:
$$a\left(x^2 + \frac{1}{x^2}\right) + b\left(x + \frac{1}{x}\right) + c = 0 \qquad (3)$$
Đặt ẩn phụ $t = x + \dfrac{1}{x}\;(4)$ suy ra $t^2 = x^2 + \dfrac{1}{x^2} + 2$. PT $(3)$ trở thành $at^2 + bt + c - 2a = 0$. Nếu PT này vô nghiệm thì PT $(3)$ vô nghiệm, nếu PT này có nghiệm $t$ thì thay vào $(4)$ ta tìm được nghiệm $x$.

**Ví dụ 2.** *Giải phương trình: $3x^5 + 10x^4 + 7x^3 + 7x^2 + 10x + 3 = 0\;(5)$.*

Đây là phương trình HSĐX bậc lẻ nên có thể biến đổi phương trình $(5)$ thành dạng:
$$(x + 1)(3x^4 + 7x^3 + 7x + 3) = 0.$$
Sử dụng kết quả của ví dụ 1, PT $(5)$ có nghiệm là $x_1 = -1,\; x_2 = \dfrac{-3 + \sqrt{5}}{2},\; x_3 = \dfrac{-3 - \sqrt{5}}{2}$.

Chú ý rằng có thể chuyển việc giải PT HSĐX bậc $6$ về giải PT bậc $3$ (hệ số không chắc đối xứng) khi đặt $t = x + \dfrac{1}{x}$, lúc đó $x^3 + \dfrac{1}{x^3} = t^3 - 3t$.

Các ví dụ trên cho thấy nét đẹp và mối liên hệ giữa PT HSĐX bậc chẵn và PT HSĐX bậc lẻ. Sau đây là một số bài toán giải phương trình có hệ số đối xứng, mời các bạn thử giải và sáng tạo ra các bài toán khác:

**Bài 1.** Giải các phương trình sau:
a) $x^6 + 3x^5 + 6x^4 + 7x^3 + 6x^2 + 3x + 1 = 0$;
b) $x^7 + 4x^6 + 9x^5 + 13x^4 + 13x^3 + 9x^2 + 4x + 1 = 0$.

**Bài 2.** Giải các phương trình sau:
a) $x^4 - 2x^3 + 8x^2 - 2x + 1 = 0$;
b) $x^5 - x^4 + 6x^3 + 6x^2 - x + 1 = 0$.
