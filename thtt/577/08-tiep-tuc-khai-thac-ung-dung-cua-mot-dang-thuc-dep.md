---
layout: thtt_article
title: "Tiếp tục khai thác ứng dụng của một đẳng thức đẹp"
slug: "tiep-tuc-khai-thac-ung-dung-cua-mot-dang-thuc-dep"
section: "Bạn đọc tìm tòi"
author: "Cao Minh Quang (GV THPT chuyên Nguyễn Bỉnh Khiêm, Vĩnh Long)"
issue: 577
month: 7
year: 2025
magazine_pages: "39–42"
pages: "39–42"
lang: vi
permalink: /thtt/577/tiep-tuc-khai-thac-ung-dung-cua-mot-dang-thuc-dep/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/577/photos/sec-bandoc.webp' | relative_url }}" alt="Chuyên mục Bạn đọc tìm tòi">
</figure>

Bài viết trình bày ứng dụng của một đẳng thức quen thuộc cho ba số có tích bằng $$1$$ để xây dựng và giải quyết hàng loạt bất đẳng thức đặc sắc xuất hiện trong các kỳ thi và tạp chí toán học (kể cả *Crux Mathematicorum*).

## 1. Một đẳng thức đẹp

Với các số thực $$a, b, c$$ thỏa mãn $$abc = 1$$, ta luôn có

$$\frac{1}{1 + a + ab} + \frac{1}{1 + b + bc} + \frac{1}{1 + c + ca} = 1 \qquad (1).$$

Thật vậy, đặt $$a = \dfrac{x}{y}$$, $$b = \dfrac{y}{z}$$, $$c = \dfrac{z}{x}$$ thì vế trái bằng $$\dfrac{yz + zx + xy}{yz + zx + xy} = 1$$.

Từ (1) suy ra ngay hai hệ quả khi $$abc = 1$$:

$$\frac{1}{1 + a^2 + a^2b^2} + \frac{1}{1 + b^2 + b^2c^2} + \frac{1}{1 + c^2 + c^2a^2} = 1 \qquad (2),$$

$$\frac{a}{a + ab + 1} + \frac{b}{b + bc + 1} + \frac{c}{c + ca + 1} = 1 \qquad (3).$$

## 2. Các bài toán bất đẳng thức

**Bài toán 1.** Cho $$a, b, c > 0$$ thỏa $$abc = 1$$. Chứng minh

$$\frac{1}{2a^2 + b^2 + 3} + \frac{1}{2b^2 + c^2 + 3} + \frac{1}{2c^2 + a^2 + 3} \le \frac{1}{2}.$$

**Lời giải.** Theo AM–GM: $$2a^2 + b^2 + 3 = (a^2 + b^2) + (a^2 + 1) + 2 \ge 2(1 + a + ab)$$. Cộng ba bất đẳng thức tương tự và dùng (1) thu được vế trái $$\le \dfrac{1}{2} \cdot 1 = \dfrac{1}{2}$$.

**Bài toán 2** *(TS 10 chuyên Lê Quý Đôn, Bình Định, 2001–2002).* Cho $$a, b, c > 0$$ thỏa $$abc = 1$$. Chứng minh

$$\frac{a}{(1+a+ab)^2} + \frac{b}{(1+b+bc)^2} + \frac{c}{(1+c+ca)^2} \ge \frac{1}{a+b+c}.$$

**Lời giải.** Áp dụng bất đẳng thức Cauchy–Schwarz và đẳng thức (3):

$$\sum_{\text{cyc}}\frac{\left(\frac{a}{1+a+ab}\right)^2}{a} \ge \frac{\left(\sum_{\text{cyc}}\frac{a}{1+a+ab}\right)^2}{a+b+c} = \frac{1}{a+b+c}.$$

**Bài toán 3** *(T4/172, TTT2).* Cho $$a, b, c > 0$$ thỏa $$abc = 1$$. Chứng minh

$$\frac{1}{\sqrt{3a+4b+2c}} + \frac{1}{\sqrt{3b+4c+2a}} + \frac{1}{\sqrt{3c+4a+2b}} \le 1.$$

**Lời giải.** Theo Bunyakovsky, quy về chứng minh $$\sum_{\text{cyc}}\dfrac{1}{3a+4b+2c} \le \dfrac{1}{3}$$. Đặt $$a = x^3, b = y^3, c = z^3$$ với $$xyz = 1$$. Khi đó

$$3x^3 + 4y^3 + 2z^3 = 2(x^3+y^3+z^3) + x^3 + 2y^3 \ge 6 + x^3 + 2y^3 = (x^3+y^3+1) + (y^3+1+1) + 3 \ge 3(xy + y + 1).$$

Suy ra $$\sum_{\text{cyc}}\dfrac{1}{3a+4b+2c} \le \dfrac{1}{3}\sum_{\text{cyc}}\dfrac{1}{xy + y + 1} = \dfrac{1}{3}$$. Đẳng thức khi $$a = b = c = 1$$.

**Bài toán 4** *(T6/394, THTT).* Cho $$a, b, c > 0$$ thỏa $$abc = 1$$. Chứng minh

$$\frac{1}{\sqrt{a^3+2b^3+6}} + \frac{1}{\sqrt{b^3+2c^3+6}} + \frac{1}{\sqrt{c^3+2a^3+6}} \le 1.$$

**Lời giải.** Dùng Bunyakovsky quy về chứng minh $$P = \sum_{\text{cyc}}\dfrac{1}{a^3+2b^3+6} \le \dfrac{1}{3}$$. Vì $$a^3 + 2b^3 + 6 = (a^3+b^3+1) + (b^3+1+1) + 3 \ge 3(ab + b + 1)$$, suy ra $$P \le \dfrac{1}{3}\sum_{\text{cyc}}\dfrac{1}{ab+b+1} = \dfrac{1}{3}$$.

**Bài toán 5** *(T6/402, THTT).* Cho $$a, b, c > 0$$ thỏa $$abc = 1$$. Chứng minh

$$\frac{1}{\sqrt{a^5 - a^2 + 3ab + 6}} + \frac{1}{\sqrt{b^5 - b^2 + 3bc + 6}} + \frac{1}{\sqrt{c^5 - c^2 + 3ca + 6}} \le 1.$$

**Lời giải.** Ta có $$a^5 - a^2 + 6 - (3a + 3) = (a-1)^2(a^3 + 2a^2 + 3a + 3) \ge 0$$, nên $$a^5 - a^2 + 3ab + 6 \ge 3(1 + a + ab)$$. Áp dụng Bunyakovsky và (1) ta được điều phải chứng minh.

**Bài toán 6** *(Thailand TST 2018).* Cho $$a, b, c > 0$$ thỏa $$abc = 1$$. Chứng minh

$$\sum_{\text{cyc}}\frac{1}{\sqrt{a + 2b + 6}} \le \sum_{\text{cyc}}\frac{a}{\sqrt{a^2 + 4\sqrt{b} + 4\sqrt{c}}}.$$

**Lời giải.** Chứng minh $$M \le 1 \le N$$.
- Với $$M$$: $$M^2 \le 3\sum_{\text{cyc}}\dfrac{1}{(a+2)+(b+2)+(b+2)} \le \sum_{\text{cyc}}\dfrac{1}{a+2} = \dfrac{\sum ab + 4\sum a + 12}{9 + 2\sum ab + 4\sum a} \le 1$$ (vì $$\sum ab \ge 3$$).
- Với $$N$$: theo AM–GM, $$4\sqrt{b} = 4\sqrt[4]{b^2 \cdot ab \cdot bc \cdot ca} \le b^2 + ab + bc + ca$$, tương tự cho $$4\sqrt{c}$$, suy ra $$a^2 + 4\sqrt{b} + 4\sqrt{c} \le (a+b+c)^2$$. Vậy $$N \ge \sum_{\text{cyc}}\dfrac{a}{a+b+c} = 1$$.

**Bài toán 7** *(Crux Problem 5005).* Cho $$a, b, c > 0$$ thỏa $$abc = 1$$. Chứng minh

$$\left(\frac{a}{1+a+ab} + \frac{b}{1+b+bc} + \frac{c}{1+c+ca}\right)^3 \le \frac{a^3}{1+a+ab} + \frac{b^3}{1+b+bc} + \frac{c^3}{1+c+ca}.$$

**Lời giải.** Áp dụng bất đẳng thức Hölder và (1):

$$\left(\sum_{\text{cyc}}\frac{a}{1+a+ab}\right)^3 \le \left(\sum_{\text{cyc}}\frac{1}{1+a+ab}\right)^2\left(\sum_{\text{cyc}}\frac{a^3}{1+a+ab}\right) = \sum_{\text{cyc}}\frac{a^3}{1+a+ab}.$$

**Bài toán 8** *(Crux Problem 5020).* Cho $$a, b, c > 0$$ thỏa $$abc = 1$$. Chứng minh

$$\frac{\ln a}{1+a+ab} + \frac{\ln b}{1+b+bc} + \frac{\ln c}{1+c+ca} \le 0.$$

**Lời giải.** Đặt $$m = \dfrac{1}{1+a+ab}$$, $$n = \dfrac{1}{1+b+bc}$$, $$p = \dfrac{1}{1+c+ca}$$ thì $$m, n, p > 0$$, $$m + n + p = 1$$ (theo (1)) và $$ma + nb + pc = 1$$ (theo (3)). Do $$f(x) = \ln x$$ lõm trên $$(0; +\infty)$$, theo bất đẳng thức Jensen:

$$m\ln a + n\ln b + p\ln c \le \ln(ma + nb + pc) = \ln 1 = 0.$$

## Bài tập tự luyện

1. Cho $$a, b, c > 0$$ thỏa $$abc = 2025$$. Tính $$P = \dfrac{2025a}{ab + 2025a + 2025} + \dfrac{b}{bc + b + 2025} + \dfrac{c}{ca + c + 1}$$.
2. Cho $$a, b, c > 0$$ thỏa $$abc = 1$$. Chứng minh $$\dfrac{1}{(a+1)^2+b^2+1} + \dfrac{1}{(b+1)^2+c^2+1} + \dfrac{1}{(c+1)^2+a^2+1} \le \dfrac{1}{2}$$.
3. Cho $$a, b, c > 0$$ thỏa $$abc = 1$$. Chứng minh $$\dfrac{a}{a+2b} + \dfrac{b}{b+2c} + \dfrac{c}{c+2a} \ge 1$$.
4. *(HSG Toán 9 Nghệ An 2014–2015)* Cho $$a, b, c > 0$$, $$abc = 1$$. Tìm GTLN của $$P = \dfrac{1}{a+2b+3} + \dfrac{1}{b+2c+3} + \dfrac{1}{c+2a+3}$$.
5. Cho $$a, b, c > 0$$, $$abc = 1$$. Tìm GTLN của $$P = \dfrac{1}{a+ab+4} + \dfrac{1}{b+bc+4} + \dfrac{1}{c+ca+4}$$.
6. Cho $$a, b, c > 0$$, $$abc = 1$$. Tìm GTLN của $$Q = \dfrac{1}{a^4 - 2a + 2b^2 + 5} + \dfrac{1}{b^4 - 2b + 2c^2 + 5} + \dfrac{1}{c^4 - 2c + 2a^2 + 5}$$.
