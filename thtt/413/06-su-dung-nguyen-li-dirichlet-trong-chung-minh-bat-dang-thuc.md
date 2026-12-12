---
layout: thtt_article
title: "Sử dụng nguyên lí Dirichlet trong chứng minh bất đẳng thức"
slug: "06-su-dung-nguyen-li-dirichlet-trong-chung-minh-bat-dang-thuc"
section: "Bạn đọc tìm tòi"
author: "Huỳnh Tấn Châu – Nguyễn Đình Thi (GV THPT chuyên Lương Văn Chánh, Phú Yên)"
issue: 413
month: "11"
year: 2011
magazine_pages: "10–12"
pages: "10–12"
lang: vi
permalink: /thtt/413/06-su-dung-nguyen-li-dirichlet-trong-chung-minh-bat-dang-thuc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/413/photos/header-ban-doc-tim-toi.webp' | relative_url }}" alt="Bạn đọc tìm tòi">
</figure>

Nguyên lí Dirichlet phát biểu: nếu xếp nhiều hơn $n$ đối tượng vào $n$ ngăn thì luôn có ít nhất một ngăn chứa từ hai đối tượng trở lên. Hệ quả trực tiếp trong đại số là mệnh đề sau:

> **Mệnh đề.** *Trong ba số thực bất kì $x, y, z$, luôn chọn được hai số có tích không âm.*

Khi đã dự đoán được dấu bằng tại $a = b = c = k$, ta xét ba hiệu $a - k, b - k, c - k$ và giả sử $(a - k)(b - k) \ge 0$ để đánh giá tích $abc$ hoặc các biểu thức đối xứng tương ứng.

---

**Thí dụ 1.** *Với $a, b, c > 0$, chứng minh*

$$a^2 + b^2 + c^2 + 2abc + 1 \ge 2(ab + bc + ca).$$

**Lời giải.** Dấu bằng dự đoán tại $a = b = c = 1$. Theo Mệnh đề, giả sử $(a - 1)(b - 1) \ge 0$, khi đó $2c(a - 1)(b - 1) \ge 0 \Leftrightarrow 2abc \ge 2bc + 2ca - 2c$. Ta quy về chứng minh

$$a^2 + b^2 + c^2 + 1 \ge 2c + 2ab \Leftrightarrow (a - b)^2 + (c - 1)^2 \ge 0 \quad \text{(đúng).}$$

Đẳng thức xảy ra khi và chỉ khi $a = b = c = 1$. $\blacksquare$

*Nhận xét.* Với mọi số thực $a, b, c$, ta cũng có $a^2 + b^2 + c^2 + a^2b^2c^2 + 2 \ge 2(ab + bc + ca)$. Thật vậy, giả sử $(a^2 - 1)(b^2 - 1) \ge 0$, nhân với $c^2$ thu được $a^2b^2c^2 + c^2 \ge b^2c^2 + c^2a^2$, quy về $(a - b)^2 + (bc - 1)^2 + (ca - 1)^2 \ge 0$. Đẳng thức xảy ra khi $a = b = c = \pm 1$.

---

**Thí dụ 2.** *Với $a, b, c > 0$, chứng minh*

$$a^2 + b^2 + c^2 + 2abc + 3 \ge (a + 1)(b + 1)(c + 1).$$

**Lời giải.** Nhân hai vế với $2$ và thu gọn, bất đẳng thức tương đương với

$$2(a^2 + b^2 + c^2) + 2abc + 4 \ge 2(ab + bc + ca) + 2(a + b + c).$$

Kết hợp Thí dụ 1 với $(a - 1)^2 + (b - 1)^2 + (c - 1)^2 \ge 0$, ta được điều phải chứng minh. Đẳng thức xảy ra khi $a = b = c = 1$. $\blacksquare$

---

**Thí dụ 3.** *Với $a, b, c > 0$, chứng minh*

$$(a^2 + 2)(b^2 + 2)(c^2 + 2) \ge 3(a + b + c)^2 + (abc - 1)^2.$$

**Lời giải.** Khai triển và thu gọn, bất đẳng thức tương đương với

$$2(a^2b^2 + b^2c^2 + c^2a^2) + 4(a^2 + b^2 + c^2) + 2abc + 7 \ge 9(ab + bc + ca).$$

Áp dụng bất đẳng thức AM–GM: $2(a^2b^2 + b^2c^2 + c^2a^2) + 6 \ge 4(ab + bc + ca)$ và $3(a^2 + b^2 + c^2) \ge 3(ab + bc + ca)$, cộng với kết quả Thí dụ 1 ta suy ra điều phải chứng minh. Đẳng thức tại $a = b = c = 1$. $\blacksquare$

---

**Thí dụ 4.** *Với mọi số thực $a, b, c$, chứng minh*

$$(a^2 + 2)(b^2 + 2)(c^2 + 2) \ge 3(a + b + c)^2.$$

**Lời giải.** Khai triển tương đương với

$$2(a^2b^2 + b^2c^2 + c^2a^2) + a^2 + b^2 + c^2 + a^2b^2c^2 + 8 \ge 6(ab + bc + ca).$$

Dùng nhận xét sau Thí dụ 1, chỉ cần chứng minh $2(a^2b^2 + b^2c^2 + c^2a^2) + 6 \ge 4(ab + bc + ca) \Leftrightarrow (ab - 1)^2 + (bc - 1)^2 + (ca - 1)^2 \ge 0$ (đúng). Đẳng thức tại $a = b = c = \pm 1$. $\blacksquare$

*Nhận xét.* Thí dụ 3 và Thí dụ 4 đều mạnh hơn bài toán APMO 2004: $(a^2 + 2)(b^2 + 2)(c^2 + 2) \ge 9(ab + bc + ca)$ với $a, b, c > 0$.

---

**Thí dụ 5.** *(USA 2001) Cho $a, b, c > 0$ thỏa mãn $a^2 + b^2 + c^2 + abc = 4$. Chứng minh*

$$ab + bc + ca - abc \le 2.$$

**Lời giải.** Giả sử $(a - 1)(b - 1) \ge 0 \Rightarrow abc \ge bc + ca - c$, suy ra $ab + bc + ca - abc \le ab + c$. Mặt khác $4 = a^2 + b^2 + c^2 + abc \ge 2ab + c^2 + abc \Rightarrow 4 - c^2 \ge ab(c + 2) \Rightarrow 2 - c \ge ab \Rightarrow ab + c \le 2$. Kết hợp hai đánh giá ta có đpcm. Đẳng thức tại $a = b = c = 1$. $\blacksquare$

---

**Thí dụ 6.** *Cho $a, b, c > 0$ thỏa mãn $a + b + c = 3$. Chứng minh*

$$(a^2 - a + 1)(b^2 - b + 1)(c^2 - c + 1) \ge 1.$$

**Lời giải.** Giả sử $(b - 1)(c - 1) \ge 0$. Khi đó

$$(b^2 - b + 1)(c^2 - c + 1) = bc(b - 1)(c - 1) + b^2 + c^2 - b - c + 1 \ge \frac{1}{2}(b + c)^2 - (b + c) + 1 = \frac{1}{2}(a^2 - 4a + 5).$$

Chỉ cần chứng minh $(a^2 - a + 1)(a^2 - 4a + 5) \ge 2$, đúng bằng khảo sát đạo hàm (hoặc viết thành $(a - 1)^2(a^2 - 3a + 3) + 2a(a - 1)^2 \dots$). Đẳng thức tại $a = b = c = 1$. $\blacksquare$

*Mở rộng:*
- **Mở rộng 1.** Với $x_1, \dots, x_n > 0$ có trung bình cộng $r \ge 1$ và $n \le 13$, thì $\prod_{i=1}^n (x_i^2 - x_i + 1) \ge (r^2 - r + 1)^2$.
- **Mở rộng 2.** Với $a, b, c > 0$, $a + b + c = 3$ và mọi $p > 1$, thì $(a^p - a + 1)(b^p - b + 1)(c^p - c + 1) \ge 1$.

---

**Thí dụ 7.** *(UK TST 2005) Cho $a, b, c > 0$ thỏa mãn $abc = 1$. Chứng minh*

$$\frac{a + 3}{(a + 1)^2} + \frac{b + 3}{(b + 1)^2} + \frac{c + 3}{(c + 1)^2} \ge 3.$$

**Lời giải.** Trước hết chứng minh hai bổ đề:

$$\frac{1}{1 + a} + \frac{1}{1 + b} + \frac{1}{1 + c} \ge \frac{2}{1 + a + b + c} + 1 \tag{1}$$

$$\frac{1}{(1 + a)^2} + \frac{1}{(1 + b)^2} + \frac{1}{(1 + c)^2} + \frac{1}{a + b + c + 1} \ge 1. \tag{2}$$

Bất đẳng thức (1) quy đồng tương đương với $a^2 + b^2 + c^2 \ge 3$ (đúng theo AM–GM vì $abc = 1$).

Với (2), giả sử $(a - 1)(b - 1) \ge 0 \Rightarrow \dfrac{c + 1}{c} = ab + 1 \ge a + b$. Lại có $\dfrac{1}{(1 + a)^2} + \dfrac{1}{(1 + b)^2} \ge \dfrac{1}{1 + ab} = \dfrac{c}{c + 1}$ (tương đương $(ab - 1)^2 + (a - b)^2 \ge 0$). Do đó vế trái của (2) không nhỏ hơn $\dfrac{c}{c + 1} + \dfrac{1}{(c + 1)^2} + \dfrac{1}{\frac{c + 1}{c} + c + 1} = 1$.

Viết lại bất đẳng thức cần chứng minh thành $\sum \dfrac{1}{1 + a} + 2\sum \dfrac{1}{(1 + a)^2} \ge 3$ rồi cộng (1) với $2$ lần (2), ta thu được đpcm. Đẳng thức tại $a = b = c = 1$. $\blacksquare$

---

**Thí dụ 8.** *Cho các số thực không âm $a, b, c$. Chứng minh*

$$abc + 2 + \frac{1}{\sqrt{2}}\left((a - 1)^2 + (b - 1)^2 + (c - 1)^2\right) \ge a + b + c.$$

**Lời giải.** Giả sử $(a - 1)(b - 1) \ge 0 \Rightarrow ab \ge a + b - 1$. Chỉ cần chứng minh

$$\frac{1}{\sqrt{2}}\left((a - 1)^2 + (b - 1)^2 + (c - 1)^2\right) \ge (a + b - 2)(1 - c).$$

Theo AM–GM: $(a - 1)^2 + (b - 1)^2 + (c - 1)^2 \ge \dfrac{(a + b - 2)^2}{2} + (c - 1)^2 \ge \sqrt{2}\,|(a + b - 2)(1 - c)| \ge \sqrt{2}(a + b - 2)(1 - c)$. $\blacksquare$

---

### Bài tập

1. *(IRAN 2002)* Cho $a, b, c > 0$ thỏa mãn $a^2 + b^2 + c^2 + abc = 4$. Chứng minh $a + b + c \le 3$.
2. *(MOSKVA 2000)* Cho $a, b, c > 0$ thỏa mãn $abc = 1$. Chứng minh $a^2 + b^2 + c^2 + a + b + c \ge 2(ab + bc + ca)$.
3. Cho $a, b, c > 0$ sao cho $abc = 1$. Chứng minh $\dfrac{1}{(1 + a)^2} + \dfrac{1}{(1 + b)^2} + \dfrac{1}{(1 + c)^2} + \dfrac{1}{ab + bc + ca + 1} \ge 1$.
4. *(VMO 2006)* Cho $a, b, c > 0$ sao cho $abc = 1$. Chứng minh $\dfrac{1}{a^2} + \dfrac{1}{b^2} + \dfrac{1}{c^2} + 3 \ge 2(a + b + c)$.
5. Cho $a, b, c > 0$. Chứng minh $\dfrac{a}{b} + \dfrac{b}{c} + \dfrac{c}{a} + \dfrac{6abc}{ab^2 + bc^2 + ca^2} \ge 5$.
6. Cho $x, y, z > 0$ sao cho $x + y + z + 1 = 4xyz$. Chứng minh $xy + yz + zx \ge x + y + z$.
7. *(VMO 1996)* Cho $a, b, c \ge 0$ thỏa mãn $ab + bc + ca + abc = 4$. Chứng minh $a + b + c \ge ab + bc + ca$.
8. Cho $a, b, c > 0$. Chứng minh $\sqrt{\dfrac{a}{b} + \dfrac{b}{c} + \dfrac{c}{a} - 2} + \dfrac{8abc}{(a + b)(b + c)(c + a)} \ge 2$.
9. Cho $a, b, c > 0$ sao cho $a^2 + b^2 + c^2 + abc = 4$. Chứng minh $a + b + c + \dfrac{1}{4}\min\{(a - b)^2, (b - c)^2, (c - a)^2\} \le 3$.
10. Cho $a, b, c > 0$. Chứng minh $\left(\dfrac{a}{2a + b}\right)^3 + \left(\dfrac{b}{2b + c}\right)^3 + \left(\dfrac{c}{2c + a}\right)^3 \ge \dfrac{1}{9}$.
11. Cho $a, b, c > 0$. Chứng minh

$$\left(a + \frac{1}{b} - 1\right)\left(b + \frac{1}{c} - 1\right) + \left(b + \frac{1}{c} - 1\right)\left(c + \frac{1}{a} - 1\right) + \left(c + \frac{1}{a} - 1\right)\left(a + \frac{1}{b} - 1\right) \ge 3.$$
