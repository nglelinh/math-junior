---
layout: thtt_article
title: "Nhiều cách giải cho một bài toán (Bài toán 64 & Bài toán 66)"
slug: "12-nhieu-cach-giai-cho-mot-bai-toan-64"
section: "Nhiều cách giải cho một bài toán"
author: "Đào Văn Nam – Lê Mai – Dương Văn Sơn"
issue: 544
month: 10
year: 2022
magazine_pages: "42–43"
pages: "42–43"
lang: vi
permalink: /thtt/544/12-nhieu-cach-giai-cho-mot-bai-toan-64/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/544/photos/sec-nhieu-cach-giai.webp' | relative_url }}" alt="Chuyên mục Nhiều cách giải cho một bài toán">
</figure>

### Giải bài toán 64

**BÀI TOÁN 64.** *Cho $a, b, c$ là ba số thực dương. Chứng minh rằng*
$$\frac{a^2}{a^2 + b^2 + c^2 + 3bc} + \frac{b^2}{a^2 + b^2 + c^2 + 3ca} + \frac{c^2}{a^2 + b^2 + c^2 + 3ab} \ge \frac{1}{2}.$$

#### Cách 1
Đặt vế trái của BĐT là $A$. Ta có:
$$A = \frac{a^4}{a^4 + a^2 b^2 + a^2 c^2 + 3a^2 bc} + \frac{b^4}{a^2 b^2 + b^4 + b^2 c^2 + 3ab^2 c} + \frac{c^4}{a^2 c^2 + b^2 c^2 + c^4 + 3abc^2}.$$
Theo BĐT Schwarz thì
$$A \ge \frac{(a^2 + b^2 + c^2)^2}{a^4 + b^4 + c^4 + 2a^2 b^2 + 2b^2 c^2 + 2c^2 a^2 + 3a^2 bc + 3ab^2 c + 3abc^2}.$$
Đến đây bài toán sẽ được chứng minh nếu chứng minh được
$$\frac{(a^2 + b^2 + c^2)^2}{a^4 + b^4 + c^4 + 2a^2 b^2 + 2b^2 c^2 + 2c^2 a^2 + 3a^2 bc + 3ab^2 c + 3abc^2} \ge \frac{1}{2}$$
$$\Leftrightarrow a^4 + b^4 + c^4 + 2a^2 b^2 + 2b^2 c^2 + 2c^2 a^2 \ge 3abc(a + b + c) \quad (1).$$
Bây giờ áp dụng bất đẳng thức đúng $x^2 + y^2 + z^2 \ge xy + yz + zx$ ta có:
$$a^4 + b^4 + c^4 \ge a^2 b^2 + b^2 c^2 + c^2 a^2 \ge abc(a + b + c).$$
Vậy BĐT $(1)$ được chứng minh. Do đó $A \ge \dfrac{1}{2}$. Dấu đẳng thức xảy ra khi và chỉ khi $a = b = c$.

#### Cách 2
Sử dụng BĐT Cauchy cho hai số dương để đánh giá $bc, ca, ab$ ở mẫu của $A$ ta được:
$$A \ge \frac{a^2}{a^2 + b^2 + c^2 + \frac{3}{2}(b^2 + c^2)} + \frac{b^2}{a^2 + b^2 + c^2 + \frac{3}{2}(c^2 + a^2)} + \frac{c^2}{a^2 + b^2 + c^2 + \frac{3}{2}(a^2 + b^2)}$$
$$\Leftrightarrow A \ge \frac{2a^2}{2a^2 + 5b^2 + 5c^2} + \frac{2b^2}{5a^2 + 2b^2 + 5c^2} + \frac{2c^2}{5a^2 + 5b^2 + 2c^2}$$
$$\Leftrightarrow \frac{A}{2} \ge \frac{a^4}{2a^4 + 5a^2 b^2 + 5a^2 c^2} + \frac{b^4}{5b^2 a^2 + 2b^4 + 5b^2 c^2} + \frac{c^4}{5c^2 a^2 + 5c^2 b^2 + 2c^4} \quad (2).$$
Theo bất đẳng thức Schwarz thì
$$\mathrm{VP}(2) \ge \frac{(a^2 + b^2 + c^2)^2}{2(a^4 + b^4 + c^4) + 10(a^2 b^2 + b^2 c^2 + c^2 a^2)}.$$
Ta chứng minh:
$$\frac{(a^2 + b^2 + c^2)^2}{2(a^4 + b^4 + c^4) + 10(a^2 b^2 + b^2 c^2 + c^2 a^2)} \ge \frac{1}{4} \Leftrightarrow a^4 + b^4 + c^4 \ge a^2 b^2 + b^2 c^2 + c^2 a^2$$
$$\Leftrightarrow (a^2 - b^2)^2 + (b^2 - c^2)^2 + (c^2 - a^2)^2 \ge 0.$$
Bất đẳng thức này hiển nhiên đúng. Vậy $\mathrm{VP}(2) \ge \dfrac{1}{4} \Rightarrow \dfrac{A}{2} \ge \dfrac{1}{4} \Leftrightarrow A \ge \dfrac{1}{2}$.

#### Cách 3
Theo bất đẳng thức Cauchy cho hai số dương ta được:
$$\frac{a^2}{a^2 + b^2 + c^2 + 3bc} \ge \frac{a^2}{a^2 + b^2 + c^2 + \frac{3}{2}(b^2 + c^2)} = \frac{2a^2}{2a^2 + 5b^2 + 5c^2}.$$
Ta có:
$$\left(\frac{3a^2}{2a^2 + 5b^2 + 5c^2} - \frac{1}{4}\right)^2 \ge 0 \Leftrightarrow \frac{3a^2}{2a^2 + 5b^2 + 5c^2} \ge \frac{\frac{3}{2} \cdot \frac{3a^2}{2a^2 + 5b^2 + 5c^2} - \left(\frac{1}{4}\right)^2}{\frac{3a^2}{2a^2 + 5b^2 + 5c^2} + 1}$$
$$\Leftrightarrow \frac{3a^2}{2a^2 + 5b^2 + 5c^2} \ge \frac{14a^2 - b^2 - c^2}{16(a^2 + b^2 + c^2)} \Leftrightarrow \frac{2a^2}{2a^2 + 5b^2 + 5c^2} \ge \frac{14a^2 - b^2 - c^2}{24(a^2 + b^2 + c^2)}$$
$$\Rightarrow \frac{a^2}{a^2 + b^2 + c^2 + 3bc} \ge \frac{14a^2 - b^2 - c^2}{24(a^2 + b^2 + c^2)} \quad (3).$$
Một cách tương tự ta cũng có:
$$\frac{b^2}{a^2 + b^2 + c^2 + 3ca} \ge \frac{14b^2 - c^2 - a^2}{24(a^2 + b^2 + c^2)} \quad (4); \qquad \frac{c^2}{a^2 + b^2 + c^2 + 3ab} \ge \frac{14c^2 - a^2 - b^2}{24(a^2 + b^2 + c^2)} \quad (5).$$
Cộng vế với vế $(3), (4), (5)$ sẽ được:
$$\frac{a^2}{a^2 + b^2 + c^2 + 3bc} + \frac{b^2}{a^2 + b^2 + c^2 + 3ca} + \frac{c^2}{a^2 + b^2 + c^2 + 3ab} \ge \frac{1}{2}.$$

#### Cách 4
BĐT ở đề ra tương đương với BĐT sau:
$$\frac{5a^2 - b^2 - c^2 - 3bc}{6(a^2 + b^2 + c^2 + 3bc)} + \frac{5b^2 - c^2 - a^2 - 3ca}{6(a^2 + b^2 + c^2 + 3ca)} + \frac{5c^2 - a^2 - b^2 - 3ab}{6(a^2 + b^2 + c^2 + 3ab)} \ge 0$$
$$\Leftrightarrow \frac{5a^2 - b^2 - c^2 - 3bc}{a^2 + b^2 + c^2 + 3bc} + \frac{5b^2 - c^2 - a^2 - 3ca}{a^2 + b^2 + c^2 + 3ca} + \frac{5c^2 - a^2 - b^2 - 3ab}{a^2 + b^2 + c^2 + 3ab} \ge 0 \quad (6).$$
BĐT ở đề ra và BĐT $(6)$ đều là các BĐT đối xứng. Không mất tính tổng quát giả sử $a \ge b \ge c > 0$, khi đó:
$$\begin{cases} 5a^2 - b^2 - c^2 - 3bc \ge 0 \ge 5c^2 - a^2 - b^2 - 3ab \\ 0 < a^2 + b^2 + c^2 + 3bc \le a^2 + b^2 + c^2 + 3ca \le a^2 + b^2 + c^2 + 3ab \end{cases}$$
Suy ra:
$$\frac{5a^2 - b^2 - c^2 - 3bc}{a^2 + b^2 + c^2 + 3bc} \ge \frac{5a^2 - b^2 - c^2 - 3bc}{a^2 + b^2 + c^2 + 3ca} \quad (7);$$
$$\frac{5b^2 - c^2 - a^2 - 3ca}{a^2 + b^2 + c^2 + 3ca} = \frac{5b^2 - c^2 - a^2 - 3ca}{a^2 + b^2 + c^2 + 3ca} \quad (8);$$
$$\frac{5c^2 - a^2 - b^2 - 3ab}{a^2 + b^2 + c^2 + 3ab} \ge \frac{5c^2 - a^2 - b^2 - 3ab}{a^2 + b^2 + c^2 + 3ca} \quad (9).$$
Cộng theo vế $(7), (8), (9)$ và rút gọn sẽ được:
$$\mathrm{VT}(6) \ge \frac{3(a^2 + b^2 + c^2 - ab - bc - ca)}{a^2 + b^2 + c^2 + 3ca}.$$
Nhưng $a^2 + b^2 + c^2 - ab - bc - ca \ge 0$ là bất đẳng thức đúng quen thuộc, nên $\mathrm{VT}(6) \ge 0$. Vậy bất đẳng thức được chứng minh.

*Đào Văn Nam (GV THPT Phương Nam, Q. Hoàng Mai, Hà Nội)*

*Nhận xét.* Bạn Nguyễn Hùng Cường (xã Nhơn Mỹ, TX. An Nhơn, Bình Định) đóng góp 3 cách giải. Trong đó hai cách tương tự như cách 1 và cách 2 của bạn Đào Văn Nam; cách thứ 3 sử dụng BĐT Chebyshev cho hai dãy đơn điệu cùng chiều $\{a^2, b^2, c^2\}$ và $\left\{\dfrac{1}{a^2 + b^2 + c^2 + 3bc},\ \dfrac{1}{a^2 + b^2 + c^2 + 3ca},\ \dfrac{1}{a^2 + b^2 + c^2 + 3ab}\right\}$ và BĐT quen thuộc $(x + y + z)\left(\dfrac{1}{x} + \dfrac{1}{y} + \dfrac{1}{z}\right) \ge 9\ (\forall x, y, z > 0)$. Xin hoan nghênh bạn.

*Lê Mai (Hà Nội)*

---

### Đề bài toán 66

*Mời các bạn gửi lời giải BÀI TOÁN 66 dưới đây về Tòa soạn Tạp chí TH&TT trước ngày 30.11.2022.*

**BÀI TOÁN 66.** *Xác định số thực $M$ nhỏ nhất sao cho bất đẳng thức*
$$\left| ab(a^2 - b^2) + bc(b^2 - c^2) + ca(c^2 - a^2) \right| \le M (a^2 + b^2 + c^2)^2$$
*được thỏa mãn với mọi số thực $a, b, c$.*

*Dương Văn Sơn (GV THPT Kim Liên, Nam Đàn, Nghệ An)*
