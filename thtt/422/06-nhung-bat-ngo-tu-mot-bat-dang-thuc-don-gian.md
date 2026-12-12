---
layout: thtt_article
title: "Những bất ngờ từ một bất đẳng thức đơn giản"
slug: "06-nhung-bat-ngo-tu-mot-bat-dang-thuc-don-gian"
section: "Bạn đọc tìm tòi"
author: "Cao Minh Quang (GV THPT chuyên Nguyễn Bỉnh Khiêm, Vĩnh Long)"
issue: 422
month: "08"
year: 2012
magazine_pages: "10–12"
pages: "10–12"
lang: vi
permalink: /thtt/422/06-nhung-bat-ngo-tu-mot-bat-dang-thuc-don-gian/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/422/photos/header-ban-doc-tim-toi.webp' | relative_url }}" alt="Bạn đọc tìm tòi">
</figure>

Trong kì thi tuyển sinh vào Đại học năm 2011, ở môn Toán khối A có bài toán:

**CÂU V [Khối A, 2011].** *Cho $x, y, z$ là ba số thực thuộc đoạn $[1; 4]$ và $x \ge y, x \ge z$. Tìm giá trị nhỏ nhất của biểu thức*

$$P = \frac{x}{2x + 3y} + \frac{y}{y + z} + \frac{z}{z + x}.$$

Bài toán này được xem là bài khó và hay nhất của đề thi, có rất ít học sinh đã giải được bài toán này. Chúng ta hãy cùng xem xét "cội nguồn" của bài toán trên như thế nào?

Có lẽ thật bất ngờ khi bài toán này có "cội nguồn" từ bài toán hết sức đơn giản.

**Bài toán 1.** *Cho các số thực không âm $a, b$. Khi đó ta có các kết quả sau đây.*

a) *Kết quả 1:* *Nếu $ab \le 1$ thì* $\dfrac{1}{1 + a^2} + \dfrac{1}{1 + b^2} \le \dfrac{2}{1 + ab}$.

b) *Kết quả 2:* *Nếu $ab \ge 1$ thì* $\dfrac{1}{1 + a^2} + \dfrac{1}{1 + b^2} \ge \dfrac{2}{1 + ab}$.

**Lời giải.** Sử dụng phép biến đổi đại số, ta có

$$\frac{1}{1 + a^2} + \frac{1}{1 + b^2} - \frac{2}{1 + ab} = \left(\frac{1}{1 + a^2} - \frac{1}{1 + ab}\right) + \left(\frac{1}{1 + b^2} - \frac{1}{1 + ab}\right)$$

$$= \frac{b - a}{1 + ab}\left(\frac{a}{1 + a^2} - \frac{b}{1 + b^2}\right) = \frac{(b - a)^2(ab - 1)}{(1 + ab)(1 + a^2)(1 + b^2)}.$$

Từ biến đổi trên ta có ngay các kết quả cần chứng minh. Đẳng thức xảy ra khi và chỉ khi $a = b$ hoặc $ab = 1$. $\blacksquare$

Chúng ta sẽ cùng tìm hiểu một số bài toán khác có liên quan trực tiếp đến Bài toán 1.

**Bài toán 2 [Olympic Nga, 2000].** *Cho $a, b \in [0; 1]$. Chứng minh rằng*

$$\frac{1}{\sqrt{1 + a^2}} + \frac{1}{\sqrt{1 + b^2}} \le \frac{2}{\sqrt{1 + ab}}.$$

**Lời giải.** Vì $a, b \in [0; 1]$ nên $ab \le 1$. Sử dụng kết quả 1 của Bài toán 1, kết hợp với BĐT Cauchy – Schwarz, ta có

$$\left(\frac{1}{\sqrt{1 + a^2}} + \frac{1}{\sqrt{1 + b^2}}\right)^2 \le (1 + 1)\left(\frac{1}{1 + a^2} + \frac{1}{1 + b^2}\right) \le \frac{4}{1 + ab}$$

hay $\dfrac{1}{\sqrt{1 + a^2}} + \dfrac{1}{\sqrt{1 + b^2}} \le \dfrac{2}{\sqrt{1 + ab}}$. Đẳng thức xảy ra khi và chỉ khi $a = b$. $\blacksquare$

Với kết quả Bài toán 2, ta có thể giải được hệ phương trình sau đây.

**Bài toán 3 [Olympic Việt Nam, 2009].** *Giải hệ phương trình*

$$\begin{cases} \dfrac{1}{\sqrt{1 + 2x^2}} + \dfrac{1}{\sqrt{1 + 2y^2}} = \dfrac{2}{\sqrt{1 + 2xy}} \\ \sqrt{x(1 - 2x)} + \sqrt{y(1 - 2y)} = \dfrac{2}{9}. \end{cases}$$

**Lời giải.** Điều kiện $x(1 - 2x) \ge 0$ và $y(1 - 2y) \ge 0$ hay $x, y \in \left[0; \dfrac{1}{2}\right]$.

Với các số thực $a \ge 0, b \ge 0$, ta đặt $a^2 = 2x^2$, $b^2 = 2y^2$ thì $x = \dfrac{a}{\sqrt{2}}$, $y = \dfrac{b}{\sqrt{2}}$.

Từ PT thứ nhất của hệ, ta có PT

$$\frac{1}{\sqrt{1 + a^2}} + \frac{1}{\sqrt{1 + b^2}} = \frac{2}{\sqrt{1 + ab}}.$$

Chú ý rằng, từ điều kiện $x, y \in \left[0; \dfrac{1}{2}\right]$, ta có $a, b \in \left[0; \dfrac{\sqrt{2}}{2}\right]$. Sử dụng kết quả Bài toán 2, suy ra $a = b$ hay $x = y$. Thế vào PT thứ hai của hệ, ta được $\sqrt{x(1 - 2x)} = \dfrac{1}{9}$

$$\Leftrightarrow 162x^2 - 81x + 1 = 0 \Leftrightarrow x_{1,2} = \frac{9 \pm \sqrt{73}}{36}$$

(đều thỏa mãn điều kiện ban đầu).

Vậy hệ phương trình có hai nghiệm $(x; y)$ là

$$\left(\frac{9 + \sqrt{73}}{36}; \frac{9 + \sqrt{73}}{36}\right);\; \left(\frac{9 - \sqrt{73}}{36}; \frac{9 - \sqrt{73}}{36}\right). \quad \blacksquare$$

**Bài toán 4 [Việt Nam TST, 2005].** *Cho $a, b, c$ là các số thực dương. Chứng minh rằng*

$$\frac{a^3}{(a + b)^3} + \frac{b^3}{(b + c)^3} + \frac{c^3}{(c + a)^3} \ge \frac{3}{8}.$$

**Lời giải.** BĐT cần chứng minh tương đương với

$$\frac{1}{(1 + x)^3} + \frac{1}{(1 + y)^3} + \frac{1}{(1 + z)^3} \ge \frac{3}{8}$$

với $x = \dfrac{b}{a}, y = \dfrac{c}{b}, z = \dfrac{a}{c}$.

Bằng phép thế như trên suy ra $x, y, z$ là các số dương và $xyz = 1$. Vì $xyz = 1$ nên trong ba số $x, y, z$ phải có một số nhỏ hơn hoặc bằng $1$. Giả sử $z \le 1$ thì $xy \ge 1$. Áp dụng BĐT Cauchy, kết hợp bất đẳng thức Cauchy – Schwarz, ta có

$$\frac{1}{(1 + x)^3} + \frac{1}{(1 + x)^3} + \frac{1}{8} \ge 3\sqrt[3]{\frac{1}{(1 + x)^6} \cdot \frac{1}{8}} = \frac{3}{2} \cdot \frac{1}{(1 + x)^2} \ge \frac{3}{4} \cdot \frac{1}{1 + x^2}.$$

Do đó $\dfrac{1}{(1 + x)^3} \ge \dfrac{3}{8} \cdot \dfrac{1}{1 + x^2} - \dfrac{1}{16}$.

Tương tự $\dfrac{1}{(1 + y)^3} \ge \dfrac{3}{8} \cdot \dfrac{1}{1 + y^2} - \dfrac{1}{16}$.

Hơn nữa $\dfrac{1}{(1 + z)^3} \ge \dfrac{3}{4} \cdot \dfrac{1}{(1 + z)^2} - \dfrac{1}{16}$.

Từ đó ta cần chứng minh

$$\frac{3}{8}\left(\frac{1}{1 + x^2} + \frac{1}{1 + y^2}\right) + \frac{3}{4} \cdot \frac{1}{(1 + z)^2} - \frac{3}{16} \ge \frac{3}{8} \Leftrightarrow \frac{1}{1 + x^2} + \frac{1}{1 + y^2} + \frac{2}{(1 + z)^2} \ge \frac{3}{2}.$$

Từ điều kiện $x > 0, y > 0, xy \ge 1$, sử dụng kết quả 2 của Bài toán 1, ta có

$$\frac{1}{1 + x^2} + \frac{1}{1 + y^2} \ge \frac{2}{1 + xy} = \frac{2}{1 + \frac{1}{z}} = \frac{2z}{z + 1}.$$

Để kết thúc bài toán, ta chỉ cần chứng minh

$$\frac{2z}{z + 1} + \frac{2}{(z + 1)^2} \ge \frac{3}{2}.$$

Nhưng bất đẳng thức cuối luôn đúng, vì nó tương đương với $(z - 1)^2 \ge 0$.

Đẳng thức xảy ra khi $x = y = z = 1$ hay $a = b = c$. $\blacksquare$

**Bài toán 5 [Vasile Cîrtoaje, Olympic 30/4, lần thứ XV, 2009].** *Cho $a, b, c$ là các số thực dương. Chứng minh rằng*

$$\sqrt{\frac{2a}{a + b}} + \sqrt{\frac{2b}{b + c}} + \sqrt{\frac{2c}{c + a}} \le 3.$$

**Lời giải.** Đặt $x = \sqrt{\dfrac{b}{a}}, y = \sqrt{\dfrac{c}{b}}, z = \sqrt{\dfrac{a}{c}}$ thì $x, y, z$ là các số dương và $xyz = 1$. BĐT cần chứng minh trở thành

$$\sqrt{\frac{2}{1 + x^2}} + \sqrt{\frac{2}{1 + y^2}} + \sqrt{\frac{2}{1 + z^2}} \le 3.$$

Không mất tính tổng quát, giả sử $z = \max\{x, y, z\}$. Từ điều kiện $xyz = 1$, ta suy ra $z \ge 1$ và $xy \le 1$.

Sử dụng kết quả của Bài toán 1, kết hợp với BĐT Cauchy – Schwarz, ta có

$$\sqrt{\frac{2}{1 + x^2}} + \sqrt{\frac{2}{1 + y^2}} \le \sqrt{(1 + 1)\left(\frac{2}{1 + x^2} + \frac{2}{1 + y^2}\right)} \le 2\sqrt{\frac{2}{1 + xy}} = 2\sqrt{\frac{2z}{z + 1}}.$$

Do đó ta cần chứng minh BĐT

$$2\sqrt{\frac{2z}{z + 1}} + \sqrt{\frac{2}{1 + z^2}} \le 3.$$

Chú ý rằng $\sqrt{\dfrac{2}{1 + z^2}} \le \dfrac{2}{1 + z}$ nên ta chỉ cần chứng minh $2\sqrt{\dfrac{2z}{z + 1}} + \dfrac{2}{z + 1} \le 3$. Nhưng BĐT này luôn đúng vì nó tương đương với $\left(\sqrt{2z} - \sqrt{z + 1}\right)^2 \ge 0$.

Đẳng thức xảy ra khi và chỉ khi $x = y = z = 1$. $\blacksquare$

Trước khi kết thúc bài viết, chúng ta hãy cùng tham khảo thêm cách giải Câu V trong đề thi tuyển sinh Đại học khối A năm 2011.

**Bài toán 6 [Câu V Khối A, 2011].** *Cho $x, y, z$ là ba số thực thuộc đoạn $[1; 4]$ và $x \ge y, x \ge z$. Tìm giá trị nhỏ nhất của biểu thức*

$$P = \frac{x}{2x + 3y} + \frac{y}{y + z} + \frac{z}{z + x}.$$

**Lời giải.** Viết lại biểu thức $P$ dưới dạng

$$P = \frac{1}{2 + 3a} + \frac{1}{1 + b} + \frac{1}{1 + c}.$$

Trong đó $a = \dfrac{y}{x}, b = \dfrac{z}{y}, c = \dfrac{x}{z}$, suy ra $a > 0, b > 0, c > 0$ và $abc = 1$. Lưu ý rằng $bc = \dfrac{x}{y} \ge 1$ nên áp dụng kết quả 2 của Bài toán 1, ta có

$$\frac{1}{1 + b} + \frac{1}{1 + c} \ge \frac{2}{1 + \sqrt{bc}}.$$

Bằng cách đặt $t = \sqrt{bc}$, với điều kiện $x, y \in [1; 4]$, $x \ge y$, suy ra $t \in [1; 2]$.

Bây giờ, chỉ còn việc tìm giá trị nhỏ nhất của biểu thức $P = \dfrac{t^2}{2t^2 + 3} + \dfrac{2}{t + 1}$, với $t \in [1; 2]$.

Ta có

$$P = \left(\frac{t^2}{2t^2 + 3} - \frac{4}{11}\right) + \left(\frac{2}{t + 1} - \frac{2}{3}\right) + \frac{34}{33} = \frac{(2 - t)(35t^2 - 27t + 48)}{33(t + 1)(2t^2 + 3)} + \frac{34}{33} \ge \frac{34}{33}, \quad \text{vì } t \in [1; 2].$$

Do đó $\min P = \dfrac{34}{33}$, đạt được khi và chỉ khi

$$\begin{cases} t = \sqrt{bc} = 2 \\ b = c \end{cases} \Leftrightarrow \begin{cases} \dfrac{x}{y} = 4 \\ \dfrac{z}{y} = \dfrac{x}{z}. \end{cases}$$

Lưu ý rằng $1 \le y \le x \le 4$, nên $\dfrac{x}{y} = 4$ khi và chỉ khi $x = 4, y = 1$. Từ đó suy ra $z = 2$.

Như vậy, chỉ với các kết quả đơn giản ở Bài toán 1, ta đã giải được các bài toán khó hơn trong các kì thi học sinh giỏi và thi tuyển sinh vào Đại học. Hi vọng rằng, trong quá trình học tập, các bạn cần xây dựng tinh thần học tập cầu tiến, sáng tạo và luôn nắm vững những kết quả đơn giản như Bài toán 1.

## BÀI TẬP

1. Cho $a, b$ là các số thực dương. Chứng minh rằng
$$\frac{1}{1 + 2a} + \frac{1}{1 + 2b} \ge \frac{2}{ab + 2}.$$

2. Cho $a, b$ là các số thực không âm. Chứng minh rằng
$$\frac{1}{(1 + a)^2} + \frac{1}{(1 + b)^2} \ge \frac{1}{1 + ab}.$$

3. Cho $a, b, c$ là các số thực dương thỏa mãn điều kiện $ab + bc + ca = 3$. Chứng minh rằng
$$\frac{1}{a^2 + 1} + \frac{1}{b^2 + 1} + \frac{1}{c^2 + 1} \ge \frac{3}{2}.$$

4. Cho $a, b, c$ là các số thực dương thỏa mãn điều kiện $abc = 1$. Chứng minh rằng
$$\frac{1}{(1 + a)^2} + \frac{1}{(1 + b)^2} + \frac{1}{(1 + c)^2} + \frac{2}{(1 + a)(1 + b)(1 + c)} \ge 1.$$

5. Cho $a, b, c, d$ là các số thực dương thỏa mãn điều kiện $abcd = 1$. Chứng minh rằng
$$\frac{1}{(1 + a)^2} + \frac{1}{(1 + b)^2} + \frac{1}{(1 + c)^2} + \frac{1}{(1 + d)^2} \ge 1.$$
