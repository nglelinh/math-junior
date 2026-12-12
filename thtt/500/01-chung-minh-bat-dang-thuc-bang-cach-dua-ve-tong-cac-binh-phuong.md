---
layout: thtt_article
title: "Chứng minh bất đẳng thức bằng cách đưa về tổng các bình phương"
slug: 01-chung-minh-bat-dang-thuc-bang-cach-dua-ve-tong-cac-binh-phuong
section: "Dành cho Trung học Cơ sở"
author: "Mai Văn Năm (GV THCS Khánh Hồng, Yên Khánh, Ninh Bình)"
issue: 500
month: "02"
year: 2019
magazine_pages: "1–2, 5"
pages: [3, 4, 7]
lang: vi
permalink: /thtt/500/01-chung-minh-bat-dang-thuc-bang-cach-dua-ve-tong-cac-binh-phuong/
---

<figure class="thtt-fig">
<img src="{{ '/public/thtt/500/photos/header-thcs.webp' | relative_url }}" alt="Mục Dành cho Trung học Cơ sở">
</figure>

*Cách giải thì có rất nhiều / Tìm thêm cách mới là điều rất vui*

Trong số 440 (T2/2014 – Tạp chí Toán học và Tuổi trẻ) mục *"Bất đẳng thức nhỏ và công hiệu to"* của tác giả *Vũ Quang Minh* đã đưa ra cách chứng minh một số bất đẳng thức ba biến nhờ việc áp dụng bất đẳng thức cơ bản $a^3 + b^3 \ge a^2 b + ab^2$. Trong quá trình tìm tòi lời giải, chúng tôi hướng tới cách chứng minh đưa về tổng các bình phương ($A^2 + m + B^2 + n + C^2 + p$ với $m + n + p = 0$) cho các bất đẳng thức ba biến hoán vị vòng quanh.

**Bài toán 1.** *Cho $a, b, c$ là các số thực dương. Chứng minh rằng:*

$$\frac{a^3}{a^2 + ab + b^2} + \frac{b^3}{b^2 + bc + c^2} + \frac{c^3}{c^2 + ca + a^2} \ge \frac{a+b+c}{3}. \qquad (1)$$

**Lời giải.** Xét hiệu:

$$\frac{a^3}{a^2 + ab + b^2} - \frac{a}{3} = \frac{2a^3 - a^2 b - ab^2}{3(a^2+ab+b^2)} = \frac{a^3 - b^3}{3(a^2+ab+b^2)} + \frac{a^3 + b^3 - a^2 b - ab^2}{3(a^2+ab+b^2)} = \frac{a-b}{3} + \frac{(a+b)(a-b)^2}{3(a^2+ab+b^2)}.$$

Viết hai đẳng thức tương tự cho $b, c$ rồi cộng lại, tổng $\dfrac{a-b}{3} + \dfrac{b-c}{3} + \dfrac{c-a}{3} = 0$, ta được

$$\frac{(a+b)(a-b)^2}{3(a^2+ab+b^2)} + \frac{(b+c)(b-c)^2}{3(b^2+bc+c^2)} + \frac{(c+a)(c-a)^2}{3(c^2+ca+a^2)} \ge 0.$$

BĐT luôn đúng. Đẳng thức xảy ra khi $a = b = c$.

**Bài toán 2.** *Cho $a, b, c > 0$. Chứng minh rằng:*

$$\frac{3a^3 + 7b^3}{2a + 3b} + \frac{3b^3 + 7c^3}{2b + 3c} + \frac{3c^3 + 7a^3}{2c + 3a} \ge 3(a^2 + b^2 + c^2) - (ab + bc + ca). \qquad (2)$$

**Lời giải.** Xét hiệu:

$$\frac{3a^3 + 7b^3}{2a + 3b} - 3b^2 + ab = \frac{(3a + 2b)(a^2 - b^2)}{2a + 3b} = a^2 - b^2 + \frac{(a+b)(a-b)^2}{2a + 3b}.$$

Tương tự cho hai phân thức còn lại rồi cộng lại ta được

$$\frac{(a+b)(a-b)^2}{2a + 3b} + \frac{(b+c)(b-c)^2}{2b + 3c} + \frac{(c+a)(c-a)^2}{2c + 3a} \ge 0.$$

Đẳng thức xảy ra khi $a = b = c$.

**Bài toán 3.** *Cho $a, b, c > 0$. Chứng minh rằng:*

$$\frac{19b^3 - a^3}{ab + 5b^2} + \frac{19c^3 - b^3}{bc + 5c^2} + \frac{19a^3 - c^3}{ca + 5a^2} \le 3(a + b + c). \qquad (3)$$

**Lời giải.** Xét hiệu:

$$3b - \frac{19b^3 - a^3}{ab + 5b^2} = \frac{3ab^2 - 4b^3 + a^3}{ab + 5b^2} = \frac{(a+b)(a-b)^2}{ab + 5b^2} + a - b.$$

Cộng ba đẳng thức hoán vị tương tự ta được

$$\frac{(a+b)(a-b)^2}{ab + 5b^2} + \frac{(b+c)(b-c)^2}{bc + 5c^2} + \frac{(c+a)(c-a)^2}{ca + 5a^2} \ge 0.$$

Đẳng thức xảy ra khi $a = b = c$.

**Bài toán 4.** *Cho $a, b, c > 0$. Chứng minh rằng:*

$$\frac{4a^3+5b^3-3a^2b+10ab^2}{3a+b} + \frac{4b^3+5c^3-3b^2c+10bc^2}{3b+c} + \frac{4c^3+5a^3-3c^2a+10ca^2}{3c+a} \ge 5(a^2+b^2+c^2) - (ab+bc+ca). \qquad (4)$$

**Lời giải.** Xét hiệu:

$$\frac{4a^3+5b^3-3a^2b+10ab^2}{3a+b} - 5a^2 + ab = \frac{(b+a)(b-a)^2}{3a+b} + 4(b^2 - a^2).$$

Cộng ba đẳng thức tương tự được $\sum_{\text{cyc}} \dfrac{(b+a)(b-a)^2}{3a+b} \ge 0$. Đẳng thức xảy ra khi $a = b = c$.

**Bài toán 5.** *Với $a, b, c > 0$ thỏa mãn $a + b + c = 3$. Chứng minh rằng:*

$$\frac{a^2}{a+b} + \frac{b^2}{b+c} + \frac{c^2}{c+a} \ge \frac{3}{2}. \qquad (5)$$

**Lời giải.** Viết lại $\dfrac{a^2}{a+b} + \dfrac{b^2}{b+c} + \dfrac{c^2}{c+a} \ge \dfrac{a+b+c}{2}$. Xét hiệu:

$$\frac{a^2}{a+b} - \frac{a+b}{4} = \frac{3a^2 - 2ab - b^2}{4(a+b)} = \frac{(a-b)^2}{4(a+b)} + \frac{a-b}{2}.$$

Cộng ba đẳng thức tương tự được $\dfrac{(a-b)^2}{4(a+b)} + \dfrac{(b-c)^2}{4(b+c)} + \dfrac{(c-a)^2}{4(c+a)} \ge 0$. Đẳng thức xảy ra khi $a = b = c = 1$.

**Bài toán 6.** *Cho $a, b, c > 0$. Chứng minh rằng:*

$$\frac{a}{b+c} + \frac{b}{c+a} + \frac{c}{a+b} \ge \frac{3}{2}. \qquad (6)$$

**Lời giải.** BĐT (6) tương đương với

$$\frac{1}{2}\left(\frac{a}{b+c} + \frac{b}{c+a} - 1\right) + \frac{1}{2}\left(\frac{b}{c+a} + \frac{c}{a+b} - 1\right) + \frac{1}{2}\left(\frac{c}{a+b} + \frac{a}{b+c} - 1\right) \ge 0$$

$$\Leftrightarrow \frac{(a-b)^2}{2(b+c)(c+a)} + \frac{(b-c)^2}{2(c+a)(a+b)} + \frac{(c-a)^2}{2(a+b)(b+c)} \ge 0$$

(do $\dfrac{ab-c^2}{2(b+c)(c+a)} + \dfrac{bc-a^2}{2(c+a)(a+b)} + \dfrac{ca-b^2}{2(a+b)(b+c)} = 0$).

### Bài tập tự luyện

1. Cho $a, b, c > 0$ thỏa mãn $a^2 + b^2 + c^2 = 1$. Chứng minh $\dfrac{a}{b^2+c^2} + \dfrac{b}{c^2+a^2} + \dfrac{c}{a^2+b^2} \ge \dfrac{3\sqrt{3}}{2}$.
2. Cho $a, b, c > 0$. Chứng minh $\dfrac{21a^3 - b^3}{ab + 3a^2} + \dfrac{21b^3 - c^3}{bc + 3b^2} + \dfrac{21c^3 - a^3}{ca + 3c^2} \le 5(a+b+c)$.
3. Cho $a, b, c > 0$. Chứng minh $\dfrac{a^3}{2a^2 - ab + 2b^2} + \dfrac{b^3}{2b^2 - bc + 2c^2} + \dfrac{c^3}{2c^2 - ca + 2a^2} \ge \dfrac{a+b+c}{3}$.
