---
layout: thtt_article
title: "Phương pháp Dồn biến \"Thừa – Trừ\" (Tiếp theo kì trước)"
slug: "08-phuong-phap-don-bien-thua-tru-tiep-theo"
section: "Phương pháp giải toán"
author: "Võ Quốc Bá Cẩn (SV ĐH Y Dược Cần Thơ)"
issue: 391
month: "01"
year: 2010
magazine_pages: "10–11, 27"
pages: "10–11, 27"
lang: vi
permalink: /thtt/391/08-phuong-phap-don-bien-thua-tru-tiep-theo/
---

### Thí dụ 3

*Cho các số dương $a, b, c$. Chứng minh bất đẳng thức sau*

$$\frac{ab}{a^2 + b^2 + 3c^2} + \frac{bc}{b^2 + c^2 + 3a^2} + \frac{ca}{c^2 + a^2 + 3b^2} \le \frac{3}{5}.$$

**Lời giải.** Không mất tính tổng quát, giả sử $c = \min\{a, b, c\}$. Trước hết, ta chứng minh:

$$\frac{bc}{b^2 + c^2 + 3a^2} + \frac{ca}{c^2 + a^2 + 3b^2} \le \frac{c(a + b) + \dfrac{18}{25}(a - b)^2}{2a^2 + 2b^2 + c^2}.$$

Thật vậy, BĐT này tương đương với:

$$c\left(\frac{b(2a^2 + 2b^2 + c^2)}{b^2 + c^2 + 3a^2} + \frac{a(2a^2 + 2b^2 + c^2)}{c^2 + a^2 + 3b^2} - a - b\right) \le \frac{18}{25}(a - b)^2.$$

Tức là:

$$c\left(\frac{a(a^2 - b^2)}{c^2 + a^2 + 3b^2} + \frac{b(b^2 - a^2)}{b^2 + c^2 + 3a^2}\right) \le \frac{18}{25}(a - b)^2,$$

$$\frac{c(a - b)^2 (a + b)(3a^2 + 3b^2 + c^2 + 2ab)}{(3a^2 + b^2 + c^2)(a^2 + 3b^2 + c^2)} \le \frac{18}{25}(a - b)^2,$$

hay

$$9c(a + b) \cdot 2(3a^2 + 3b^2 + c^2 + 2ab) \le \frac{18^2}{25}(3a^2 + b^2 + c^2)(a^2 + 3b^2 + c^2).$$

Từ BĐT AM-GM và Cauchy – Schwarz, ta được:

$$9c(a + b) \cdot 2(3a^2 + 3b^2 + c^2 + 2ab) \le \left(\frac{9c(a + b) + 2(3a^2 + 3b^2 + c^2 + 2ab)}{2}\right)^2,$$

và

$$(3a^2 + b^2 + c^2)(a^2 + 3b^2 + c^2) \ge (a^2 + b^2 + 2ab + c^2)^2.$$

Lại có:

$$36(a^2 + b^2 + 2ab + c^2) - 5\big(9c(a + b) + 2(3a^2 + 3b^2 + c^2 + 2ab)\big)$$

$$= 6a^2 + 6b^2 + 26c^2 - 45c(a + b) + 52ab = 26(c - a)(c - b) + 6a^2 + 6b^2 - 19c(a + b) + 26ab$$

$$\ge 6a^2 + 6b^2 - 19c(a + b) + 26ab \ge 38ab - 19c(a + b) \ge 0,$$

nên BĐT trên đúng.

Tiếp theo, ta sẽ chứng minh:

$$\frac{ab}{a^2 + b^2 + 3c^2} + \frac{c(a + b) + \dfrac{18}{25}(a - b)^2}{2a^2 + 2b^2 + c^2} \le \frac{a^2 + b^2}{2(a^2 + b^2 + 3c^2)} + \frac{c\sqrt{2(a^2 + b^2)}}{2a^2 + 2b^2 + c^2},$$

hay

$$\frac{(a - b)^2}{2(a^2 + b^2 + 3c^2)} + \frac{c(a - b)^2}{(2a^2 + 2b^2 + c^2)\big(\sqrt{2(a^2 + b^2)} + a + b\big)} \ge \frac{18(a - b)^2}{25(2a^2 + 2b^2 + c^2)}.$$

Do $\sqrt{2(a^2 + b^2)} + a + b \le 2\sqrt{2(a^2 + b^2)}$, nên ta chỉ cần chứng minh:

$$\frac{1}{2(2t^2 + 3c^2)} + \frac{c}{4t(4t^2 + c^2)} \ge \frac{18}{25(4t^2 + c^2)} \qquad \left(t = \sqrt{\frac{a^2 + b^2}{2}}\right),$$

hay $\dfrac{2(4t^2 + c^2)}{2t^2 + 3c^2} + \dfrac{c}{t} \ge \dfrac{72}{25}$.

Ta có:

$$\frac{2(4t^2 + c^2)}{2t^2 + 3c^2} + \frac{c}{t} - 3 = \frac{(t - c)(2t^2 + 4tc - 3c^2)}{t(2t^2 + 3c^2)} \ge 0,$$

mà $\dfrac{72}{25} < 3$ nên BĐT trên hiển nhiên đúng.

Cuối cùng, ta đi chứng minh BĐT:

$$\frac{t^2}{2t^2 + 3c^2} + \frac{2tc}{4t^2 + c^2} \le \frac{3}{5}.$$

Thật vậy:

$$\frac{t^2}{2t^2 + 3c^2} + \frac{2tc}{4t^2 + c^2} - \frac{3}{5} = -\frac{(t - c)^2 (2t - 3c)^2}{5(2t^2 + 3c^2)(4t^2 + c^2)} \le 0,$$

nên BĐT trên hiển nhiên đúng. Đẳng thức xảy ra khi và chỉ khi $a = b = c$ hoặc $a = b = \dfrac{3}{2}c$ cùng các hoán vị. $\blacksquare$

### Thí dụ 4

*Cho các số dương $a, b, c$ thỏa mãn $a + b + c = 3$. Chứng minh rằng*

$$\frac{4a^2 - 27}{b^2 + c^2} + \frac{4b^2 - 27}{c^2 + a^2} + \frac{4c^2 - 27}{a^2 + b^2} + \frac{69}{2} \ge 0.$$

**Lời giải.** Với chú ý rằng $\dfrac{4a^2 - 27}{b^2 + c^2} + 4 = \dfrac{4(a^2 + b^2 + c^2) - 27}{b^2 + c^2}$, viết lại BĐT cần chứng minh dưới dạng:

$$(4a^2 + 4b^2 + 4c^2 - 27)\left(\frac{1}{a^2 + b^2} + \frac{1}{b^2 + c^2} + \frac{1}{c^2 + a^2}\right) + \frac{45}{2} \ge 0.$$

Không mất tính tổng quát, giả sử $a = \max\{a, b, c\}$. Áp dụng BĐT Cauchy – Schwarz, ta có $4a^2 + 4b^2 + 4c^2 - 27 \ge 4a^2 + 2(b + c)^2 - 27$, nên BĐT trên được suy ra từ:

$$\big(4a^2 + 2(b + c)^2 - 27\big)\left(\frac{1}{a^2 + b^2} + \frac{1}{b^2 + c^2} + \frac{1}{c^2 + a^2}\right) + \frac{45}{2} \ge 0.$$

Nếu $4a^2 + 2(b + c)^2 - 27 \ge 0$ thì BĐT này hiển nhiên đúng. Trong trường hợp ngược lại, áp dụng BĐT mà ta đã thiết lập trong Thí dụ 2 ở trong số 390 (12/2009), ta có:

$$\frac{1}{a^2 + b^2 + k} + \frac{1}{b^2 + c^2 + k} + \frac{1}{c^2 + a^2 + k} \le \frac{2}{a^2 + \dfrac{(b + c)^2}{4} + k} + \frac{1}{\dfrac{(b + c)^2}{2} + k}, \quad \text{với mọi } k \ge 0.$$

Từ đó, đặt $t = \dfrac{b + c}{2}$ và cho $k = 0$, thu được:

$$\frac{1}{a^2 + b^2} + \frac{1}{b^2 + c^2} + \frac{1}{c^2 + a^2} \le \frac{2}{a^2 + t^2} + \frac{1}{2t^2}.$$

Do $4a^2 + 8t^2 - 27 \le 0$ nên:

$$(4a^2 + 8t^2 - 27)\left(\frac{1}{a^2 + b^2} + \frac{1}{b^2 + c^2} + \frac{1}{c^2 + a^2}\right) \ge (4a^2 + 8t^2 - 27)\left(\frac{2}{a^2 + t^2} + \frac{1}{2t^2}\right).$$

Vì thế, chỉ cần chứng minh:

$$\big(4a^2 + 8t^2 - 3(a + 2t)^2\big)\left(\frac{2}{a^2 + t^2} + \frac{1}{2t^2}\right) + \frac{45}{2} \ge 0.$$

Ta thấy BĐT này tương đương với:

$$\frac{(a - t)^2 (a - 5t)^2}{2t^2(a^2 + t^2)} \ge 0,$$

là một BĐT hiển nhiên đúng. Đẳng thức xảy ra khi và chỉ khi $a = b = c = 1$ hoặc $a = \dfrac{15}{7}$; $b = c = \dfrac{3}{7}$ và các hoán vị tương ứng. $\blacksquare$

**Nhận xét 2.** Tập hợp tất cả các giá trị của $k$ để bất đẳng thức

$$\frac{a^2 + k}{b^2 + c^2} + \frac{b^2 + k}{c^2 + a^2} + \frac{c^2 + k}{a^2 + b^2} \ge 3(k + 1)$$

đúng với mọi $a, b, c$ dương sao cho $a + b + c = 3$ là $-\dfrac{27}{4} \le k \le \dfrac{9}{7}$. Mời bạn đọc cùng chứng minh kết quả này.

### Bài tập đề nghị

1. Giả sử $a, b, c$ là các số thực không âm thỏa mãn $a + b + c = 1$.

   a) Chứng minh rằng:
   - i) $\sqrt{a^2 + bc} + \sqrt{b^2 + ca} + \sqrt{c^2 + ab} \le \dfrac{3}{2}$.
   - ii) $\dfrac{1}{\sqrt{(a^2 + ab + b^2)(a^2 + ac + c^2)}} + \dfrac{1}{\sqrt{(b^2 + bc + c^2)(b^2 + ba + a^2)}} + \dfrac{1}{\sqrt{(c^2 + ca + a^2)(c^2 + cb + b^2)}} \ge 4 + \dfrac{8}{\sqrt{3}}$.

   b) Tìm hằng số $k$ lớn nhất để mỗi bất đẳng thức sau luôn đúng:
   - i) $\sqrt{a + k(b - c)^2} + \sqrt{b + k(c - a)^2} + \sqrt{c + k(a - b)^2} \le \sqrt{3}$ *(bản in ghi $\le 3$, với $a+b+c=1$ hay $a+b+c=3$)*.
   - ii) $\dfrac{1}{\sqrt{a + k(b - c)^2}} + \dfrac{1}{\sqrt{b + k(c - a)^2}} + \dfrac{1}{\sqrt{c + k(a - b)^2}} \ge 3\sqrt{3}$.

2. Giả sử $a, b, c$ là các số thực không âm thỏa mãn $a + b + c = 3$. Chứng minh rằng:

$$\frac{1}{(b + c)^2 + 6} + \frac{1}{(c + a)^2 + 6} + \frac{1}{(a + b)^2 + 6} \ge \frac{3}{10}.$$

3. Cho các số thực dương $a, b, c$ thỏa mãn $abc = 1$. Chứng minh bất đẳng thức:

$$\sqrt{8a^2 + 1} + \sqrt{8b^2 + 1} + \sqrt{8c^2 + 1} \le 3(a + b + c).$$

---

### Chào Xuân Canh Dần

*Đón chúa Sơn Lâm đón Tết Dần*
*Rượu nồng vui chút để chào Xuân.*
*Người yêu tuổi Hổ nhanh xa tiến*
*Kẻ khoái năm Trâu khỏe bội phần.*

*Giải toán xới cày tìm hướng mới,*
*Làm thơ trăn trở nghĩ cách tân.*
*Mong sao Tạp chí Văn, Toán trẻ*
*Nối kết tâm duyên xích lại gần.*

**ĐÀO TAM** *(ĐH Vinh)*
