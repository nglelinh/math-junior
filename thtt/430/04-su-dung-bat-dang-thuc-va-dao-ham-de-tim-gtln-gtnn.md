---
layout: thtt_article
title: "Sử dụng bất đẳng thức và đạo hàm để tìm giá trị lớn nhất, giá trị nhỏ nhất"
slug: "04-su-dung-bat-dang-thuc-va-dao-ham-de-tim-gtln-gtnn"
section: "Chuẩn bị cho kì thi tốt nghiệp THPT và thi vào Đại học"
author: "Lê Khánh Hưng (GV THPT chuyên ĐH Vinh)"
issue: 430
month: "04"
year: 2013
magazine_pages: "5–8"
pages: "5–8"
lang: vi
permalink: /thtt/430/04-su-dung-bat-dang-thuc-va-dao-ham-de-tim-gtln-gtnn/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/430/photos/header-dai-hoc.webp' | relative_url }}" alt="Chuẩn bị cho kì thi tốt nghiệp THPT và thi vào Đại học">
</figure>

Đề thi tuyển sinh Đại học, Cao đẳng môn Toán trong những năm gần đây thường xuất hiện những câu khó nhằm phân loại học sinh, trong đó có dạng toán tìm giá trị lớn nhất, giá trị nhỏ nhất của biểu thức ba biến có điều kiện. Trong bài viết này, chúng tôi xin nêu cách giải dạng toán trên theo hướng sử dụng một số BĐT cơ bản (BĐT Cauchy, BĐT Bunyakovsky, ...) và điều kiện đã cho để đưa việc đánh giá biểu thức nhiều biến về đánh giá biểu thức một biến trên $K$ rồi sử dụng đạo hàm để khảo sát hàm số một biến này trên $K$ để tìm giá trị lớn nhất, giá trị nhỏ nhất.

Sau đây là một số thí dụ minh họa.

**Thí dụ 1.** *Xét các số thực dương $x, y, z$ thỏa mãn $x \ge z$. Tìm giá trị lớn nhất của biểu thức*

$$P = \frac{x}{\sqrt{x^2 + y^2}} + \frac{y}{\sqrt{y^2 + z^2}} + \sqrt{\frac{z}{z + x}}.$$

**Lời giải.** Ta có

$$P = \frac{1}{\sqrt{1 + \left(\dfrac{y}{x}\right)^2}} + \frac{1}{\sqrt{1 + \left(\dfrac{z}{y}\right)^2}} + \frac{1}{\sqrt{1 + \dfrac{x}{z}}}.$$

Đặt $a = \dfrac{y}{x}$, $b = \dfrac{z}{y}$, $c = \dfrac{x}{z}$. Khi đó $abc = 1$, $c \ge 1$ và

$$P = \frac{1}{\sqrt{1 + a^2}} + \frac{1}{\sqrt{1 + b^2}} + \frac{1}{\sqrt{1 + c}}.$$

Vì $abc = 1$, $c \ge 1$ nên $ab \le 1$. Ta chứng minh

$$\frac{1}{\sqrt{1 + a^2}} + \frac{1}{\sqrt{1 + b^2}} \le \frac{2}{\sqrt{1 + ab}}. \tag{1}$$

Thật vậy, áp dụng BĐT Bunyakovsky ta có

$$\frac{1}{\sqrt{1 + a^2}} + \frac{1}{\sqrt{1 + b^2}} \le \sqrt{2\left(\frac{1}{1 + a^2} + \frac{1}{1 + b^2}\right)}.$$

Mặt khác,

$$\frac{1}{1 + a^2} + \frac{1}{1 + b^2} \le \frac{2}{1 + ab} \Leftrightarrow \frac{(a - b)^2(1 - ab)}{(1 + a^2)(1 + b^2)(1 + ab)} \ge 0,$$

luôn đúng với $ab \le 1$. Suy ra BĐT (1) đúng. Đẳng thức xảy ra khi và chỉ khi $a = b$.

Áp dụng BĐT (1) và giả thiết $abc = 1$, ta có

$$P \le \frac{2}{\sqrt{1 + ab}} + \frac{1}{\sqrt{1 + c}} = \frac{2}{\sqrt{1 + \dfrac{1}{c}}} + \frac{1}{\sqrt{1 + c}} = \frac{2\sqrt{c} + 1}{\sqrt{1 + c}}.$$

Xét hàm $f(c) = \dfrac{2\sqrt{c} + 1}{\sqrt{1 + c}}$ trên $[1; +\infty)$. Ta có $f'(c) = \dfrac{2 - \sqrt{c}}{2(1 + c)\sqrt{c}\sqrt{1 + c}}$; $f'(c) = 0 \Leftrightarrow c = 4$.

Bảng biến thiên của $f(c)$ trên $[1; +\infty)$ cho thấy $f(c)$ đồng biến trên $[1; 4]$, nghịch biến trên $[4; +\infty)$, đạt cực đại tại $c = 4$ với $f(4) = \sqrt{5}$.

Từ bảng biến thiên suy ra $P \le \sqrt{5}$, đẳng thức xảy ra khi $c = 4, a = b, abc = 1 \Leftrightarrow a = b = \dfrac{1}{2}, c = 4$. Vậy $\max P = \sqrt{5}$, đạt được khi $x = 2y = 4z$. $\blacksquare$

**Thí dụ 2.** *Cho $x > y > z > 0$. Tìm giá trị nhỏ nhất của biểu thức*

$$P = \frac{y}{x - y} + \frac{z}{y - z} + \frac{x^2}{8z(\sqrt{xz} - z)}.$$

**Lời giải.** Ta có

$$P = \frac{\dfrac{y}{x}}{1 - \dfrac{y}{x}} + \frac{\dfrac{z}{y}}{1 - \dfrac{z}{y}} + \frac{\left(\dfrac{x}{z}\right)^2}{8\left(\sqrt{\dfrac{x}{z}} - 1\right)}.$$

Đặt $a = \dfrac{y}{x}$, $b = \dfrac{z}{y}$, $c = \dfrac{x}{z}$. Khi đó $0 < a, b < 1$, $c > 1$, $abc = 1$ và $P = \dfrac{a}{1 - a} + \dfrac{b}{1 - b} + \dfrac{c^2}{8(\sqrt{c} - 1)}$.

Áp dụng BĐT Cauchy, ta có

$$\frac{a}{1 - a} + \frac{b}{1 - b} \ge \frac{2\sqrt{ab}}{\sqrt{(1 - a)(1 - b)}} \ge \frac{2\sqrt{ab}}{\dfrac{1}{2}(1 - a + 1 - b)} = \frac{2\sqrt{ab}}{1 - \dfrac{a + b}{2}} \ge \frac{2\sqrt{ab}}{1 - \sqrt{ab}}. \tag{2}$$

Áp dụng BĐT (2) và giả thiết $abc = 1$ ta có

$$P \ge \frac{2\sqrt{ab}}{1 - \sqrt{ab}} + \frac{c^2}{8(\sqrt{c} - 1)} = \frac{2}{\sqrt{c} - 1} + \frac{c^2}{8(\sqrt{c} - 1)} = \frac{c^2 + 16}{8(\sqrt{c} - 1)}.$$

Xét hàm $g(c) = \dfrac{c^2 + 16}{8(\sqrt{c} - 1)}$ trên $(1; +\infty)$ thì

$$g'(c) = \frac{3c^2 - 4c\sqrt{c} - 16}{16\sqrt{c}(\sqrt{c} - 1)^2} = \frac{(\sqrt{c} - 2)(3c\sqrt{c} + 2c + 4\sqrt{c} + 8)}{16\sqrt{c}(\sqrt{c} - 1)^2}, \qquad g'(c) = 0 \Leftrightarrow c = 4.$$

Lập bảng biến thiên của hàm $g(c)$ trên $(1; +\infty)$ suy ra $P \ge 4$, đẳng thức xảy ra khi và chỉ khi $a = b$, $abc = 1$, $c = 4 \Leftrightarrow a = b = \dfrac{1}{2}, c = 4 \Leftrightarrow x = 2y = 4z$.

Vậy $\min P = 4$, đạt được khi $x = 2y = 4z$. $\blacksquare$

**Thí dụ 3.** *Xét các số thực dương $x, y, z$ thỏa mãn $x^2 + y^2 + z^2 = 1$. Tìm giá trị nhỏ nhất của biểu thức*

$$P = \frac{1}{\sqrt{x^2 + xy}} + \frac{1}{\sqrt{y^2 + xy}} + \frac{2\sqrt{3}}{1 + z}.$$

**Lời giải.** Áp dụng BĐT Cauchy ta có

$$\frac{1}{\sqrt{x^2 + xy}} + \frac{1}{\sqrt{y^2 + xy}} \ge \frac{2}{\sqrt[4]{(x^2 + xy)(y^2 + xy)}} \ge \frac{2}{\sqrt{\dfrac{x^2 + xy + y^2 + xy}{2}}} \ge \frac{2}{\sqrt{x^2 + y^2}}. \tag{3}$$

Đẳng thức xảy ra khi và chỉ khi $x = y$. Áp dụng (3) và giả thiết $x^2 + y^2 + z^2 = 1$ ta có

$$P \ge \frac{2}{\sqrt{x^2 + y^2}} + \frac{2\sqrt{3}}{z + 1} = \frac{2}{\sqrt{1 - z^2}} + \frac{2\sqrt{3}}{z + 1}.$$

Xét hàm $f(z) = \dfrac{2}{\sqrt{1 - z^2}} + \dfrac{2\sqrt{3}}{z + 1}$ trên $(0; 1)$. Ta có

$$f'(z) = \frac{2z}{(1 - z^2)\sqrt{1 - z^2}} - \frac{2\sqrt{3}}{(1 + z)^2} = \frac{2z(1 + z)^2 - 2\sqrt{3}(1 - z^2)\sqrt{1 - z^2}}{(1 + z)^2(1 - z^2)\sqrt{1 - z^2}},$$

$$f'(z) = 0 \Leftrightarrow 2z(1 + z)^2 - 2\sqrt{3}(1 - z^2)\sqrt{1 - z^2} = 0 \Leftrightarrow 4z^3 - 8z^2 + 9z - 3 = 0 \Leftrightarrow (2z - 1)(2z^2 - 4z + 3) = 0 \Leftrightarrow z = \frac{1}{2}.$$

Lập bảng biến thiên của hàm $f(z)$ trên $(0; 1)$ ta có $P \ge \dfrac{8\sqrt{3}}{3}$, đẳng thức xảy ra khi và chỉ khi $x = y, z = \dfrac{1}{2}, x^2 + y^2 + z^2 = 1 \Leftrightarrow x = y = \dfrac{\sqrt{3}}{2}, z = \dfrac{1}{2}$.

Vậy $\min P = \dfrac{8\sqrt{3}}{3}$, đạt được khi $x = y = \dfrac{\sqrt{3}}{2}, z = \dfrac{1}{2}$. $\blacksquare$

**Thí dụ 4.** *Xét các số thực $a \ge b \ge c > 0$ thỏa mãn $a + b + c = 1$. Tìm giá trị nhỏ nhất của biểu thức*

$$P = \sqrt{\frac{a}{b + c}} + \sqrt{\frac{b}{c + a}} + \frac{24}{5\sqrt{5a + 5b}}.$$

**Lời giải.** Trước hết ta chứng minh BĐT

$$\sqrt{\frac{a}{b + c}} + \sqrt{\frac{b}{c + a}} \ge 2\sqrt{\frac{a + b}{a + b + 2c}} \tag{4}$$

với các số thực dương $a, b, c$ thỏa mãn $a + b \ge 2c$. Thật vậy, ta chứng minh với các số dương $a, b, x, y, m, n$ thì

$$(a^3 + b^3)(x^3 + y^3)(m^3 + n^3) \ge (axm + byn)^3. \tag{*}$$

Áp dụng BĐT Cauchy ta có

$$\frac{a^3}{a^3 + b^3} + \frac{x^3}{x^3 + y^3} + \frac{m^3}{m^3 + n^3} \ge \frac{3axm}{\sqrt[3]{(a^3 + b^3)(x^3 + y^3)(m^3 + n^3)}},$$

$$\frac{b^3}{a^3 + b^3} + \frac{y^3}{x^3 + y^3} + \frac{n^3}{m^3 + n^3} \ge \frac{3byn}{\sqrt[3]{(a^3 + b^3)(x^3 + y^3)(m^3 + n^3)}}.$$

Cộng theo vế hai BĐT trên ta được BĐT $(*)$. Áp dụng BĐT $(*)$ ta được

$$\left(\sqrt{\frac{a}{b + c}} + \sqrt{\frac{b}{c + a}}\right)^2 \left(a^2(b + c) + b^2(c + a)\right) \ge (a + b)^3.$$

Mặt khác $ab(a + b) + c(a^2 + b^2) - \dfrac{(a + b)^3}{4} - \dfrac{c(a + b)^2}{2} = -\dfrac{(a - b)^2(a + b - 2c)}{4} \le 0$. Do đó

$$\left(\sqrt{\frac{a}{b + c}} + \sqrt{\frac{b}{c + a}}\right)^2 \ge \frac{(a + b)^3}{ab(a + b) + c(a^2 + b^2)} \ge \frac{(a + b)^3}{\dfrac{(a + b)^3}{4} + \dfrac{c(a + b)^2}{2}} = \frac{4(a + b)}{a + b + 2c}.$$

Suy ra BĐT (4) đúng. Đẳng thức xảy ra khi và chỉ khi $a = b$. Áp dụng BĐT (4) và giả thiết $a + b + c = 1$, ta có

$$P \ge 2\sqrt{\frac{a + b}{a + b + 2c}} + \frac{24}{5\sqrt{5a + 5b}} = \frac{2\sqrt{1 - c}}{\sqrt{1 + c}} + \frac{24}{5\sqrt{5}\sqrt{1 - c}}.$$

Xét hàm $f(c) = \dfrac{2\sqrt{1 - c}}{\sqrt{1 + c}} + \dfrac{24}{5\sqrt{5}\sqrt{1 - c}}$ trên $\left(0; \dfrac{1}{3}\right]$. Ta có

$$f'(c) = \frac{-10\sqrt{5}(1 - c) + 12(1 + c)\sqrt{1 + c}}{5\sqrt{5}(1 - c^2)\sqrt{1 - c^2}},$$

$$f'(c) = 0 \Leftrightarrow -10\sqrt{5}(1 - c) + 12(1 + c)\sqrt{1 + c} = 0 \Leftrightarrow 36c^3 - 17c^2 + 358c - 89 = 0 \Leftrightarrow (4c - 1)(9c^2 - 2c + 89) = 0 \Leftrightarrow c = \frac{1}{4}.$$

Lập bảng biến thiên hàm số $f(c)$ trên $\left(0; \dfrac{1}{3}\right]$ suy ra $P \ge \dfrac{78}{5\sqrt{15}}$, đẳng thức xảy ra khi và chỉ khi $c = \dfrac{1}{4}, a = b, a + b + c = 1 \Leftrightarrow a = b = \dfrac{3}{8}, c = \dfrac{1}{4}$.

Vậy $\min P = \dfrac{78}{5\sqrt{15}}$, đạt được khi $a = b = \dfrac{3}{8}, c = \dfrac{1}{4}$. $\blacksquare$

**Thí dụ 5.** *Cho các số thực dương $a, b, c$. Tìm giá trị nhỏ nhất của biểu thức*

$$P = \frac{a^2}{(a + b)^2} + \frac{b^2}{(b + c)^2} + \frac{4c^3}{3(c + a)^3}.$$

**Lời giải.** Ta có

$$P = \frac{1}{\left(1 + \dfrac{b}{a}\right)^2} + \frac{1}{\left(1 + \dfrac{c}{b}\right)^2} + \frac{4}{3\left(1 + \dfrac{a}{c}\right)^3}.$$

Đặt $x = \dfrac{b}{a}$, $y = \dfrac{c}{b}$, $z = \dfrac{a}{c}$. Khi đó $x, y, z$ là các số dương thỏa mãn $xyz = 1$ và $P = \dfrac{1}{(1 + x)^2} + \dfrac{1}{(1 + y)^2} + \dfrac{4}{3(1 + z)^3}$. Ta chứng minh

$$\frac{1}{(1 + x)^2} + \frac{1}{(1 + y)^2} \ge \frac{1}{1 + xy}. \tag{5}$$

Thật vậy, BĐT (5) $\Leftrightarrow xy(x - y)^2 + (1 - xy)^2 \ge 0$, luôn đúng. Đẳng thức xảy ra khi và chỉ khi $x = y = 1$. Từ BĐT (5) và $xyz = 1$ ta có

$$P \ge \frac{1}{1 + xy} + \frac{4}{3(1 + z)^3} = \frac{z}{1 + z} + \frac{4}{3(1 + z)^3}.$$

Xét hàm $f(z) = \dfrac{z}{1 + z} + \dfrac{4}{3(1 + z)^3}$ trên $(0; +\infty)$. Ta có $f'(z) = \dfrac{1}{(z + 1)^2} - \dfrac{4}{(1 + z)^4} = \dfrac{(z - 1)(z + 3)}{(1 + z)^4}$; $f'(z) = 0 \Leftrightarrow z = 1$ (do $z > 0$).

Lập bảng biến thiên của hàm $f(z)$ trên $(0; +\infty)$ ta suy ra $P \ge \dfrac{2}{3}$, đẳng thức xảy ra khi $x = y = z = 1$ hay $a = b = c$.

Vậy $\min P = \dfrac{2}{3}$, đạt được khi $a = b = c$. $\blacksquare$

## Bài tập

Mời các bạn hãy giải các bài tập sau đây theo phương pháp trên:

1. Xét các số thực dương $a, b, c$ thỏa mãn $ab + bc + ca = 1$. Tìm giá trị lớn nhất của biểu thức

$$P = \frac{a}{1 + a^2} + \frac{b}{1 + b^2} + \frac{3c}{\sqrt{1 + c^2}}.$$

2. Xét các số thực $a, b, c$ thuộc đoạn $\left[\dfrac{1}{3}; 3\right]$. Chứng minh rằng

$$\frac{a}{a + b} + \frac{b}{b + c} + \frac{c}{c + a} \ge \frac{7}{5}.$$

3. Xét các số thực $x, y, z$ thuộc đoạn $[1; 9]$ thỏa mãn $x \ge y, x \ge z$. Tìm giá trị lớn nhất và giá trị nhỏ nhất của biểu thức

$$P = \frac{x}{x + 2y} + \frac{y}{y + z} + \frac{z}{z + x}.$$

4. Xét các số thực $a, b, c$ thuộc đoạn $[0; 4]$ thỏa mãn $abc = 1$. Tìm giá trị lớn nhất của biểu thức

$$P = \frac{1}{\sqrt{1 + a^2}} + \frac{1}{\sqrt{1 + b^2}} + \frac{1}{\sqrt{1 + c}}.$$

5. Xét các số thực $x, y, z$ thuộc đoạn $[1; 4]$ thỏa mãn $x \ge y, x \ge z$. Tìm giá trị nhỏ nhất của biểu thức

$$P = \frac{x}{2x + 3y} + \frac{y}{y + z} + \frac{z}{z + x} \quad \text{(Câu V, khối A, 2011)}.$$
