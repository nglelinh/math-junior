---
layout: thtt_article
title: "Phân tích lôgic trong chứng minh bất đẳng thức vô tỉ"
slug: 01-phan-tich-logic-trong-chung-minh-bat-dang-thuc-vo-ti
section: "Dành cho Trung học cơ sở"
author: "Nguyễn Văn Nho (GV THPT Nguyễn Duy Trinh, Nghệ An)"
issue: 487
month: "01"
year: 2018
magazine_pages: "1–2"
pages: [3, 4]
lang: vi
permalink: /thtt/487/01-phan-tich-logic-trong-chung-minh-bat-dang-thuc-vo-ti/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/487/photos/header-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học cơ sở">
</figure>

Bài viết giới thiệu bạn đọc phương pháp phân tích lôgic để chứng minh một số dạng BĐT vô tỉ (BĐT có biến số trong dấu căn thức). Định hướng tổng quát của việc chứng minh BĐT vô tỉ là tìm cách khử căn, có thể khử căn theo BĐT Cauchy hoặc theo hằng đẳng thức.

## Một số dạng khử căn

**BĐT Cauchy:**

$$\sqrt{ab} \le \frac{a+b}{2} \quad (a \ge 0,\, b \ge 0).$$

$$\sqrt[3]{abc} \le \frac{a+b+c}{3} \quad (a \ge 0,\, b \ge 0,\, c \ge 0).$$

**BĐT Bunyakovsky:**

$$\sqrt{(a^2+b^2+c^2)(x^2+y^2+z^2)} \ge |ax+by+cz|,$$

$$\sqrt{m(a+b)^2 + n(a-b)^2} \ge m|a+b| \quad (m > 0,\, n > 0).$$

*(Ở các đánh giá trên thay biểu thức vế trái bởi biểu thức vế phải thì sẽ khử được căn thức).*

## Các thí dụ minh họa

### Thí dụ 1
Cho các số dương $x, y, z$. Chứng minh rằng:

$$\frac{(x+1)(y+1)^2}{3\sqrt[3]{x^2y^2}+1} + \frac{(y+1)(z+1)^2}{3\sqrt[3]{y^2z^2}+1} + \frac{(z+1)(x+1)^2}{3\sqrt[3]{z^2x^2}+1} \ge x + y + z + 3.$$

**Phân tích.** Vì mẫu số của các số hạng chứa căn thức nên chúng ta sử dụng BĐT Cauchy để khử căn, nhằm rút gọn phân số chúng ta đánh giá mẫu số của các phân thức đó theo các nhân tử $(1+x)$, $(1+y)$ từ đó ta có đánh giá sau:

$$xy + x + y \ge 3\sqrt[3]{x^2y^2} \Leftrightarrow (1+x)(1+y) \ge 3\sqrt[3]{x^2y^2} + 1$$

$$\Leftrightarrow \frac{(x+1)(y+1)^2}{3\sqrt[3]{x^2y^2}+1} \ge y + 1.$$

Thiết lập các BĐT tương tự và cộng các BĐT cùng chiều vừa thu được ta có BĐT cần chứng minh. Đẳng thức xảy ra khi và chỉ khi $x = y = z = 1$.

### Thí dụ 2
Cho $x, y, z$ là các số thực dương thỏa mãn $xy + yz + zx = 3$. Chứng minh BĐT:

$$\frac{x^2}{\sqrt{x^3+8}} + \frac{y^2}{\sqrt{y^3+8}} + \frac{z^2}{\sqrt{z^3+8}} \ge 1.$$

**Phân tích.** Vì các số hạng chứa căn thức ở mẫu nên chúng ta khử căn bằng cách áp dụng BĐT Cauchy. Để sử dụng BĐT Cauchy cho hai số chúng ta cần phân tích biểu thức trong căn thức theo tích hai nhân tử như sau:

$$x^3 + 8 = (x+2)(x^2-2x+4).$$

Dự đoán điểm rơi $x = y = z = 1$, khi đó thì $x + 2 = x^2 - 2x + 4 = 3$, từ đó có đánh giá:

$$\sqrt{x^3+8} \le \frac{x+2+x^2-2x+4}{2} = \frac{x^2-x+6}{2}.$$

Ta đưa về chứng minh BĐT:

$$P = \frac{2x^2}{x^2-x+6} + \frac{2y^2}{y^2-y+6} + \frac{2z^2}{z^2-z+6} \ge 1.$$

Áp dụng BĐT Schwarz ta có:

$$P \ge \frac{2(x+y+z)^2}{x^2+y^2+z^2 - (x+y+z) + 18}.$$

Do đó để $P \ge 1$ chỉ cần chứng minh:

$$\frac{2(x+y+z)^2}{x^2+y^2+z^2 - (x+y+z) + 18} \ge 1.$$

Bằng phương pháp biến đổi tương đương đưa về:

$$(x+y+z)^2 + 2(xy+yz+zx) + (x+y+z) \ge 18$$

$$\Leftrightarrow (x+y+z)^2 + (x+y+z) \ge 12. \qquad (*)$$

Vì $x+y+z = \sqrt{(x+y+z)^2} \ge \sqrt{3(xy+yz+zx)} = 3$ nên $(*)$ luôn đúng.

### Thí dụ 3
Cho $a, b, c$ là các số thực dương tùy ý. Chứng minh rằng:

$$\frac{a}{\sqrt{7a^2+b^2+c^2}} + \frac{b}{\sqrt{a^2+7b^2+c^2}} + \frac{c}{\sqrt{a^2+b^2+7c^2}} \le 1.$$

**Phân tích.** Áp dụng BĐT Bunyakovsky để khử căn ở mẫu ta có:

$$\sqrt{\left[(\sqrt{7})^2 + 1^2 + 1^2\right]\left[(\sqrt{7}a)^2 + b^2 + c^2\right]} \ge 7a + b + c$$

$$\Leftrightarrow \sqrt{7a^2+b^2+c^2} \ge \frac{1}{3}(7a+b+c).$$

Để thực hiện phép tính tổng các phân số mới, chúng ta cần điều chỉnh sao cho các phân số mới tạo thành có chung mẫu số bằng cách đánh giá nhờ BĐT Schwarz như sau:

$$\frac{a}{\sqrt{7a^2+b^2+c^2}} \le \frac{3a}{7a+b+c} = \frac{a}{3}\left(\frac{(2+1)^2}{6a + (a+b+c)}\right) \le \frac{a}{3}\left(\frac{2^2}{6a} + \frac{1^2}{a+b+c}\right) = \frac{2}{9} + \frac{a}{3(a+b+c)}.$$

Thiết lập các BĐT tương tự rồi cộng lại ta có BĐT cần chứng minh.

**Nhận xét.** Các thí dụ trên ta đã sử dụng BĐT Cauchy và BĐT Bunyakovsky để khử căn.

### Thí dụ 4
Với ba số thực dương $a, b, c$ thỏa mãn $\dfrac{1}{a^2} + \dfrac{1}{b^2} + \dfrac{1}{c^2} = 1$. Tìm GTLN của

$$P = \frac{1}{\sqrt{5a^2+2ab+2b^2}} + \frac{1}{\sqrt{5b^2+2bc+2c^2}} + \frac{1}{\sqrt{5c^2+2ca+2a^2}}.$$

**Phân tích.** Vì biểu thức trong căn ở mẫu thức là đẳng cấp bậc hai đối với hai biến số nên chúng ta phân tích bình phương theo điểm rơi ($a = b = c$) để khử căn: $5a^2 + 2ab + 2b^2 = (2a+b)^2 + (a-b)^2$.

$$\Rightarrow \frac{1}{\sqrt{5a^2+2ab+2b^2}} = \frac{1}{\sqrt{(2a+b)^2 + (a-b)^2}} \le \frac{1}{2a+b}.$$

Từ đó ta được:

$$P \le \frac{1}{2a+b} + \frac{1}{2b+c} + \frac{1}{2c+a}.$$

Ta có: $\dfrac{1}{2a+b} \le \dfrac{1}{9}\left(\dfrac{2}{a} + \dfrac{1}{b}\right) \Leftrightarrow \dfrac{9}{2a+b} \le \dfrac{2}{a} + \dfrac{1}{b}. \qquad (*)$

Theo BĐT Schwarz ta có:

$$\frac{2}{a} + \frac{1}{b} = \frac{2^2}{2a} + \frac{1^2}{b} \ge \frac{(2+1)^2}{2a+b} = \frac{9}{2a+b}.$$

Vậy $(*)$ đúng. Tương tự, ta có:

$$\frac{1}{2b+c} \le \frac{1}{9}\left(\frac{2}{b} + \frac{1}{c}\right); \qquad \frac{1}{2c+a} \le \frac{1}{9}\left(\frac{2}{c} + \frac{1}{a}\right).$$

Do đó:

$$P \le \frac{1}{3}\left(\frac{1}{a} + \frac{1}{b} + \frac{1}{c}\right) \le \frac{1}{3}\sqrt{3\left(\frac{1}{a^2} + \frac{1}{b^2} + \frac{1}{c^2}\right)} = \frac{\sqrt{3}}{3}.$$

Vậy $P \le \dfrac{\sqrt{3}}{3}$. Đẳng thức xảy ra khi và chỉ khi $a = b = c = \sqrt{3}$. Do đó $\max P = \dfrac{\sqrt{3}}{3}$.

## Bài tập

1. Cho các số thực dương $a, b, c$ thỏa mãn: $ab + bc + ca = 1$. Chứng minh rằng:
   $$\frac{a}{\sqrt{1+a^2}} + \frac{b}{\sqrt{1+b^2}} + \frac{c}{\sqrt{1+c^2}} \le \frac{3}{2}.$$
2. Với các số thực $x, y, z$ đều thuộc khoảng $(0; 1)$ thỏa mãn: $xy + yz + zx = 1$. Chứng minh rằng:
   $$\frac{x}{1-x^2} + \frac{y}{1-y^2} + \frac{z}{1-z^2} \ge \frac{3\sqrt{3}}{2}.$$
3. Với các số dương thay đổi $x, y, z$ thỏa mãn: $3xyz \ge x + y + z$. Tìm GTNN của biểu thức:
   $$P = \frac{xy + yz + zx - 1}{\sqrt{3x^2+1} + \sqrt{3y^2+1} + \sqrt{3z^2+1}}.$$
4. Cho $a, b, c$ là các số thực dương thỏa mãn: $ab + bc + ca \le 3abc$. Chứng minh:
   $$\sqrt{\frac{a^2+b^2}{a+b}} + \sqrt{\frac{b^2+c^2}{b+c}} + \sqrt{\frac{c^2+a^2}{c+a}} + 3 \le \sqrt{2}\left(\sqrt{a+b} + \sqrt{b+c} + \sqrt{c+a}\right).$$
5. Cho $a > b > c > 0$. Tìm GTNN của biểu thức:
   $$P = \frac{b}{a-b} + \frac{c}{b-c} + \frac{a^2}{8c(\sqrt{ac}-c)}.$$
