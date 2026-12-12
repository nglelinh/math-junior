---
layout: thtt_article
title: "Chứng minh bất đẳng thức bằng phương pháp điều chỉnh số mũ"
slug: "06-chung-minh-bat-dang-thuc-bang-phuong-phap-dieu-chinh-so-mu"
section: "Diễn đàn phương pháp giải toán"
author: "Nguyễn Văn Nho"
issue: 457
month: "07"
year: 2015
magazine_pages: "12–15"
pages: "12–15"
lang: vi
permalink: /thtt/457/06-chung-minh-bat-dang-thuc-bang-phuong-phap-dieu-chinh-so-mu/
---

*Nguyễn Văn Nho (GV THPT Nguyễn Duy Trinh, Nghi Lộc, Nghệ An)*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/457/photos/banner-ppgt.webp' | relative_url }}" alt="Diễn đàn phương pháp giải toán — THTT Số 457">
  <figcaption>Chuyên mục Diễn đàn phương pháp giải toán</figcaption>
</figure>

Bài toán chứng minh bất đẳng thức (BĐT) có sự đánh giá thay đổi số mũ của các lũy thừa thường làm cho học sinh lúng túng. Bài viết giới thiệu cho bạn đọc phương pháp sử dụng BĐT Cauchy để điều chỉnh số mũ của các lũy thừa trong chứng minh BĐT hoặc tìm giá trị lớn nhất (GTLN) và giá trị nhỏ nhất (GTNN).

### I. PHƯƠNG PHÁP

Để đánh giá từ lũy thừa $x^\alpha$ sang lũy thừa $x^\beta$ (với $x$ là số thực dương), ta thường làm như sau:

- Xác định điểm rơi của BĐT;
- Dựa vào điểm rơi, đưa vào phần tử phụ (phần tử phụ thường là hằng số hoặc tổng quát là biểu thức có dạng $x^\gamma$), dựa vào BĐT Cauchy chúng ta thiết lập đánh giá sau:

$$mx^\alpha + nx^\gamma \ge (m + n)\sqrt[m+n]{x^{m\alpha} \cdot x^{n\gamma}} = (m + n)x^{\frac{m\alpha + n\gamma}{m + n}} \tag{*}$$

(với $m, n$ là các số nguyên dương). Từ (\*) để có đánh giá từ $x^\alpha$ sang $x^\beta$ ta cần chọn các số nguyên dương $m$ và $n$ sao cho $\dfrac{m\alpha + n\gamma}{m + n} = \beta$.

### II. MỘT SỐ THÍ DỤ

**Thí dụ 1.** *Giả sử $x, y, z, t, s$ là các số thực dương thay đổi thỏa mãn:*

$$x^7 + y^7 + z^7 + t^7 + s^7 \le 5.$$

*Tìm GTLN của biểu thức:*

$$P = x^6 + y^6 + z^6 + t^6 + s^6.$$

**Phân tích.** Để sử dụng được giả thiết, ta phải thiết lập đánh giá từ $x^7$ sang $x^6$, nghĩa là giảm số mũ, ta chọn phần tử phụ là hằng số, dựa vào điểm rơi $x = y = z = t = s = 1$, nên ta chọn phần tử đó là $1$, khi đó với $m, n$ là các số nguyên dương thì theo BĐT Cauchy ta có:

$$mx^7 + n = \underbrace{x^7 + x^7 + \dots + x^7}_{m \text{ số hạng}} + \underbrace{1 + 1 + \dots + 1}_{n \text{ số hạng}} \ge (m + n)\sqrt[m+n]{x^{7m}} = (m + n)x^{\frac{7m}{m + n}}.$$

Để có $x^6$ ta chọn $\dfrac{7m}{m + n} = 6 \Leftrightarrow m = 6n$, từ đó chọn $m = 6, n = 1$.

**Lời giải.** Theo BĐT Cauchy, ta có:

$$x^7 + x^7 + x^7 + x^7 + x^7 + x^7 + 1 \ge 7\sqrt[7]{x^{42}} = 7x^6.$$

Suy ra $6x^7 + 1 \ge 7x^6$, đẳng thức xảy ra khi và chỉ khi $x^7 = 1 \Leftrightarrow x = 1$.

Tương tự, ta có: $6y^7 + 1 \ge 7y^6$, $6z^7 + 1 \ge 7z^6$, $6t^7 + 1 \ge 7t^6$, $6s^7 + 1 \ge 7s^6$.

Cộng các BĐT cùng chiều ở trên, ta được:

$$6(x^7 + y^7 + z^7 + t^7 + s^7) + 5 \ge 7(x^6 + y^6 + z^6 + t^6 + s^6).$$

Mặt khác, theo giả thiết thì $x^7 + y^7 + z^7 + t^7 + s^7 \le 5$. Từ hai BĐT trên ta suy ra $P \le 5$. Dễ thấy khi $x = y = z = t = s = 1$ thì $x^7 + y^7 + z^7 + t^7 + s^7 = 5$ và $P = 5$. Vậy $\max P = 5$.

**Thí dụ 2.** *Cho ba số thực dương thay đổi $a, b, c$ thỏa mãn $ab + bc + ca = 3abc$. Tìm GTLN của biểu thức:*

$$P = 5(a + b + c) - 2(a^4 + b^4 + c^4).$$

**Phân tích.** Từ giả thiết ta có $\dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c} = 3$. Để đánh giá cận trên của $P$, ta cần đánh giá từ $a^4$ sang $a$, dựa vào điểm rơi $a = b = c = 1$, ta cần đưa vào phần tử phụ là $\dfrac{1}{a}$. Khi đó với $m, n$ là các số nguyên dương thì theo BĐT Cauchy ta có:

$$\frac{m}{a} + na^4 \ge (m + n)\sqrt[m+n]{\frac{1}{a^m} \cdot a^{4n}} = (m + n)a^{\frac{4n - m}{m + n}}.$$

Để có $a$ ta cần chọn $m, n$ sao cho: $\dfrac{4n - m}{m + n} = 1 \Leftrightarrow 3n = 2m$, từ đó chọn $m = 3, n = 2$.

**Lời giải.** Từ giả thiết ta có $\dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c} = 3$ (\*).

Theo BĐT Cauchy, ta có:

$$\frac{3}{a} + 2a^4 = \frac{1}{a} + \frac{1}{a} + \frac{1}{a} + a^4 + a^4 \ge 5\sqrt[5]{\frac{1}{a^3} \cdot a^8} = 5a.$$

Đẳng thức xảy ra $\Leftrightarrow \dfrac{1}{a} = a^4 \Leftrightarrow a = 1$.

Tương tự, ta có: $\dfrac{3}{b} + 2b^4 \ge 5b$, $\dfrac{3}{c} + 2c^4 \ge 5c$.

Cộng ba BĐT cùng chiều ở trên, ta được:

$$3\left(\frac{1}{a} + \frac{1}{b} + \frac{1}{c}\right) + 2(a^4 + b^4 + c^4) \ge 5(a + b + c).$$

Kết hợp với hệ thức (\*) suy ra $P \le 9$. Khi $a = b = c = 1$ thì $ab + bc + ca = 3abc$ và $P = 9$. Vậy $\max P = 9$.

**Thí dụ 3.** *Cho các số thực dương $a, b, c$. Chứng minh rằng:*

$$\left(\frac{a}{b + c}\right)^{\frac{3}{2}} + \left(\frac{b}{a + c}\right)^{\frac{3}{2}} + \left(\frac{c}{a + b}\right)^{\frac{3}{2}} \ge \frac{3}{2\sqrt{2}}.$$

**Phân tích.** Ta cần đánh giá từ $\left(\dfrac{a}{b + c}\right)^{\frac{3}{2}}$ sang $\dfrac{a}{b + c}$, dựa vào điểm rơi $a = b = c$ khi đó $\left(\dfrac{a}{b + c}\right)^{\frac{3}{2}} = \dfrac{1}{2\sqrt{2}}$, từ đó ta chọn phần tử phụ là $\dfrac{1}{2\sqrt{2}}$, khi đó với $m, n$ là các số nguyên dương thì theo BĐT Cauchy ta thấy:

$$m\left(\frac{a}{b + c}\right)^{\frac{3}{2}} + n\frac{1}{2\sqrt{2}} \ge (m + n)\sqrt[m+n]{\left(\frac{1}{2\sqrt{2}}\right)^n \left(\frac{a}{b + c}\right)^{\frac{3m}{2}}} = (m + n)\sqrt[m+n]{\left(\frac{1}{2\sqrt{2}}\right)^n} \cdot \left(\frac{a}{b + c}\right)^{\frac{3m}{2(m + n)}}.$$

Ta cần chọn $\dfrac{3m}{2(m + n)} = 1 \Leftrightarrow m = 2n$, nên chọn $n = 1, m = 2$.

**Lời giải.** Theo BĐT Cauchy, ta có

$$\left(\frac{a}{b + c}\right)^{\frac{3}{2}} + \left(\frac{a}{b + c}\right)^{\frac{3}{2}} + \frac{1}{2\sqrt{2}} \ge 3\sqrt[3]{\frac{1}{2\sqrt{2}}\left(\frac{a}{b + c}\right)^3}.$$

Suy ra: $2\left(\dfrac{a}{b + c}\right)^{\frac{3}{2}} + \dfrac{1}{2\sqrt{2}} \ge \dfrac{3a}{\sqrt{2}(b + c)}$.

Đẳng thức xảy ra khi và chỉ khi $\left(\dfrac{a}{b + c}\right)^{\frac{3}{2}} = \dfrac{1}{2\sqrt{2}} \Leftrightarrow \dfrac{a}{b + c} = \dfrac{1}{2}$.

Tương tự, ta có:

$$2\left(\frac{b}{a + c}\right)^{\frac{3}{2}} + \frac{1}{2\sqrt{2}} \ge \frac{3b}{\sqrt{2}(a + c)}, \qquad 2\left(\frac{c}{a + b}\right)^{\frac{3}{2}} + \frac{1}{2\sqrt{2}} \ge \frac{3c}{\sqrt{2}(a + b)}.$$

Cộng các BĐT cùng chiều ở trên, ta được:

$$2\left[\left(\frac{a}{b + c}\right)^{\frac{3}{2}} + \left(\frac{b}{a + c}\right)^{\frac{3}{2}} + \left(\frac{c}{a + b}\right)^{\frac{3}{2}}\right] + \frac{3}{2\sqrt{2}} \ge \frac{3}{\sqrt{2}}\left(\frac{a}{b + c} + \frac{b}{a + c} + \frac{c}{a + b}\right).$$

Mặt khác, theo BĐT Cauchy ta có:

$$\frac{a}{b + c} + \frac{b}{a + c} + \frac{c}{a + b} = \frac{1}{2}\big[(a + b) + (b + c) + (c + a)\big]\left(\frac{1}{b + c} + \frac{1}{a + c} + \frac{1}{a + b}\right) - 3 \ge \frac{9}{2} - 3 = \frac{3}{2}.$$

Từ hai BĐT ở trên suy ra:

$$\left(\frac{a}{b + c}\right)^{\frac{3}{2}} + \left(\frac{b}{a + c}\right)^{\frac{3}{2}} + \left(\frac{c}{a + b}\right)^{\frac{3}{2}} \ge \frac{3}{2\sqrt{2}}.$$

BĐT đã cho được chứng minh. Đẳng thức xảy ra khi và chỉ khi

$$\begin{cases} \dfrac{a}{b + c} = \dfrac{1}{2} \\ \dfrac{b}{a + c} = \dfrac{1}{2} \\ \dfrac{c}{a + b} = \dfrac{1}{2} \end{cases} \Leftrightarrow a = b = c.$$

**Thí dụ 4.** *Cho $x, y, z$ là các số thực dương. Chứng minh rằng:*

$$2\sqrt{x + y + z} + \sqrt{3} \ge \sqrt{3}(\sqrt[3]{x} + \sqrt[3]{y} + \sqrt[3]{z}).$$

**Phân tích.** Trước tiên ta cần chứng minh BĐT: $2(\sqrt{x} + \sqrt{y} + \sqrt{z}) + 3 \ge 3(\sqrt[3]{x} + \sqrt[3]{y} + \sqrt[3]{z})$.

Ta cần đánh giá từ $\sqrt{x}$ sang $\sqrt[3]{x}$, nghĩa là ta cần đánh giá từ $x^{\frac{1}{2}}$ sang $x^{\frac{1}{3}}$, tức là đánh giá giảm số mũ, dựa vào điểm rơi $x = y = z = 1$, ta đưa vào phần tử phụ là $1$, khi đó với $m, n$ là các số nguyên dương thì theo BĐT Cauchy, ta có:

$$mx^{\frac{1}{2}} + n \cdot 1 \ge (m + n)\sqrt[m+n]{x^{\frac{m}{2}}} = (m + n)x^{\frac{m}{2(m + n)}}.$$

Để có $x^{\frac{1}{3}}$ ta chọn $\dfrac{m}{2(m + n)} = \dfrac{1}{3} \Leftrightarrow m = 2n$, từ đó chọn $m = 2, n = 1$.

**Lời giải.** Theo BĐT Cauchy, ta có:

$$\sqrt{x} + \sqrt{x} + 1 \ge 3\sqrt[3]{x} \Rightarrow 2\sqrt{x} + 1 \ge 3\sqrt[3]{x}.$$

Đẳng thức xảy ra khi và chỉ khi $\sqrt{x} = 1 \Leftrightarrow x = 1$.

Tương tự, ta có: $2\sqrt{y} + 1 \ge 3\sqrt[3]{y}$; $2\sqrt{z} + 1 \ge 3\sqrt[3]{z}$.

Cộng các BĐT cùng chiều ở trên, ta được:

$$2(\sqrt{x} + \sqrt{y} + \sqrt{z}) + 3 \ge 3(\sqrt[3]{x} + \sqrt[3]{y} + \sqrt[3]{z}).$$

Mặt khác, cũng theo BĐT Cauchy ta có:

$$(\sqrt{x} + \sqrt{y} + \sqrt{z})^2 = x + y + z + 2\sqrt{xy} + 2\sqrt{yz} + 2\sqrt{zx} \le 3(x + y + z).$$

Suy ra $\sqrt{x} + \sqrt{y} + \sqrt{z} \le \sqrt{3(x + y + z)}$.

Kết hợp hai BĐT ở trên, ta được:

$$2\sqrt{x + y + z} + \sqrt{3} \ge \sqrt{3}(\sqrt[3]{x} + \sqrt[3]{y} + \sqrt[3]{z}),$$

BĐT đã cho được chứng minh. Đẳng thức trong BĐT đã cho xảy ra khi và chỉ khi $x = y = z = 1$.

**Thí dụ 5.** *Cho $n$ số thực $x_1, x_2, \dots, x_n$ thay đổi, thỏa mãn: $2^{\frac{x_1}{2}} + 2^{\frac{x_2}{2}} + \dots + 2^{\frac{x_n}{2}} \ge n$, với $n$ là số nguyên dương cho trước, và luôn thỏa mãn điều kiện $n \ge 2$. Tìm GTNN của biểu thức:*

$$P = 8^{x_1} + 8^{x_2} + \dots + 8^{x_n}.$$

**Lời giải.** Theo BĐT Cauchy ta có:

$$8^{x_1} + 5 = 8^{x_1} + 1 + 1 + 1 + 1 + 1 \ge 6\sqrt[6]{8^{x_1}}.$$

Suy ra $8^{x_1} + 5 \ge 6 \cdot 2^{\frac{x_1}{2}}$. Đẳng thức xảy ra khi và chỉ khi $8^{x_1} = 1$ hay $x_1 = 0$.

Tương tự, ta có:

$$8^{x_2} + 5 \ge 6 \cdot 2^{\frac{x_2}{2}}, \quad 8^{x_3} + 5 \ge 6 \cdot 2^{\frac{x_3}{2}}, \quad \dots, \quad 8^{x_n} + 5 \ge 6 \cdot 2^{\frac{x_n}{2}}.$$

Cộng $n$ BĐT cùng chiều ở trên, ta có:

$$8^{x_1} + 8^{x_2} + \dots + 8^{x_n} + 5n \ge 6\left(2^{\frac{x_1}{2}} + 2^{\frac{x_2}{2}} + \dots + 2^{\frac{x_n}{2}}\right) \ge 6n.$$

Suy ra $P \ge n$. Dễ thấy khi $x_1 = x_2 = \dots = x_n = 0$ thì $2^{\frac{x_1}{2}} + 2^{\frac{x_2}{2}} + \dots + 2^{\frac{x_n}{2}} = n$ và $P = n$. Vậy $\min P = n$.

**Kết luận.** Từ bài viết chúng ta rút ra một kinh nghiệm cho việc học toán đó là thường xuyên tìm cách để biến đổi vấn đề, biến đổi các tình huống của các bài toán. Từ đó sẽ góp phần cho chúng ta giải quyết được nhiều bài toán khó từ các bài toán cơ bản. Để thành thạo với phương pháp trên các em thử bắt tay vào giải các bài toán sau.

### BÀI TẬP

**1.** Cho $x, y, z$ là các số thực không âm thỏa mãn $x^{10} + y^{10} + z^{10} \le 3072$. Tìm GTLN của biểu thức: $P = x^8 + y^8 + z^8$.

**2.** Giả sử $a, b, c$ là các số thực dương thỏa mãn $a^5 + b^5 + c^5 = 729$. Tìm GTNN của biểu thức: $Q = \dfrac{a^6}{bc} + \dfrac{b^6}{ca} + \dfrac{c^6}{ab}$.

**3.** Cho $a, b$ là các số thực dương thỏa mãn $a^{\frac{1}{3}} + b^{\frac{1}{3}} \ge 2$. Chứng minh rằng $a^{\frac{7}{8}} + b^{\frac{7}{8}} \ge 2$.

**4.** Cho các số thực dương $a, b, c$ thỏa mãn $a^{\frac{1}{3}} + b^{\frac{1}{3}} + c^{\frac{1}{3}} = 3$. Tìm GTLN của biểu thức: $E = a^{\frac{2}{7}} + b^{\frac{2}{7}} + c^{\frac{2}{7}}$.

**5.** Cho các số thực dương $a, b, c$. Chứng minh rằng:

$$\frac{2(a^5 + b^5 + c^5 + a^2 + b^2 + c^2)}{a^3 + b^3 + c^3} + \frac{9}{(a + b + c)^2} \ge 5.$$

**6.** Cho các số thực dương $x, y, z$ thay đổi thỏa mãn $x^{2000} + y^{2000} + z^{2000} \ge 3$. Tìm GTNN của biểu thức: $A = x^{2015} + y^{2015} + z^{2015}$.

**7.** Cho các số thực dương $a, b, c$. Chứng minh rằng:

$$\left(\frac{a}{2b + 3c}\right)^{\frac{5}{4}} + \left(\frac{b}{2c + 3a}\right)^{\frac{5}{4}} + \left(\frac{c}{2a + 3b}\right)^{\frac{5}{4}} \ge \frac{3}{5\sqrt[4]{5}}.$$

**8.** Với $a, b, c, d, e$ là các số thực dương thay đổi. Tìm GTNN của biểu thức sau:

$$P = \left(\frac{4a}{b + c + d + e}\right)^{\frac{10}{9}} + \left(\frac{4b}{c + d + e + a}\right)^{\frac{10}{9}} + \left(\frac{4c}{d + e + a + b}\right)^{\frac{10}{9}} + \left(\frac{4d}{e + a + b + c}\right)^{\frac{10}{9}} + \left(\frac{4e}{a + b + c + d}\right)^{\frac{10}{9}}.$$
