---
layout: thtt_article
title: "Phát triển năng lực cho học sinh thông qua việc khai thác, phát triển một bài toán bất đẳng thức"
slug: "phat-trien-nang-luc-cho-hoc-sinh-thong-qua-bai-toan-bat-dang-thuc"
section: "Diễn đàn dạy học toán"
author: "Nguyễn Tiên Tiến (GV THPT Gia Viễn B, Ninh Bình)"
issue: 580
month: 10
year: 2025
magazine_pages: "10–16"
pages: "10–16"
lang: vi
permalink: /thtt/580/phat-trien-nang-luc-cho-hoc-sinh-thong-qua-bai-toan-bat-dang-thuc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/580/photos/sec-dien-dan.webp' | relative_url }}" alt="Chuyên mục Diễn đàn dạy học toán">
</figure>

Trong dạy học và bồi dưỡng học sinh giỏi, việc lựa chọn một bài toán điển hình có nhiều hướng giải rồi khai thác, phát triển từ giả thiết, kết luận và kỹ thuật giải giúp phát triển mạnh mẽ năng lực tư duy toán học của học sinh.

## I. Bài toán mở đầu

*Cho $$a, b, c$$ là các số thực dương thỏa mãn $$\frac{1}{1 + a} + \frac{1}{1 + b} + \frac{1}{1 + c} = 2$$. Chứng minh $$abc \le \frac{1}{8}$$.* *(Đề TS lớp 10 chuyên Toán Bình Định 2021–2022.)*

**Lời giải 1 (AM–GM trực tiếp).** Từ giả thiết suy ra $$\frac{1}{1 + a} = \frac{b}{1 + b} + \frac{c}{1 + c} \ge 2\sqrt{\frac{bc}{(1 + b)(1 + c)}}$$. Thiết lập hai bất đẳng thức tương tự rồi nhân vế theo vế:

$$\frac{1}{(1 + a)(1 + b)(1 + c)} \ge \frac{8abc}{(1 + a)(1 + b)(1 + c)} \Rightarrow abc \le \frac{1}{8}.$$

Đẳng thức xảy ra khi $$a = b = c = \frac{1}{2}$$.

**Lời giải 2 (Đưa về đa thức).** Giả thiết tương đương $$2abc + ab + bc + ca = 1$$. Dùng $$ab + bc + ca \ge 3\sqrt[3]{a^2 b^2 c^2}$$ và đặt $$t = \sqrt[3]{abc} > 0$$, ta có:

$$2t^3 + 3t^2 - 1 \le 0 \Leftrightarrow (t + 1)^2(2t - 1) \le 0 \Leftrightarrow t \le \frac{1}{2} \Rightarrow abc \le \frac{1}{8}.$$

**Lời giải 3 (Đổi biến tam giác).** Đặt $$\frac{1}{1 + a} = \frac{2x}{x + y + z}$$ (tương tự cho $$b, c$$ với $$x, y, z > 0$$), suy ra $$a = \frac{y + z - x}{2x}$$, nên $$x, y, z$$ là ba cạnh tam giác. Khi đó $$abc = \frac{(x + y - z)(y + z - x)(z + x - y)}{8xyz} \le \frac{1}{8}$$ vì $$(x + y - z)(y + z - x) = y^2 - (x - z)^2 \le y^2$$.

**Lời giải 4 (Đổi biến phân thức).** Đặt $$\frac{1}{1 + a} = \frac{m + n}{m + n + p}$$ (tương tự cho $$b, c$$ với $$m, n, p > 0$$), suy ra $$a = \frac{p}{m + n}$$, nên $$abc = \frac{mnp}{(m + n)(n + p)(p + m)} \le \frac{1}{8}$$ theo AM–GM.

## II. Khai thác và phát triển bài toán

### 1. Khai thác từ giả thiết và kết luận

- **Bài 1–4 (Biến đổi hình thức):** Bài toán mở đầu có thể phát biểu thành tìm GTLN của $$P = abc$$ dưới điều kiện $$\frac{1}{1 + a} + \frac{1}{1 + b} + \frac{1}{1 + c} = 2$$ (hay $$\ge 2$$, hoặc $$2abc + ab + bc + ca = 1$$).
- **Bài 5 (Bài toán đảo):** *Cho $$a, b, c > 0$$ thỏa mãn $$abc = \frac{1}{8}$$. Chứng minh $$\frac{1}{1 + a} + \frac{1}{1 + b} + \frac{1}{1 + c} \le 2$$.*
  *HD:* Quy đồng được $$\sum \frac{1}{1 + a} = 1 + \frac{15 + 8(a + b + c)}{9 + 8(a + b + c) + 8(ab + bc + ca)} \le 1 + \frac{15 + 8(a + b + c)}{9 + 8(a + b + c) + 6} = 2$$ (vì $$8(ab + bc + ca) \ge 24\sqrt[3]{a^2 b^2 c^2} = 6$$).
- **Bài 6–7 (Đổi biến $$x = 2a, y = 2b, z = 2c$$):** Nếu $$\frac{1}{2 + x} + \frac{1}{2 + y} + \frac{1}{2 + z} = 1$$ thì $$xyz \le 1$$; ngược lại, nếu $$xyz = 1$$ thì $$\sum \frac{1}{2 + x} \le 1$$.

### 2. Khai thác từ lời giải của bài toán

- **Bài 8 (Croatia 2005):** *Cho $$a, b, c > 0$$ thỏa mãn $$\frac{1}{a} + \frac{1}{b} + \frac{1}{c} = 1$$. Chứng minh $$(a - 1)(b - 1)(c - 1) \ge 8$$.*
  *HD:* Cách 1: $$\frac{c - 1}{c} = \frac{1}{a} + \frac{1}{b} \ge \frac{2}{\sqrt{ab}}$$, nhân 3 bất đẳng thức tương tự. Cách 2: Đặt $$x = a - 1, y = b - 1, z = c - 1 > 0$$ đưa về $$xyz = x + y + z + 2 \ge 3\sqrt[3]{xyz} + 2 \Rightarrow xyz \ge 8$$.
- **Bài 9 (TS lớp 10 chuyên Thanh Hóa 2005–2006):** *Cho $$x, y, z > 2$$ thỏa mãn $$\frac{1}{x} + \frac{1}{y} + \frac{1}{z} = 1$$. Chứng minh $$(x - 2)(y - 2)(z - 2) \le 1$$.*
  *HD:* $$\frac{1}{x} = \frac{y - 2}{2y} + \frac{z - 2}{2z} \ge \sqrt{\frac{(y - 2)(z - 2)}{yz}}$$, nhân 3 bất đẳng thức. Hoặc đặt $$a = x - 2$$ đưa về $$t^3 + 3t^2 \le 4 \Rightarrow t \le 1$$.
- **Bài 10:** *Cho $$x, y, z > 1$$ thỏa mãn $$\frac{1}{x} + \frac{1}{y} + \frac{1}{z} \ge 2$$. Tìm GTLN của $$A = (x - 1)(y - 1)(z - 1)$$.*
  *HD:* $$\frac{1}{x} \ge \frac{y - 1}{y} + \frac{z - 1}{z} \ge 2\sqrt{\frac{(y - 1)(z - 1)}{yz}} \Rightarrow A \le \frac{1}{8}$$ (đạt khi $$x = y = z = \frac{3}{2}$$).
- **Bài 11:** *Cho $$a, b, c > 0$$ thỏa mãn $$\frac{1}{1 + a} + \frac{1}{1 + b} + \frac{1}{1 + c} = 2$$. Chứng minh $$(2a + 1)(2b + 1)(2c + 1) \ge 8$$.*
  *HD:* Cách 1: $$\frac{2a + 1}{1 + a} = \frac{1}{1 + b} + \frac{1}{1 + c} \ge \frac{2}{\sqrt{(1 + b)(1 + c)}}$$, nhân 3 vế. Cách 2: Khai triển tương đương $$a + b + c \ge \frac{3}{2}$$, đúng theo Cauchy–Schwarz $$2 = \sum \frac{1}{1 + a} \ge \frac{9}{3 + a + b + c}$$.

### 3. Khai thác từ giả thiết $$2abc + ab + bc + ca = 1$$

Từ điều kiện tương đương $$\frac{1}{1 + a} + \frac{1}{1 + b} + \frac{1}{1 + c} = 2 \Leftrightarrow 2abc + ab + bc + ca = 1$$ ($$a, b, c > 0$$), áp dụng các bất đẳng thức cổ điển ta thu được chuỗi kết quả sau:

- **Bài 12 (AM–GM 3 số):** $$(1 + a)(1 + b)(1 + c) \ge \frac{27}{8}$$.
- **Bài 13 (AM–GM từng cặp):** $$\sqrt{1 + a} + \sqrt{1 + b} + \sqrt{1 + c} \le 2\sqrt{(1 + a)(1 + b)(1 + c)}$$.
- **Bài 14–15 (Bunyakovsky):** $$\frac{1}{\sqrt{1 + a}} + \frac{1}{\sqrt{1 + b}} + \frac{1}{\sqrt{1 + c}} \le \sqrt{6}$$, tương đương $$\sum_{\text{cyc}} \sqrt{(1 + a)(1 + b)} \le \sqrt{6(1 + a)(1 + b)(1 + c)}$$.
- **Bài 16–17 (Iran 1998):** Vì $$\sum \frac{a}{1 + a} = 1$$, áp dụng Bunyakovsky có $$\sqrt{a + b + c + 3} \ge \sqrt{a} + \sqrt{b} + \sqrt{c}$$. Với $$x = a + 1, y = b + 1, z = c + 1 > 1$$ và $$\frac{1}{x} + \frac{1}{y} + \frac{1}{z} = 2$$ ta được $$\sqrt{x + y + z} \ge \sqrt{x - 1} + \sqrt{y - 1} + \sqrt{z - 1}$$.
- **Bài 18 (Schwarz 2 số):** $$\frac{1}{a + b + 2} + \frac{1}{b + c + 2} + \frac{1}{c + a + 2} \le 1$$.
- **Bài 19 (Schwarz 3 số):** $$\frac{1}{2a + b + 3} + \frac{1}{2b + c + 3} + \frac{1}{2c + a + 3} \le \frac{2}{3}$$.
- **Bài 20 (Đánh giá mẫu):** Do $$4a^2 + 5 \ge 4(a + 1)$$, suy ra $$\frac{1}{4a^2 + 5} + \frac{1}{4b^2 + 5} + \frac{1}{4c^2 + 5} \le \frac{1}{2}$$.
- **Bài 21–22 (Đặt ẩn phụ đa thức):** $$ab + bc + ca \ge \frac{3}{4}$$ và $$a + b + c \ge \frac{3}{2}$$.

## III. Bài tập tự luyện

1. *(Latvia 2002)* Cho $$a, b, c, d > 0$$ thỏa mãn $$\sum \frac{1}{1 + a^4} = 1$$. Chứng minh $$abcd \ge 3$$.
2. *(HSG QG Việt Nam 1998)* Cho $$x_1, \ldots, x_n > 0$$ ($$n > 2$$) thỏa mãn $$\sum_{i=1}^n \frac{1}{x_i + 1998} = \frac{1}{1998}$$. Chứng minh $$\frac{\sqrt[n]{x_1 x_2 \cdots x_n}}{n - 1} \ge 1998$$.
3. *(Thanh Hóa 2021–2022)* Cho $$x > \frac{1}{4}, y > \frac{1}{3}, z > \frac{1}{2}$$ thỏa mãn $$\frac{4}{4x + 3} + \frac{3}{3y + 2} + \frac{2}{2z + 1} \ge 2$$. Tìm GTLN của $$Q = (4x - 1)(3y - 1)(2z - 1)$$.
4. Cho $$a, b, c > 0$$ thỏa mãn $$2abc + ab + bc + ca = 1$$. Chứng minh $$\sum_{\text{cyc}} \sqrt{(a + 1)(b + 1)} \ge \frac{9}{2}$$.
5. *(Kiên Giang 2021–2022)* Cho $$x, y, z > 2021$$ thỏa mãn $$\frac{1}{x} + \frac{1}{y} + \frac{1}{z} = \frac{2}{2021}$$. Chứng minh $$\sqrt{x + y + z} \ge \sqrt{x - 2021} + \sqrt{y - 2021} + \sqrt{z - 2021}$$.
6. Cho $$a, b, c > 0$$ thỏa mãn $$abc + ab + bc + ca = 4$$. Chứng minh $$\sum_{\text{cyc}} \frac{1}{a + b + 4} \le \frac{1}{2}$$.
7. Cho $$a, b, c > 0$$ thỏa mãn $$abc + ab + bc + ca = 4$$. Chứng minh $$\sum_{\text{cyc}} \frac{1}{a + 2b + 6} \le \frac{1}{3}$$.
8. Cho $$a, b, c > 2$$ thỏa mãn $$abc = 2(a + b + c)$$. Chứng minh $$(a - 2)(b - 2)(c - 2) \le 18\sqrt{6} - 44$$.
9. Cho $$x, y, z > 1$$ thỏa mãn $$3xyz + xy + yz + zx = 5(x + y + z + 3)$$. Tìm GTLN của $$A = (x - 1)(y - 1)(z - 1)$$.
10. Cho $$x, y, z > 0$$ thỏa mãn $$\sum \frac{1}{1 + x} = 2$$. Chứng minh $$\frac{1}{x} + \frac{1}{y} + \frac{1}{z} \ge 2(x + y + z) + 3$$.
11. *(Mircea Lascu, Marian Tetiva)* Cho $$a, b, c > 0$$ thỏa mãn $$2abc + ab + bc + ca = 1$$. Chứng minh $$\frac{1}{a} + \frac{1}{b} + \frac{1}{c} \ge 4(a + b + c)$$.
