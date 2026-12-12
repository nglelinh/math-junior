---
layout: thtt_article
title: "Khai thác một bài toán"
slug: "11-khai-thac-mot-bai-toan"
section: "Diễn đàn dạy học toán"
author: "Hoàng Sỹ Luyện (Học viên Cao học K19 Toán, ĐH Vinh)"
issue: 435
month: "09"
year: 2013
magazine_pages: "28–30"
pages: "28–30"
lang: vi
permalink: /thtt/435/11-khai-thac-mot-bai-toan/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/435/photos/header-diendan.webp' | relative_url }}" alt="Diễn đàn dạy học toán">
</figure>

Có rất nhiều định lí, tính chất, bài toán,... có thể khai thác được. Bài viết này chúng tôi xin giới thiệu tới bạn đọc một bài toán hay và khai thác được như thế.

**BÀI TOÁN.** *Xét các số không âm $a, b, c$ thỏa mãn điều kiện $a^2 + b^2 + c^2 + abc = 4$. Tìm giá trị lớn nhất của $S = a + b + c$.* *(Bài 7 – Tài liệu chủ đề tự chọn nâng cao Toán 10 – NXBGD Việt Nam).*

**Lời giải.** Từ giả thiết ta có $a, b, c \in [0; 2]$.

**Cách 1.** Xem điều kiện $a^2 + b^2 + c^2 + abc = 4$ là PT bậc hai ẩn $a$ ($b, c$ là tham số). Khi đó

$$a = \frac{-bc + \sqrt{(4 - b^2)(4 - c^2)}}{2} \le \frac{-bc + \dfrac{4 - b^2 + 4 - c^2}{2}}{2} = \frac{8 - (b + c)^2}{4}.$$

Suy ra $S = a + b + c \le \dfrac{8 - (b + c)^2 + 4(b + c)}{4} = \dfrac{12 - (b + c - 2)^2}{4} \le \dfrac{12}{4} = 3$.

Đẳng thức xảy ra khi và chỉ khi $a = b = c = 1$. Vậy giá trị lớn nhất của $S$ bằng $3$.

**Cách 2.** Áp dụng BĐT Cauchy cho các số thực không âm $2 - a, 2 - b, 2 - c$ ta có

$$27(2 - a)(2 - b)(2 - c) \le (2 - a + 2 - b + 2 - c)^3$$

$$\Leftrightarrow 27\bigl(8 - 4(a + b + c) + 2(ab + bc + ca) - abc\bigr) \le (6 - a - b - c)^3$$

$$\Leftrightarrow 27\bigl(8 - 4(a + b + c) + 2(ab + bc + ca) + a^2 + b^2 + c^2 - 4\bigr) \le (6 - a - b - c)^3$$

$$\Leftrightarrow 27\bigl((a + b + c)^2 - 4(a + b + c) + 4\bigr) \le (6 - a - b - c)^3$$

$$\Leftrightarrow 27(S^2 - 4S + 4) \le (6 - S)^3 \Leftrightarrow (S - 3)(S^2 + 12S + 36) \le 0.$$

Từ đó suy ra $S \le 3$.

**Cách 3.** Với mọi tam giác $ABC$ ta có $\cos^2 A + \cos^2 B + \cos^2 C + 2\cos A \cos B \cos C = 1$. Đem đối chiếu với giả thiết của bài toán thì ta có thể đặt $a = 2\cos A, b = 2\cos B, c = 2\cos C$ trong đó $A, B, C$ là số đo các góc của tam giác $ABC$ không tù. Khi đó ta có

$$S = 2(\cos A + \cos B + \cos C) \le 3 \quad \left(\text{vì } \cos A + \cos B + \cos C \le \frac{3}{2}\right). \quad \blacksquare$$

Bây giờ ta khai thác thêm để tìm những bài toán "vệ tinh" xung quanh **Bài toán** trên.

Áp dụng BĐT Cauchy ta có $4 = a^2 + b^2 + c^2 + abc \ge 4\sqrt[4]{a^3 b^3 c^3} \Rightarrow abc \le 1$.

Mặt khác $a^2 + b^2 + c^2 = 4 - abc \Rightarrow a^2 + b^2 + c^2 \ge 3$.

Cũng theo BĐT Cauchy, ta có $3(ab + bc + ca) \le (a + b + c)^2 \le 9 \Rightarrow ab + bc + ca \le 3$. Vậy ta thu được bài toán:

**Bài toán 1.** *Cho các số không âm $a, b, c$ thỏa mãn điều kiện $a^2 + b^2 + c^2 + abc = 4$. Chứng minh các bất đẳng thức sau:*
1) $abc \le 1$;
2) $ab + bc + ca \le 3$;
3) $a^2 + b^2 + c^2 \ge 3$.

Theo **Cách 1** ta có $a \le \dfrac{8 - (b + c)^2}{4}$; tương tự $b \le \dfrac{8 - (c + a)^2}{4}, \; c \le \dfrac{8 - (a + b)^2}{4}$. Cộng theo vế ba BĐT trên và biến đổi, ta có

$$2(a + b + c) \le 12 - (a^2 + b^2 + c^2 + ab + bc + ca) \Leftrightarrow 2(a + b + c) \le 12 - (4 - abc + ab + bc + ca)$$

$$\Leftrightarrow 2(a + b + c) + ab + bc + ca - abc \le 8.$$

Vậy ta thu được bài toán:

**Bài toán 2.** *Cho các số không âm $a, b, c$ thỏa mãn điều kiện $a^2 + b^2 + c^2 + abc = 4$. Chứng minh rằng*

$$2(a + b + c) + ab + bc + ca - abc \le 8.$$

Theo BĐT Cauchy ta có $4 = a^2 + b^2 + c^2 + abc \ge 2ab + c^2 + abc$. Từ đó suy ra $4 - c^2 \ge ab(2 + c) \Rightarrow 2 - c \ge ab \Rightarrow c + ab \le 2 \Rightarrow c^2 + abc \le 2c$. Tương tự $b^2 + abc \le 2b, \; a^2 + abc \le 2a$. Cộng theo vế ba BĐT trên ta được $a^2 + b^2 + c^2 + 3abc \le 2(a + b + c)$. Vậy ta thu được bài toán:

**Bài toán 3.** *Cho các số không âm $a, b, c$ thỏa mãn điều kiện $a^2 + b^2 + c^2 + abc = 4$. Chứng minh rằng*

$$a^2 + b^2 + c^2 + 3abc \le 2(a + b + c).$$

Ta thấy

$$4 = a^2 + b^2 + c^2 + abc = a^2 + \frac{(b + c)^2}{2} + \frac{a(b + c)^2}{4} + \left(b^2 + c^2 - \frac{(b + c)^2}{2}\right) + a\left(bc - \frac{(b + c)^2}{4}\right)$$

$$= a^2 + \frac{(2 + a)(b + c)^2}{4} + \frac{(b - c)^2}{2} - \frac{a(b - c)^2}{4} = a^2 + \frac{(2 + a)(b + c)^2}{4} + \frac{(2 - a)(b - c)^2}{4}.$$

Vì $0 \le a \le 2$ nên $4 \ge a^2 + \dfrac{(2 + a)(b + c)^2}{4} \Rightarrow 4 - a^2 \ge \dfrac{(2 + a)(b + c)^2}{4} \Rightarrow 2 - a \ge \dfrac{(b + c)^2}{4} \Rightarrow b + c \le 2\sqrt{2 - a}$.

Tương tự $c + a \le 2\sqrt{2 - b}; \; a + b \le 2\sqrt{2 - c}$. Cộng theo ba BĐT trên ta có $a + b + c \le \sqrt{2 - a} + \sqrt{2 - b} + \sqrt{2 - c}$. Vậy ta thu được bài toán:

**Bài toán 4.** *Cho các số không âm $a, b, c$ thỏa mãn điều kiện $a^2 + b^2 + c^2 + abc = 4$. Chứng minh rằng*

$$a + b + c \le \sqrt{2 - a} + \sqrt{2 - b} + \sqrt{2 - c}.$$

Ta thấy nếu cả ba số dương $a, b, c$ cùng lớn hơn (hoặc cùng nhỏ hơn) $1$ thì sẽ mâu thuẫn với giả thiết $a^2 + b^2 + c^2 + abc = 4$. Nên ta có thể giả sử $a \ge 1, b \ge 1, c \le 1$ hoặc $a \le 1, b \le 1, c \ge 1$. Từ đó suy ra $(a - 1)(b - 1) \ge 0 \Leftrightarrow a + b - ab \le 1$ $(1)$.

Mặt khác theo **Bài toán 3** ta có $2 - c \ge ab$ suy ra $0 \le c \le 2 - ab$ $(2)$. Từ $(1)$ và $(2)$ suy ra $(a + b - ab)c \le c \le 2 - ab \Rightarrow ab + bc + ca - abc \le 2$. Hơn nữa $c \le 1$, nên $abc \le ab$, suy ra $0 \le ac + bc + ab - abc$. Vậy ta thu được bài toán:

**Bài toán 5.** *Cho các số không âm $a, b, c$ thỏa mãn điều kiện $a^2 + b^2 + c^2 + abc = 4$. Chứng minh rằng $0 \le ab + bc + ca - abc \le 2$. (USA MO – 2001).*

Theo **Cách 3** thì ta có thể đặt $a = 2\cos A, b = 2\cos B, c = 2\cos C$ trong đó $A, B, C$ là số đo các góc của tam giác $ABC$ không tù. Vậy thì ta có thể lượng giác hóa một số bài toán đã tìm được ở trên để tạo ra những bài toán bất đẳng thức trong tam giác.

**Bài toán 6.** *Cho tam giác $ABC$ không tù. Chứng minh các bất đẳng thức sau:*
1) $\cos A \cos B \cos C \le \dfrac{1}{8}$;
2) $\cos A \cos B + \cos B \cos C + \cos C \cos A \le \dfrac{3}{4}$;
3) $\cos^2 A + \cos^2 B + \cos^2 C \ge \dfrac{3}{4}$;
4) $\cos A + \cos B + \cos C + \cos A \cos B + \cos B \cos C + \cos C \cos A - 2\cos A \cos B \cos C \le 2$;
5) $\cos^2 A + \cos^2 B + \cos^2 C + 6\cos A \cos B \cos C \le \cos A + \cos B + \cos C$;
6) $\cos A + \cos B + \cos C \le \sin \dfrac{A}{2} + \sin \dfrac{B}{2} + \sin \dfrac{C}{2}$;
7) $0 < \cos A \cos B + \cos B \cos C + \cos C \cos A - 2\cos A \cos B \cos C \le \dfrac{1}{2}$.

Nếu ta thay đổi giả thiết $a^2 + b^2 + c^2 + abc = 4$ của bài toán gốc thành $ab + bc + ca + abc = 4 \Leftrightarrow (\sqrt{ab})^2 + (\sqrt{bc})^2 + (\sqrt{ca})^2 + \sqrt{ab}\cdot\sqrt{bc}\cdot\sqrt{ca} = 4$ thì chúng ta sáng tạo ra một số bài toán sau.

**Bài toán 7.** *Cho các số không âm $a, b, c$ thỏa mãn $ab + bc + ca + abc = 4$. Chứng minh các bất đẳng thức sau:*
1) $abc \le 1$;
2) $\sqrt{abc}(\sqrt{a} + \sqrt{b} + \sqrt{c}) \le 3$;
3) $ab + bc + ca \ge 3$;
4) $\sqrt{a} + \sqrt{b} + \sqrt{c} + 2\left(\dfrac{1}{\sqrt{a}} + \dfrac{1}{\sqrt{b}} + \dfrac{1}{\sqrt{c}}\right) \le \sqrt{abc} + \dfrac{8}{\sqrt{abc}}$;
5) $\dfrac{2 - \sqrt{ab}}{\sqrt{c}} + \dfrac{2 - \sqrt{bc}}{\sqrt{a}} + \dfrac{2 - \sqrt{ca}}{\sqrt{b}} \ge 3\sqrt{abc}$;
6) $\sqrt{ab} + \sqrt{bc} + \sqrt{ca} \le \sqrt{2 - \sqrt{ab}} + \sqrt{2 - \sqrt{bc}} + \sqrt{2 - \sqrt{ca}}$;
7) $0 \le \sqrt{a} + \sqrt{b} + \sqrt{c} - \sqrt{abc} \le \dfrac{2}{\sqrt{abc}}$.

Ta tổng quát bài toán ban đầu như sau: *Cho các số không âm $a, b, c$. Tìm số $k$ không âm lớn nhất thỏa mãn các điều kiện $a^2 + b^2 + c^2 + kabc = 3 + k$ và $a + b + c \le 3$.* Các bạn hãy thử làm nhé!
