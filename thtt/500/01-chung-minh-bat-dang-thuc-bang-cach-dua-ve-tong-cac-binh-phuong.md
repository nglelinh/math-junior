---
layout: thtt_article
title: "Chứng minh bất đẳng thức bằng cách đưa về tổng các bình phương"
slug: "01-chung-minh-bat-dang-thuc-bang-cach-dua-ve-tong-cac-binh-phuong"
section: "Dành cho Trung học cơ sở"
author: "Mai Văn Năm (GV THCS Khánh Hồng, Yên Khánh, Ninh Bình)"
issue: 500
month: 2
year: 2019
magazine_pages: "1–2, 5"
lang: vi
permalink: /thtt/500/01-chung-minh-bat-dang-thuc-bang-cach-dua-ve-tong-cac-binh-phuong/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/500/photos/sec-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học cơ sở">
</figure>

*Cách giải thì có rất nhiều — Tìm thêm cách mới là điều rất vui.*

Trong số 440 (T2/2014 — Tạp chí Toán học và Tuổi trẻ) mục *"Bất đẳng thức nhỏ và công hiệu to"* của tác giả *Vũ Quang Minh* đã đưa ra cách chứng minh một số bất đẳng thức ba biến nhờ việc áp dụng bất đẳng thức cơ bản $a^3 + b^3 \ge a^2 b + ab^2$. Trong quá trình tìm tòi lời giải, chúng tôi cũng hướng tới một cách chứng minh khá đơn giản bằng cách đưa về tổng các bình phương ($A^2 + m + B^2 + n + C^2 + p$ với $m + n + p = 0$); đây cũng là cách khá thú vị trong các bài toán bất đẳng thức có ba biến đối xứng hoán vị vòng quanh. Xin lấy lại các thí dụ trong bài báo đó nhưng với cách giải khác, chỉ cần vận dụng các hằng đẳng thức và một số kỹ thuật biến đổi.

### Bài toán 1
*Cho $a, b, c$ là các số thực dương. Chứng minh rằng:*
$$\frac{a^3}{a^2 + ab + b^2} + \frac{b^3}{b^2 + bc + c^2} + \frac{c^3}{c^2 + ca + a^2} \ge \frac{a + b + c}{3}. \quad (1)$$

**Lời giải.** Bất đẳng thức $(1)$ tương đương với:
$$\left(\frac{a^3}{a^2 + ab + b^2} - \frac{a}{3}\right) + \left(\frac{b^3}{b^2 + bc + c^2} - \frac{b}{3}\right) + \left(\frac{c^3}{c^2 + ac + a^2} - \frac{c}{3}\right) \ge 0.$$

Xét hiệu:
$$\begin{aligned}
\frac{a^3}{a^2 + ab + b^2} - \frac{a}{3} &= \frac{2a^3 - a^2 b - ab^2}{3(a^2 + ab + b^2)} \\
&= \frac{a^3 - b^3}{3(a^2 + ab + b^2)} + \frac{a^3 + b^3 - a^2 b - ab^2}{3(a^2 + ab + b^2)} \\
&= \frac{a - b}{3} + \frac{(a + b)(a - b)^2}{3(a^2 + ab + b^2)}.
\end{aligned}$$

Tương tự có:
$$\frac{b^3}{b^2 + cb + c^2} - \frac{b}{3} = \frac{b - c}{3} + \frac{(b + c)(b - c)^2}{3(b^2 + bc + c^2)};$$
$$\frac{c^3}{c^2 + ca + a^2} - \frac{c}{3} = \frac{c - a}{3} + \frac{(c + a)(c - a)^2}{3(c^2 + ca + a^2)}.$$

Cộng lại ta có:
$$\frac{(a + b)(a - b)^2}{3(a^2 + ab + b^2)} + \frac{(b + c)(b - c)^2}{3(b^2 + bc + c^2)} + \frac{(c + a)(c - a)^2}{3(c^2 + ca + a^2)} \ge 0.$$

Bất đẳng thức này luôn đúng, ta có điều phải chứng minh. Đẳng thức xảy ra khi $a = b = c$.

*Nhận xét.* Mặc dù các hiệu $a - b$, $b - c$, $c - a$ chưa chắc đã không âm, nhưng tổng $3$ hiệu đó bằng $0$.

---

### Bài toán 2
*Cho $a, b, c$ là các số thực dương. Chứng minh rằng:*
$$\frac{3a^3 + 7b^3}{2a + 3b} + \frac{3b^3 + 7c^3}{2b + 3c} + \frac{3c^3 + 7a^3}{2c + 3a} \ge 3(a^2 + b^2 + c^2) - (ab + bc + ca). \quad (2)$$

**Lời giải.** Bất đẳng thức $(2)$ tương đương với:
$$\left(\frac{3a^3 + 7b^3}{2a + 3b} - 3b^2 + ab\right) + \left(\frac{3b^3 + 7c^3}{2b + 3c} - 3c^2 + bc\right) + \left(\frac{3c^3 + 7a^3}{2c + 3a} - 3a^2 + ac\right) \ge 0.$$

Xét:
$$\frac{3a^3 + 7b^3}{2a + 3b} - 3b^2 + ab = \frac{(3a + 2b)(a^2 - b^2)}{2a + 3b} = a^2 - b^2 + \frac{(a + b)(a - b)^2}{2a + 3b}.$$

Tương tự:
$$\frac{3b^3 + 7c^3}{2b + 3c} - 3c^2 + bc = b^2 - c^2 + \frac{(b + c)(b - c)^2}{2b + 3c};$$
$$\frac{3c^3 + 7a^3}{2c + 3a} - 3a^2 + ac = c^2 - a^2 + \frac{(c + a)(c - a)^2}{2c + 3a}.$$

Cộng lại ta có:
$$\frac{(a + b)(a - b)^2}{2a + 3b} + \frac{(b + c)(b - c)^2}{2b + 3c} + \frac{(c + a)(c - a)^2}{2c + 3a} \ge 0.$$

Đẳng thức xảy ra khi $a = b = c$.

---

### Bài toán 3
*Cho $a, b, c$ là các số thực dương. Chứng minh rằng:*
$$\frac{19b^3 - a^3}{ab + 5b^2} + \frac{19c^3 - b^3}{bc + 5c^2} + \frac{19a^3 - c^3}{ca + 5a^2} \le 3(a + b + c). \quad (3)$$

**Lời giải.** Bất đẳng thức $(3)$ tương đương với:
$$\left(3b - \frac{19b^3 - a^3}{ab + 5b^2}\right) + \left(3c - \frac{19c^3 - b^3}{cb + 5c^2}\right) + \left(3a - \frac{19a^3 - c^3}{ac + 5a^2}\right) \ge 0.$$

Xét hiệu:
$$3b - \frac{19b^3 - a^3}{ab + 5b^2} = \frac{3ab^2 - 4b^3 + a^3}{ab + 5b^2} = \frac{(a + b)(a - b)^2}{ab + 5b^2} + a - b.$$

Tương tự:
$$3c - \frac{19c^3 - b^3}{cb + 5c^2} = \frac{(b + c)(b - c)^2}{bc + 5c^2} + b - c;$$
$$3a - \frac{19a^3 - c^3}{ca + 5a^2} = \frac{(c + a)(c - a)^2}{ca + 5a^2} + c - a.$$

Cộng lại ta có:
$$\frac{(a + b)(a - b)^2}{ab + 5b^2} + \frac{(b + c)(b - c)^2}{bc + 5c^2} + \frac{(c + a)(c - a)^2}{ca + 5a^2} \ge 0.$$

Đẳng thức xảy ra khi $a = b = c$.

---

### Bài toán 4
*Cho $a, b, c$ là các số thực dương. Chứng minh rằng:*
$$\frac{4a^3 + 5b^3 - 3a^2 b + 10ab^2}{3a + b} + \frac{4b^3 + 5c^3 - 3b^2 c + 10bc^2}{3b + c} + \frac{4c^3 + 5a^3 - 3c^2 a + 10ca^2}{3c + a} \ge 5(a^2 + b^2 + c^2) - (ab + bc + ca). \quad (4)$$

**Lời giải.** Xét hiệu:
$$\frac{4a^3 + 5b^3 - 3a^2 b + 10ab^2}{3a + b} - 5a^2 + ab = \frac{5b^3 - 5a^2 b + 11ab^2 - 11a^3}{3a + b} = \frac{(b + a)(b - a)^2}{3a + b} + 4(b^2 - a^2).$$

Tương tự:
$$\frac{4b^3 + 5c^3 - 3b^2 c + 10bc^2}{3b + c} - 5b^2 + bc = \frac{(c + b)(c - b)^2}{3b + c} + 4(c^2 - b^2);$$
$$\frac{4c^3 + 5a^3 - 3c^2 a + 10ca^2}{3c + a} - 5c^2 + ac = \frac{(a + c)(a - c)^2}{3c + a} + 4(a^2 - c^2).$$

Cộng lại ta có:
$$\frac{(b + a)(b - a)^2}{3a + b} + \frac{(c + b)(c - b)^2}{3b + c} + \frac{(a + c)(a - c)^2}{3c + a} \ge 0.$$

Đẳng thức xảy ra khi $a = b = c$.

---

### Bài toán 5
*Với $a, b, c$ là các số thực dương thỏa mãn $a + b + c = 3$. Chứng minh rằng:*
$$\frac{a^2}{a + b} + \frac{b^2}{b + c} + \frac{c^2}{c + a} \ge \frac{3}{2}. \quad (5)$$

**Lời giải.** Bất đẳng thức $(5)$ tương đương:
$$\frac{a^2}{a + b} + \frac{b^2}{b + c} + \frac{c^2}{c + a} \ge \frac{a + b + c}{2} \iff \left(\frac{a^2}{a + b} - \frac{a + b}{4}\right) + \left(\frac{b^2}{b + c} - \frac{b + c}{4}\right) + \left(\frac{c^2}{c + a} - \frac{c + a}{4}\right) \ge 0.$$

Xét hiệu:
$$\frac{a^2}{a + b} - \frac{a + b}{4} = \frac{3a^2 - 2ab - b^2}{4(a + b)} = \frac{(a - b)^2}{4(a + b)} + \frac{a - b}{2}.$$

Tương tự:
$$\frac{b^2}{b + c} - \frac{b + c}{4} = \frac{(b - c)^2}{4(b + c)} + \frac{b - c}{2}; \qquad \frac{c^2}{c + a} - \frac{c + a}{4} = \frac{(c - a)^2}{4(c + a)} + \frac{c - a}{2}.$$

Cộng lại ta có:
$$\frac{(a - b)^2}{4(a + b)} + \frac{(b - c)^2}{4(b + c)} + \frac{(c - a)^2}{4(c + a)} \ge 0.$$

Đẳng thức xảy ra khi $a = b = c = 1$.

---

### Bài toán 6
*Cho $a, b, c$ là các số thực dương. Chứng minh rằng:*
$$\frac{a}{b + c} + \frac{b}{c + a} + \frac{c}{a + b} \ge \frac{3}{2}. \quad (6)$$

**Lời giải.** Bất đẳng thức $(6)$ tương đương với:
$$\frac{1}{2}\left(\frac{a}{b + c} + \frac{b}{c + a} - 1\right) + \frac{1}{2}\left(\frac{b}{c + a} + \frac{c}{a + b} - 1\right) + \frac{1}{2}\left(\frac{c}{a + b} + \frac{a}{b + c} - 1\right) \ge 0$$
$$\iff \frac{1}{2}\cdot\frac{(a - b)^2 + ab - c^2}{(b + c)(c + a)} + \frac{1}{2}\cdot\frac{(b - c)^2 + bc - a^2}{(c + a)(a + b)} + \frac{1}{2}\cdot\frac{(c - a)^2 + ca - b^2}{(a + b)(b + c)} \ge 0$$
$$\iff \frac{(a - b)^2}{2(b + c)(c + a)} + \frac{(b - c)^2}{2(c + a)(a + b)} + \frac{(c - a)^2}{2(a + b)(b + c)} \ge 0$$
$$\left(\text{do }\frac{ab - c^2}{2(b + c)(c + a)} + \frac{bc - a^2}{2(c + a)(a + b)} + \frac{ca - b^2}{2(a + b)(b + c)} = 0\right).$$

Đơn giản nhưng thú vị đó là điều chúng tôi thích ở phương pháp này. Các bài toán trên chắc sẽ còn nhiều phương pháp chứng minh khác. Hy vọng các bạn tìm ra cách chứng minh đơn giản và phù hợp hơn góp phần làm "đẹp" thêm cho Toán học. Để kết thúc mời các bạn cùng luyện qua một số bài tập sau:

---

### Bài tập tự luyện

1. Cho các số thực $a, b, c$ thỏa mãn $a^2 + b^2 + c^2 = 1$. Chứng minh rằng:
$$\frac{a}{b^2 + c^2} + \frac{b}{c^2 + a^2} + \frac{c}{a^2 + b^2} \ge \frac{3\sqrt{3}}{2}.$$

2. Cho $a, b, c$ là các số thực dương. Chứng minh rằng:
$$\frac{21a^3 - b^3}{ab + 3a^2} + \frac{21b^3 - c^3}{bc + 3b^2} + \frac{21c^3 - a^3}{ca + 3c^2} \le 5(a + b + c).$$

3. Cho $a, b, c$ là các số thực dương. Chứng minh rằng:
$$\frac{a^3}{2a^2 - ab + 2b^2} + \frac{b^3}{2b^2 - bc + 2c^2} + \frac{c^3}{2c^2 - ca + 2a^2} \ge \frac{a + b + c}{3}.$$
