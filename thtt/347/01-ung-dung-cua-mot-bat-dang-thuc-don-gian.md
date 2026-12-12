---
layout: thtt_article
title: "Ứng dụng của một bất đẳng thức đơn giản"
slug: "01-ung-dung-cua-mot-bat-dang-thuc-don-gian"
section: "Dành cho Trung học cơ sở"
author: "Vũ Tiến Việt (GV Toán – Tin học, Học viện An ninh Hà Nội)"
issue: 347
month: "05"
year: 2006
magazine_pages: "1–2"
pages: "1–2"
lang: vi
permalink: /thtt/347/01-ung-dung-cua-mot-bat-dang-thuc-don-gian/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/347/photos/banner-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học cơ sở">
</figure>

Chứng minh bất đẳng thức (BĐT) luôn là mảng toán thú vị. Bài viết giới thiệu cách vận dụng một bất đẳng thức sơ cấp ở bậc THCS để chứng minh nhiều kết quả nổi tiếng, kể cả đề thi Đại học và Olympic Quốc tế.

### Bài toán xuất phát

*Cho $a, b \in \mathbb{R}$ và $x, y > 0$. Chứng minh rằng*

$$\frac{a^2}{x} + \frac{b^2}{y} \ge \frac{(a + b)^2}{x + y}. \qquad (*)$$

**Chứng minh.** Nhân chéo hai vế với $xy(x+y) > 0$, bất đẳng thức tương đương với:

$$a^2y(x+y) + b^2x(x+y) \ge (a+b)^2xy \iff a^2y^2 + b^2x^2 \ge 2abxy \iff (ay - bx)^2 \ge 0.$$

Điều này luôn đúng; đẳng thức xảy ra khi và chỉ khi $\dfrac{a}{x} = \dfrac{b}{y}$.

Áp dụng $(*)$ liên tiếp cho ba số $a, b, c$ bất kì và ba số dương $x, y, z$, ta thu được:

$$\frac{a^2}{x} + \frac{b^2}{y} + \frac{c^2}{z} \ge \frac{(a + b + c)^2}{x + y + z}, \qquad (**)$$

với dấu bằng khi và chỉ khi $\dfrac{a}{x} = \dfrac{b}{y} = \dfrac{c}{z}$.

### Bài toán 1

*Với mọi số thực $a, b$, chứng minh rằng $a^4 + b^4 \ge \dfrac{(a+b)^4}{8}$.*

**Chứng minh.** Áp dụng $(*)$ hai lần liên tiếp:

$$a^4 + b^4 = \frac{a^4}{1} + \frac{b^4}{1} \ge \frac{(a^2 + b^2)^2}{2} = \frac{1}{2}\left(\frac{a^2}{1} + \frac{b^2}{1}\right)^2 \ge \frac{1}{2}\left(\frac{(a+b)^2}{2}\right)^2 = \frac{(a+b)^4}{8}.$$

Đẳng thức xảy ra khi và chỉ khi $a = b$.

### Bài toán 2

*Cho $x, y, z > 0$ thỏa mãn $\dfrac{1}{x} + \dfrac{1}{y} + \dfrac{1}{z} = 4$. Chứng minh rằng*

$$\frac{1}{2x + y + z} + \frac{1}{x + 2y + z} + \frac{1}{x + y + 2z} \le 1.$$

*(Câu V, Đề thi Đại học khối A năm 2005).*

**Chứng minh.** Áp dụng $(*)$ hai lần cho từng phân thức:

$$\begin{aligned}
\frac{1}{2x + y + z} &= \frac{\left(\frac{1}{2} + \frac{1}{2}\right)^2}{(x+y)+(x+z)} \le \frac{\left(\frac{1}{2}\right)^2}{x+y} + \frac{\left(\frac{1}{2}\right)^2}{x+z} = \frac{\left(\frac{1}{4}+\frac{1}{4}\right)^2}{x+y} + \frac{\left(\frac{1}{4}+\frac{1}{4}\right)^2}{x+z} \\
&\le \frac{\left(\frac{1}{4}\right)^2}{x} + \frac{\left(\frac{1}{4}\right)^2}{y} + \frac{\left(\frac{1}{4}\right)^2}{x} + \frac{\left(\frac{1}{4}\right)^2}{z} = \frac{1}{16}\left(\frac{2}{x} + \frac{1}{y} + \frac{1}{z}\right).
\end{aligned}$$

Thiết lập hai đánh giá tương tự cho $\dfrac{1}{x+2y+z}$ và $\dfrac{1}{x+y+2z}$, rồi cộng vế theo vế:

$$\frac{1}{2x+y+z} + \frac{1}{x+2y+z} + \frac{1}{x+y+2z} \le \frac{1}{4}\left(\frac{1}{x} + \frac{1}{y} + \frac{1}{z}\right) = 1.$$

Dấu bằng đạt được khi và chỉ khi $x = y = z = \dfrac{3}{4}$.

### Bài toán 3 (Bất đẳng thức Nesbitt)

*Với ba số dương $a, b, c$, chứng minh rằng*

$$\frac{a}{b+c} + \frac{b}{c+a} + \frac{c}{a+b} \ge \frac{3}{2}.$$

**Chứng minh.** Từ $(**)$ ta có:

$$\frac{a}{b+c} + \frac{b}{c+a} + \frac{c}{a+b} = \frac{a^2}{ab+ac} + \frac{b^2}{bc+ba} + \frac{c^2}{ca+cb} \ge \frac{(a+b+c)^2}{2(ab+bc+ca)}.$$

Ta chỉ cần kiểm tra $\dfrac{(a+b+c)^2}{2(ab+bc+ca)} \ge \dfrac{3}{2}$, điều này tương đương với $(a-b)^2 + (b-c)^2 + (c-a)^2 \ge 0$ (luôn đúng). Dấu bằng xảy ra khi và chỉ khi $a = b = c$.

### Bài toán 4 (IMO 1995, Canada)

*Cho $a, b, c > 0$ có tích $abc = 1$. Chứng minh rằng*

$$\frac{1}{a^3(b+c)} + \frac{1}{b^3(c+a)} + \frac{1}{c^3(a+b)} \ge \frac{3}{2}.$$

**Chứng minh.** Vì $a^2b^2c^2 = 1$, áp dụng $(**)$:

$$\frac{1}{a^3(b+c)} + \frac{1}{b^3(c+a)} + \frac{1}{c^3(a+b)} = \frac{b^2c^2}{a(b+c)} + \frac{c^2a^2}{b(c+a)} + \frac{a^2b^2}{c(a+b)} \ge \frac{(ab+bc+ca)^2}{2(ab+bc+ca)} = \frac{1}{2}(ab+bc+ca).$$

Theo BĐT Cauchy kết hợp $abc = 1$, ta có $ab+bc+ca \ge 3\sqrt[3]{a^2b^2c^2} = 3$, suy ra đpcm. Dấu bằng khi $a = b = c = 1$.

### Bài toán 5

*Cho các số dương $a, b, c, p, q$. Chứng minh rằng*

$$\frac{a}{pb+qc} + \frac{b}{pc+qa} + \frac{c}{pa+qb} \ge \frac{3}{p+q}.$$

*(Khi $p = q = 1$ ta thu lại bài toán 3).*

**Chứng minh.** Nhờ $(**)$:

$$\frac{a}{pb+qc} + \frac{b}{pc+qa} + \frac{c}{pa+qb} = \frac{a^2}{pba+qca} + \frac{b^2}{pcb+qab} + \frac{c^2}{pac+qbc} \ge \frac{(a+b+c)^2}{(p+q)(ab+bc+ca)} \ge \frac{3}{p+q}.$$

Dấu bằng xảy ra khi và chỉ khi $a = b = c$.

### Bài toán 6

*Cho ba số dương $x, y, z$. Chứng minh rằng*

$$\frac{2}{x+y} + \frac{2}{y+z} + \frac{2}{z+x} \ge \frac{9}{x+y+z}.$$

**Chứng minh.** Theo $(**)$:

$$\frac{2}{x+y} + \frac{2}{y+z} + \frac{2}{z+x} = \frac{(\sqrt{2})^2}{x+y} + \frac{(\sqrt{2})^2}{y+z} + \frac{(\sqrt{2})^2}{z+x} \ge \frac{(3\sqrt{2})^2}{2(x+y+z)} = \frac{9}{x+y+z}.$$

Dấu bằng xảy ra khi và chỉ khi $x = y = z$.

### Bài tập tự giải

1. Cho các số dương $a, b, c$. Chứng minh rằng
   $$\frac{a^2+b^2}{a+b} + \frac{b^2+c^2}{b+c} + \frac{c^2+a^2}{c+a} \ge a + b + c.$$

2. Cho các số dương $x, y, z$. Chứng minh rằng
   a) $\dfrac{x}{x+2y+3z} + \dfrac{y}{y+2z+3x} + \dfrac{z}{z+2x+3y} \ge \dfrac{1}{2}$;
   b) $\dfrac{x^2}{(x+y)(x+z)} + \dfrac{y^2}{(y+z)(y+x)} + \dfrac{z^2}{(z+x)(z+y)} \ge \dfrac{3}{4}$.

3. Cho các số dương $a, b, c, d, e$. Chứng minh rằng
   $$\frac{a}{b+c} + \frac{b}{c+d} + \frac{c}{d+e} + \frac{d}{e+a} + \frac{e}{a+b} \ge \frac{5}{2}.$$

4. Cho các số dương $a, b, c$ thỏa mãn $3(ab+bc+ca) = 1$. Chứng minh rằng
   $$\frac{a}{a^2-bc+1} + \frac{b}{b^2-ca+1} + \frac{c}{c^2-ab+1} \ge \frac{1}{a+b+c}.$$
