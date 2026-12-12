---
layout: thtt_article
title: "Một đẳng thức cần nhớ"
slug: "mot-dang-thuc-can-nho"
section: "Dành cho Trung học Cơ sở"
author: "Ngô Văn Thái (Thái Bình)"
issue: 567
month: 9
year: 2024
magazine_pages: "1–8"
pages: "1–8"
lang: vi
permalink: /thtt/567/mot-dang-thuc-can-nho/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/567/photos/sec-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học Cơ sở">
</figure>

Toán THCS có một đẳng thức khá đẹp đã được một số tỉnh khai thác ra đề tuyển sinh vào lớp 10, đó là đẳng thức sau:

*"Cho $a, b, c, k, p \in \mathbb{R}$. Khi đó:*
$$ka^2 + pab + kb^2 = \frac{2k + p}{4}(a+b)^2 + \frac{2k - p}{4}(a-b)^2\text{."}$$

**Chú ý:**
- Nếu $2k > p \Rightarrow ka^2 + pab + kb^2 \ge \dfrac{2k+p}{4}(a+b)^2$. Dấu đẳng thức xảy ra $\Leftrightarrow a = b$.
- Nếu $2k < p \Rightarrow ka^2 + pab + kb^2 \le \dfrac{2k+p}{4}(a+b)^2$. Dấu đẳng thức xảy ra $\Leftrightarrow a = b$.

Các bạn học sinh nắm vững đẳng thức trên cùng chú ý thì sẽ giải quyết nhanh gọn một lớp bài toán dưới đây:

---

**Thí dụ 1 (Thi tuyển sinh vào lớp 10 năm học 2022–2023 của tỉnh Thái Bình).**
*Cho các số dương $a, b, c$ thay đổi và thỏa mãn $a + b + c = 2022$. Tìm giá trị nhỏ nhất của biểu thức*
$$M = \sqrt{2a^2 + ab + 2b^2} + \sqrt{2b^2 + bc + 2c^2} + \sqrt{2c^2 + ca + 2a^2}.$$

**Lời giải.** Áp dụng đẳng thức trên và chú ý ta được:
$$\sqrt{2a^2 + ab + 2b^2} = \sqrt{\frac{5}{4}(a+b)^2 + \frac{3}{4}(a-b)^2} \ge \frac{\sqrt{5}}{2}(a+b).$$

Tương tự:
$$\sqrt{2b^2 + bc + 2c^2} \ge \frac{\sqrt{5}}{2}(b+c); \qquad \sqrt{2c^2 + ca + 2a^2} \ge \frac{\sqrt{5}}{2}(c+a).$$

Suy ra:
$$M \ge \frac{\sqrt{5}}{2}\bigl[(a+b) + (b+c) + (c+a)\bigr] = \sqrt{5}(a+b+c) = 2022\sqrt{5}.$$

Dấu đẳng thức xảy ra $\Leftrightarrow a = b = c = 674$.

Vậy giá trị nhỏ nhất của $M$ là $2022\sqrt{5}$ khi $a = b = c = 674$.

**Thí dụ 2 (Thi tuyển sinh vào lớp 10 năm học 2022–2023 của tỉnh Bắc Ninh).**
*Cho các số thực $a, b, c$ sao cho phương trình $ax^2 + bx + c + 2022 = 0$ nhận $x = 1$ là nghiệm. Tìm giá trị nhỏ nhất của biểu thức*
$$P = \sqrt{3a^2 - 2ab + 3b^2} + \sqrt{5b^2 - 6bc + 5c^2} + \sqrt{6c^2 - 8ca + 6a^2}.$$

**Lời giải.** Dễ thấy phương trình $ax^2 + bx + c + 2022 = 0$ khi $x = 1$ thì có dạng:
$$a + b + c = -2022.$$

Áp dụng đẳng thức trên và chú ý ta được:
$$\sqrt{3a^2 - 2ab + 3b^2} = \sqrt{(a+b)^2 + 2(a-b)^2} \ge |a+b|.$$

Tương tự:
$$\sqrt{5b^2 - 6bc + 5c^2} \ge |b+c|; \qquad \sqrt{6c^2 - 8ca + 6a^2} \ge |c+a|.$$

Suy ra:
$$P \ge |a+b| + |b+c| + |c+a| \ge |a+b+b+c+c+a| = 2|a+b+c| = 2|-2022| = 4044.$$

Dấu đẳng thức xảy ra $\Leftrightarrow a = b = c = -674$.

Vậy giá trị nhỏ nhất của $P$ là $4044$ khi $a = b = c = -674$.

**Thí dụ 3 (Thi thử vào lớp 10, THPT chuyên Hạ Long, Quảng Ninh, năm 2019).**
*Cho $x, y, z$ là các số dương thỏa mãn $x + y + z = \sqrt{2}$. Chứng minh*
$$\sqrt{2019x^2 + 2xy + 2019y^2} + \sqrt{2019y^2 + 2yz + 2019z^2} + \sqrt{2019z^2 + 2zx + 2019x^2} \ge 2\sqrt{2020}.$$

**Lời giải.** Áp dụng đẳng thức trên và chú ý ta được:
$$\sqrt{2019x^2 + 2xy + 2019y^2} = \sqrt{\frac{4040}{4}(x+y)^2 + \frac{4036}{4}(x-y)^2} \ge \sqrt{1010}(x+y).$$

Tương tự:
$$\sqrt{2019y^2 + 2yz + 2019z^2} \ge \sqrt{1010}(y+z); \qquad \sqrt{2019z^2 + 2zx + 2019x^2} \ge \sqrt{1010}(z+x).$$

Suy ra:
$$\text{VT} \ge \sqrt{1010}(x+y+y+z+z+x) = 2\sqrt{1010}\cdot\sqrt{2} = 2\sqrt{2020}.$$

Dấu đẳng thức xảy ra $\Leftrightarrow x = y = z = \dfrac{\sqrt{2}}{3}$.

Bài toán được chứng minh.

**Thí dụ 4.** *Cho ba số thực dương $a, b, c$ và $k \ge 1$. Chứng minh rằng*
$$\frac{\sqrt{a^2 - ab + b^2}}{a + b + kc} + \frac{\sqrt{b^2 - bc + c^2}}{b + c + ka} + \frac{\sqrt{c^2 - ca + a^2}}{c + a + kb} \ge \frac{3}{2 + k}.$$

**Lời giải.** Theo chú ý ta được:
$$\sqrt{a^2 - ab + b^2} \ge \sqrt{\frac{(a+b)^2}{4}} = \frac{a+b}{2}.$$

Tương tự: $\sqrt{b^2 - bc + c^2} \ge \dfrac{b+c}{2}$; $\sqrt{c^2 - ca + a^2} \ge \dfrac{c+a}{2}$.

Suy ra:
$$\text{VT} \ge \frac{a+b}{2(a+b+kc)} + \frac{b+c}{2(b+c+ka)} + \frac{c+a}{2(c+a+kb)}.$$

Xét tính đúng đắn của bất đẳng thức sau:
$$\frac{a+b}{2(a+b+kc)} + \frac{b+c}{2(b+c+ka)} + \frac{c+a}{2(c+a+kb)} \ge \frac{3}{2+k}$$
$$\Leftrightarrow \frac{a+b}{2(a+b+kc)} - \frac{1}{2+k} + \frac{b+c}{2(b+c+ka)} - \frac{1}{2+k} + \frac{c+a}{2(c+a+kb)} - \frac{1}{2+k} \ge 0$$
$$\Leftrightarrow \frac{a+b-2c}{a+b+kc} + \frac{b+c-2a}{b+c+ka} + \frac{c+a-2b}{c+a+kb} \ge 0 \quad (1).$$

Vì bất đẳng thức đề ra và $(1)$ đều là bất đẳng thức đối xứng, không mất tính tổng quát ta giả sử $a \ge b \ge c$. Khi đó:
$$\begin{cases} a + b - 2c \ge 0 \ge b + c - 2a \\ 0 < (a + b + kc) \le (c + a + kb) \le (b + c + ka). \end{cases}$$

Suy ra:
$$\frac{a+b-2c}{a+b+kc} \ge \frac{a+b-2c}{c+a+kb} \quad (2);$$
$$\frac{b+c-2a}{b+c+ka} \ge \frac{b+c-2a}{c+a+kb} \quad (3);$$
$$\frac{c+a-2b}{c+a+kb} = \frac{c+a-2b}{c+a+kb} \quad (4).$$

Cộng vế với vế của $(2), (3), (4)$ ta có:
$$\text{VT}(1) \ge \frac{a+b-2c}{c+a+kb} + \frac{b+c-2a}{c+a+kb} + \frac{c+a-2b}{c+a+kb} = 0.$$

Vậy
$$\frac{\sqrt{a^2 - ab + b^2}}{a + b + kc} + \frac{\sqrt{b^2 - bc + c^2}}{b + c + ka} + \frac{\sqrt{c^2 - ca + a^2}}{c + a + kb} \ge \frac{3}{2+k}.$$

Dấu đẳng thức của bài toán xảy ra $\Leftrightarrow a = b = c$. Bài toán được chứng minh.

**Thí dụ 5.** *Cho $a, b, c$ là ba số thực dương thỏa mãn $\dfrac{a}{a+b} + \dfrac{b}{b+c} + \dfrac{c}{c+a} \ge \dfrac{3}{2}$. Chứng minh rằng*
$$\frac{b}{\sqrt{3a^2 - 4ab + 3b^2}} + \frac{c}{\sqrt{3b^2 - 4bc + 3c^2}} + \frac{a}{\sqrt{3c^2 - 4ca + 3a^2}} \le \frac{3}{\sqrt{2}}.$$

**Lời giải.** Dễ thấy
$$3a^2 - 4ab + 3b^2 = \frac{1}{2}(a+b)^2 + \frac{5}{2}(a-b)^2 \ge \frac{1}{2}(a+b)^2.$$

Suy ra: $\dfrac{b}{\sqrt{3a^2 - 4ab + 3b^2}} \le \dfrac{\sqrt{2}b}{a+b}$.

Tương tự: $\dfrac{c}{\sqrt{3b^2 - 4bc + 3c^2}} \le \dfrac{\sqrt{2}c}{b+c}$; $\dfrac{a}{\sqrt{3c^2 - 4ca + 3a^2}} \le \dfrac{\sqrt{2}a}{c+a}$.

Cộng vế với vế của ba bất đẳng thức trên ta được:
$$\frac{b}{\sqrt{3a^2 - 4ab + 3b^2}} + \frac{c}{\sqrt{3b^2 - 4bc + 3c^2}} + \frac{a}{\sqrt{3c^2 - 4ca + 3a^2}} \le \sqrt{2}\left(\frac{b}{a+b} + \frac{c}{b+c} + \frac{a}{c+a}\right).$$

Nhưng
$$\frac{a}{a+b} + \frac{b}{b+c} + \frac{c}{c+a} + \frac{b}{a+b} + \frac{c}{b+c} + \frac{a}{c+a} = 3$$
và giả thiết cho $\dfrac{a}{a+b} + \dfrac{b}{b+c} + \dfrac{c}{c+a} \ge \dfrac{3}{2}$, suy ra:
$$\frac{b}{a+b} + \frac{c}{b+c} + \frac{a}{c+a} \le \frac{3}{2}.$$

Do đó:
$$\frac{b}{\sqrt{3a^2 - 4ab + 3b^2}} + \frac{c}{\sqrt{3b^2 - 4bc + 3c^2}} + \frac{a}{\sqrt{3c^2 - 4ca + 3a^2}} \le \sqrt{2}\cdot\frac{3}{2} = \frac{3}{\sqrt{2}}.$$

Dấu đẳng thức của bài toán xảy ra $\Leftrightarrow a = b = c$. Bài toán được chứng minh.

**Thí dụ 6.** *Cho $a, b, c$ là ba số thực dương. Chứng minh rằng*
$$\sqrt{\frac{ab}{\sqrt{(b^2 + bc + c^2)(c^2 - ca + a^2)}}} + \sqrt{\frac{bc}{\sqrt{(c^2 + ca + a^2)(a^2 - ab + b^2)}}} + \sqrt{\frac{ca}{\sqrt{(a^2 + ab + b^2)(b^2 - bc + c^2)}}} \le \sqrt[4]{27}.$$

**Lời giải.** Nhận thấy:
$$b^2 + bc + c^2 = \frac{3}{4}(b+c)^2 + \frac{1}{4}(b-c)^2 \ge \frac{3}{4}(b+c)^2;$$
$$c^2 - ca + a^2 = \frac{1}{4}(c+a)^2 + \frac{3}{4}(c-a)^2 \ge \frac{1}{4}(c+a)^2.$$

Suy ra:
$$\sqrt{\frac{ab}{\sqrt{(b^2 + bc + c^2)(c^2 - ca + a^2)}}} \le \frac{2}{\sqrt[4]{3}}\sqrt{\frac{ab}{(b+c)(c+a)}} \le \frac{1}{\sqrt[4]{3}}\left(\frac{b}{b+c} + \frac{a}{c+a}\right) \quad (1).$$

Tương tự:
$$\sqrt{\frac{bc}{\sqrt{(c^2 + ca + a^2)(a^2 - ab + b^2)}}} \le \frac{1}{\sqrt[4]{3}}\left(\frac{c}{c+a} + \frac{b}{a+b}\right) \quad (2);$$
$$\sqrt{\frac{ca}{\sqrt{(a^2 + ab + b^2)(b^2 - bc + c^2)}}} \le \frac{1}{\sqrt[4]{3}}\left(\frac{a}{a+b} + \frac{c}{b+c}\right) \quad (3).$$

Cộng vế với vế của $(1), (2), (3)$ rồi rút gọn ta được:
$$\sqrt{\frac{ab}{\sqrt{(b^2 + bc + c^2)(c^2 - ca + a^2)}}} + \sqrt{\frac{bc}{\sqrt{(c^2 + ca + a^2)(a^2 - ab + b^2)}}} + \sqrt{\frac{ca}{\sqrt{(a^2 + ab + b^2)(b^2 - bc + c^2)}}} \le \frac{3}{\sqrt[4]{3}} = \sqrt[4]{27}.$$

Dấu đẳng thức của bài toán xảy ra $\Leftrightarrow a = b = c$. Bài toán được chứng minh.

**Thí dụ 7.** *Cho $a, b, c$ là các số thực dương. Chứng minh rằng*
$$\frac{a^2}{a^2 + 3ab + 2b^2} + \frac{b^2}{b^2 + 3bc + 2c^2} + \frac{c^2}{c^2 + 3ca + 2a^2} \ge \frac{1}{2}.$$

**Lời giải.** Gọi vế trái của bài toán là $M$, ta có:
$$\begin{aligned}
M &= \frac{a^2}{(2a^2 + 3ab + 2b^2) - a^2} + \frac{b^2}{(2b^2 + 3bc + 2c^2) - b^2} + \frac{c^2}{(2c^2 + 3ca + 2a^2) - c^2} \\
&= \frac{a^2}{(2a^2 + 3ab + 2b^2) - a^2} + 1 + \frac{b^2}{(2b^2 + 3bc + 2c^2) - b^2} + 1 + \frac{c^2}{(2c^2 + 3ca + 2a^2) - c^2} + 1 - 3 \\
&= \frac{2a^2 + 3ab + 2b^2}{(2a^2 + 3ab + 2b^2) - a^2} + \frac{2b^2 + 3bc + 2c^2}{(2b^2 + 3bc + 2c^2) - b^2} + \frac{2c^2 + 3ca + 2a^2}{(2c^2 + 3ca + 2a^2) - c^2} - 3 \\
&= \frac{1}{1 - \dfrac{a^2}{2a^2 + 3ab + 2b^2}} + \frac{1}{1 - \dfrac{b^2}{2b^2 + 3bc + 2c^2}} + \frac{1}{1 - \dfrac{c^2}{2c^2 + 3ca + 2a^2}} - 3.
\end{aligned}$$

Theo bất đẳng thức Schwarz ta có:
$$M \ge \frac{9}{3 - \left(\dfrac{a^2}{2a^2 + 3ab + 2b^2} + \dfrac{b^2}{2b^2 + 3bc + 2c^2} + \dfrac{c^2}{2c^2 + 3ca + 2a^2}\right)} - 3.$$

Bây giờ ta đi đánh giá biểu thức:
$$P = \frac{a^2}{2a^2 + 3ab + 2b^2} + \frac{b^2}{2b^2 + 3bc + 2c^2} + \frac{c^2}{2c^2 + 3ca + 2a^2}.$$

Thật vậy ta dễ dàng chứng minh được
$$\frac{7a^2}{2a^2 + 3ab + 2b^2} \ge \frac{3a^2}{a^2 + ab + b^2}.$$

Đánh giá tương tự với hai biểu thức còn lại, rồi cộng vế theo vế ba bất đẳng thức đó lại sẽ được:
$$\frac{7}{3}P \ge \frac{a^2}{a^2 + ab + b^2} + \frac{b^2}{b^2 + bc + c^2} + \frac{c^2}{c^2 + ca + a^2}.$$

Tiếp theo ta đánh giá biểu thức
$$A = \frac{a^2}{a^2 + ab + b^2} + \frac{b^2}{b^2 + bc + c^2} + \frac{c^2}{c^2 + ca + a^2}.$$

Thật vậy theo bất đẳng thức Schwarz thì
$$\frac{a^2}{a^2 + ab + b^2} + \frac{c^2}{c(a+b+c)} \ge \frac{(a+c)^2}{a^2 + b^2 + c^2 + ab + bc + ca};$$
$$\frac{b^2}{b^2 + bc + c^2} + \frac{a^2}{a(a+b+c)} \ge \frac{(b+a)^2}{a^2 + b^2 + c^2 + ab + bc + ca};$$
$$\frac{c^2}{c^2 + ca + a^2} + \frac{b^2}{b(a+b+c)} \ge \frac{(c+b)^2}{a^2 + b^2 + c^2 + ab + bc + ca}.$$

Cộng vế với vế của ba bất đẳng thức trên rồi rút gọn sẽ được: $A + 1 \ge 2 \Leftrightarrow A \ge 1$.

Vậy $\dfrac{7}{3}P \ge \dfrac{a^2}{a^2 + ab + b^2} + \dfrac{b^2}{b^2 + bc + c^2} + \dfrac{c^2}{c^2 + ca + a^2} \ge 1 \Rightarrow P \ge \dfrac{3}{7}$.

Do đó:
$$M \ge \frac{9}{3 - \left(\dfrac{a^2}{2a^2 + 3ab + 2b^2} + \dfrac{b^2}{2b^2 + 3bc + 2c^2} + \dfrac{c^2}{2c^2 + 3ca + 2a^2}\right)} - 3 \ge \frac{9}{3 - \dfrac{3}{7}} - 3 = \frac{1}{2}.$$

Dấu đẳng thức của bài toán xảy ra $\Leftrightarrow a = b = c$. Bài toán được chứng minh.

**Thí dụ 8.** *Cho $a, b, c$ là ba số thực dương. Chứng minh rằng*
$$\frac{a^3}{4a^2b + 4ab^2 + b^3} + \frac{b^3}{4b^2c + 4bc^2 + c^3} + \frac{c^3}{4c^2a + 4ca^2 + a^3} \ge \frac{1}{3}.$$

**Lời giải.** Đặt vế trái của bài ra là $M$ ta có:
$$\begin{aligned}
M &= \frac{a^3}{4a^2b + 4ab^2 + b^3} + 1 + \frac{b^3}{4b^2c + 4bc^2 + c^3} + 1 + \frac{c^3}{4c^2a + 4ca^2 + a^3} + 1 - 3 \\
&= \frac{a^3 + 4a^2b + 4ab^2 + b^3}{a^3 + 4a^2b + 4ab^2 + b^3 - a^3} + \frac{b^3 + 4b^2c + 4bc^2 + c^3}{b^3 + 4b^2c + 4bc^2 + c^3 - b^3} + \frac{c^3 + 4c^2a + 4ca^2 + a^3}{c^3 + 4c^2a + 4ca^2 + a^3 - c^3} - 3 \\
&= \frac{1}{1 - \dfrac{a^3}{(a+b)(a^2 + 3ab + b^2)}} + \frac{1}{1 - \dfrac{b^3}{(b+c)(b^2 + 3bc + c^2)}} + \frac{1}{1 - \dfrac{c^3}{(c+a)(c^2 + 3ca + a^2)}} - 3.
\end{aligned}$$

Theo bất đẳng thức Schwarz ta có:
$$M \ge \frac{9}{3 - \left[\dfrac{a^3}{(a+b)(a^2 + 3ab + b^2)} + \dfrac{b^3}{(b+c)(b^2 + 3bc + c^2)} + \dfrac{c^3}{(c+a)(c^2 + 3ca + a^2)}\right]} - 3.$$

Bây giờ ta đi đánh giá biểu thức
$$A = \frac{a^3}{(a+b)(a^2 + 3ab + b^2)} + \frac{b^3}{(b+c)(b^2 + 3bc + c^2)} + \frac{c^3}{(c+a)(c^2 + 3ca + a^2)}.$$

Thật vậy ta thấy:
$$a^2 + 3ab + b^2 = \frac{5}{4}(a+b)^2 - \frac{1}{4}(a-b)^2 \le \frac{5}{4}(a+b)^2.$$

Suy ra:
$$\frac{a^3}{(a+b)(a^2 + 3ab + b^2)} \ge \frac{4}{5}\left(\frac{a}{a+b}\right)^3 \quad (1).$$

Tương tự:
$$\frac{b^3}{(b+c)(b^2 + 3bc + c^2)} \ge \frac{4}{5}\left(\frac{b}{b+c}\right)^3 \quad (2); \qquad \frac{c^3}{(c+a)(c^2 + 3ca + a^2)} \ge \frac{4}{5}\left(\frac{c}{c+a}\right)^3 \quad (3).$$

Cộng vế với vế của $(1), (2), (3)$ ta có:
$$A \ge \frac{4}{5}\left[\left(\frac{a}{a+b}\right)^3 + \left(\frac{b}{b+c}\right)^3 + \left(\frac{c}{c+a}\right)^3\right].$$

Tiếp theo ta đánh giá biểu thức $\left(\dfrac{a}{a+b}\right)^3 + \left(\dfrac{b}{b+c}\right)^3 + \left(\dfrac{c}{c+a}\right)^3$.

Áp dụng bất đẳng thức trung bình lũy thừa ta có:
$$\left[\frac{1}{3}\sum_{\text{cyc}}\left(\frac{a}{a+b}\right)^3\right]^{\frac{1}{3}} \ge \left[\frac{1}{3}\sum_{\text{cyc}}\left(\frac{a}{a+b}\right)^2\right]^{\frac{1}{2}}.$$

Đến đây ta lại tiếp tục đánh giá biểu thức $\sum_{\text{cyc}}\left(\dfrac{a}{a+b}\right)^2$. Theo bất đẳng thức Bunyakovsky ta có:
$$\left[\sum_{\text{cyc}}\left(\frac{a}{a+b}\right)^2\right]\left[\sum_{\text{cyc}}(a+b)^2(a+c)^2\right] \ge \left[\sum_{\text{cyc}} a(a+c)\right]^2 = \frac{1}{4}\left[\sum_{\text{cyc}}(a+b)^2\right]^2.$$

Nhưng $\left[\sum_{\text{cyc}}(a+b)^2\right]^2 \ge 3\left[\sum_{\text{cyc}}(a+b)^2(a+c)^2\right]$ đúng theo bất đẳng thức quen thuộc $(x+y+z)^2 \ge 3(xy+yz+zx)$. Suy ra:
$$\sum_{\text{cyc}}\left(\frac{a}{a+b}\right)^2 \ge \frac{3}{4}.$$

Dẫn đến:
$$\left[\frac{1}{3}\sum_{\text{cyc}}\left(\frac{a}{a+b}\right)^3\right]^{\frac{1}{3}} \ge \left[\frac{1}{3}\sum_{\text{cyc}}\left(\frac{a}{a+b}\right)^2\right]^{\frac{1}{2}} \ge \left(\frac{1}{3}\cdot\frac{3}{4}\right)^{\frac{1}{2}} = \frac{1}{2}.$$

Vậy $\left(\dfrac{a}{a+b}\right)^3 + \left(\dfrac{b}{b+c}\right)^3 + \left(\dfrac{c}{c+a}\right)^3 \ge \dfrac{3}{8}$.

Do đó:
$$A \ge \frac{4}{5}\left[\left(\frac{a}{a+b}\right)^3 + \left(\frac{b}{b+c}\right)^3 + \left(\frac{c}{c+a}\right)^3\right] \ge \frac{4}{5}\cdot\frac{3}{8} = \frac{3}{10}.$$

Kết quả:
$$M \ge \frac{9}{3 - A} - 3 \ge \frac{9}{3 - \dfrac{3}{10}} - 3 = \frac{1}{3}.$$

Dấu đẳng thức của bài toán xảy ra $\Leftrightarrow a = b = c$. Bài toán được chứng minh.

**Thí dụ 9.** *Cho $a, b, c$ là ba số thực dương. Chứng minh rằng*
$$\frac{a}{\sqrt{3a^2 - 4ab + 3b^2}} + \frac{b}{\sqrt{3b^2 - 4bc + 3c^2}} + \frac{c}{\sqrt{3c^2 - 4ca + 3a^2}} < 2\sqrt{2}.$$

**Lời giải.** Dễ thấy:
$$3a^2 - 4ab + 3b^2 = \frac{1}{2}(a+b)^2 + \frac{5}{2}(a-b)^2 \ge \frac{1}{2}(a+b)^2.$$

Suy ra: $\dfrac{a}{\sqrt{3a^2 - 4ab + 3b^2}} \le \dfrac{\sqrt{2}a}{a+b}$.

Tương tự: $\dfrac{b}{\sqrt{3b^2 - 4bc + 3c^2}} \le \dfrac{\sqrt{2}b}{b+c}$; $\dfrac{c}{\sqrt{3c^2 - 4ca + 3a^2}} \le \dfrac{\sqrt{2}c}{c+a}$.

Cộng vế với vế của ba bất đẳng thức trên ta được:
$$\frac{a}{\sqrt{3a^2 - 4ab + 3b^2}} + \frac{b}{\sqrt{3b^2 - 4bc + 3c^2}} + \frac{c}{\sqrt{3c^2 - 4ca + 3a^2}} \le \sqrt{2}\left(\frac{a}{a+b} + \frac{b}{b+c} + \frac{c}{c+a}\right).$$

Mặt khác:
$$\frac{a}{a+b} + \frac{b}{b+c} + \frac{c}{c+a} + \frac{b}{a+b} + \frac{c}{b+c} + \frac{a}{c+a} = 3 \quad (1).$$
Mà
$$\frac{b}{a+b} + \frac{c}{b+c} + \frac{a}{c+a} > \frac{b}{a+b+c} + \frac{c}{b+c+a} + \frac{a}{c+a+b} = 1 \quad (2),$$
nên từ $(1)$ và $(2)$ suy ra: $\dfrac{a}{a+b} + \dfrac{b}{b+c} + \dfrac{c}{c+a} < 2$.

Vậy
$$\frac{a}{\sqrt{3a^2 - 4ab + 3b^2}} + \frac{b}{\sqrt{3b^2 - 4bc + 3c^2}} + \frac{c}{\sqrt{3c^2 - 4ca + 3a^2}} < 2\sqrt{2}.$$

Bài toán được chứng minh.

**Thí dụ 10.** *Cho $a, b, c$ là ba số thực dương. Chứng minh rằng*
$$\frac{a^2}{2a^2 + 7ab + 2b^2} + \frac{b^2}{2b^2 + 7bc + 2c^2} + \frac{c^2}{2c^2 + 7ca + 2a^2} \ge \frac{3}{11}.$$

**Lời giải.** Đặt vế trái của bài toán đề ra là $M$. Ta dễ dàng chứng minh được:
$$\frac{11a^2}{2a^2 + 7ab + 2b^2} \ge \frac{3a^2}{a^2 + ab + b^2} \quad (1).$$

Tương tự:
$$\frac{11b^2}{2b^2 + 7bc + 2c^2} \ge \frac{3b^2}{b^2 + bc + c^2} \quad (2); \qquad \frac{11c^2}{2c^2 + 7ca + 2a^2} \ge \frac{3c^2}{c^2 + ca + a^2} \quad (3).$$

Cộng vế với vế của $(1), (2), (3)$ sẽ được:
$$\frac{11}{3}M \ge \frac{a^2}{a^2 + ab + b^2} + \frac{b^2}{b^2 + bc + c^2} + \frac{c^2}{c^2 + ca + a^2}.$$

Đến đây bài toán được chứng minh nếu chứng minh được:
$$A = \frac{a^2}{a^2 + ab + b^2} + \frac{b^2}{b^2 + bc + c^2} + \frac{c^2}{c^2 + ca + a^2} \ge 1.$$

Thật vậy theo bất đẳng thức Schwarz ta có:
$$\frac{a^2}{a^2 + ab + b^2} + \frac{c^2}{c(a+b+c)} \ge \frac{(a+c)^2}{a^2 + b^2 + c^2 + ab + bc + ca};$$
$$\frac{b^2}{b^2 + bc + c^2} + \frac{a^2}{a(a+b+c)} \ge \frac{(b+a)^2}{a^2 + b^2 + c^2 + ab + bc + ca};$$
$$\frac{c^2}{c^2 + ca + a^2} + \frac{b^2}{b(a+b+c)} \ge \frac{(c+b)^2}{a^2 + b^2 + c^2 + ab + bc + ca}.$$

Cộng vế với vế của ba bất đẳng thức trên rồi rút gọn ta được: $A + 1 \ge 2 \Leftrightarrow A \ge 1$.

Vậy $\dfrac{11}{3}M \ge 1 \Leftrightarrow M \ge \dfrac{3}{11}$.

Dấu đẳng thức của bài toán xảy ra $\Leftrightarrow a = b = c$. Bài toán được chứng minh.

**Thí dụ 11 (Tạp chí TH&TT bài số 6 tháng 11/2023).**
*Cho $a, b, c$ là các số thực dương. Chứng minh rằng*
$$\frac{a^5}{b^2\sqrt{(a^2 + 3ab + b^2)^3}} + \frac{b^5}{c^2\sqrt{(b^2 + 3bc + c^2)^3}} + \frac{c^5}{a^2\sqrt{(c^2 + 3ca + a^2)^3}} \ge \frac{3}{5\sqrt{5}}.$$

**Lời giải.** Đặt vế trái của bài toán đề ra là $M$. Vì
$$a^2 + 3ab + b^2 = \frac{5}{4}(a+b)^2 - \frac{1}{4}(a-b)^2 \le \frac{5}{4}(a+b)^2,$$
suy ra:
$$\frac{a^5}{b^2\sqrt{(a^2 + 3ab + b^2)^3}} \ge \frac{8a^5}{5\sqrt{5}b^2(a+b)^3}.$$

Theo bất đẳng thức Cauchy thì:
$$2\cdot\frac{(2a)^5}{(a+b)^3} + 3(a+b)^2 \ge 5\sqrt[5]{\frac{(2a)^{10}}{(a+b)^6}(a+b)^6} = 5\cdot 4a^2.$$

Do đó:
$$\frac{a^5}{(a+b)^3} \ge \frac{20a^2 - 3(a+b)^2}{64} \ge \frac{20a^2 - 6a^2 - 6b^2}{64}.$$

Dẫn đến: $\dfrac{a^5}{(a+b)^3} \ge \dfrac{7a^2 - 3b^2}{32}$.

Vậy
$$\frac{8a^5}{5\sqrt{5}b^2(a+b)^3} \ge \frac{7a^2}{4\cdot 5\sqrt{5}b^2} - \frac{3}{4\cdot 5\sqrt{5}}.$$

Tương tự:
$$\frac{8b^5}{5\sqrt{5}c^2(b+c)^3} \ge \frac{7b^2}{4\cdot 5\sqrt{5}c^2} - \frac{3}{4\cdot 5\sqrt{5}}; \qquad \frac{8c^5}{5\sqrt{5}a^2(c+a)^3} \ge \frac{7c^2}{4\cdot 5\sqrt{5}a^2} - \frac{3}{4\cdot 5\sqrt{5}}.$$

Cộng vế với vế của ba bất đẳng thức trên ta được:
$$M \ge \frac{7}{4\cdot 5\sqrt{5}}\left(\frac{a^2}{b^2} + \frac{b^2}{c^2} + \frac{c^2}{a^2}\right) - \frac{9}{4\cdot 5\sqrt{5}} \ge \frac{7\cdot 3}{4\cdot 5\sqrt{5}} - \frac{9}{4\cdot 5\sqrt{5}} = \frac{3}{5\sqrt{5}}.$$

Dấu đẳng thức của bài toán xảy ra $\Leftrightarrow a = b = c$. Bài toán được chứng minh.

**Thí dụ 12.** *Cho $a, b, c$ là ba số thực dương và $0 < 2k < t$. Chứng minh rằng*
$$\frac{a^5}{b^2\sqrt{(ka^2 + tab + kb^2)^3}} + \frac{b^5}{c^2\sqrt{(kb^2 + tbc + kc^2)^3}} + \frac{c^5}{a^2\sqrt{(kc^2 + tca + ka^2)^3}} \ge \frac{3}{(2k+t)\sqrt{2k+t}}.$$

**Lời giải.** Do $0 < 2k < t$ và từ
$$ka^2 + tab + kb^2 = \frac{2k+t}{4}(a+b)^2 - \frac{t-2k}{4}(a-b)^2 \le \frac{2k+t}{4}(a+b)^2,$$
suy ra:
$$\frac{a^5}{b^2\sqrt{(ka^2 + tab + kb^2)^3}} \ge \frac{8a^5}{(2k+t)\sqrt{2k+t}\,b^2(a+b)^3} \quad (1).$$

Tương tự:
$$\frac{b^5}{c^2\sqrt{(kb^2 + tbc + kc^2)^3}} \ge \frac{8b^5}{(2k+t)\sqrt{2k+t}\,c^2(b+c)^3} \quad (2);$$
$$\frac{c^5}{a^2\sqrt{(kc^2 + tca + ka^2)^3}} \ge \frac{8c^5}{(2k+t)\sqrt{2k+t}\,a^2(c+a)^3} \quad (3).$$

Cộng vế với vế của $(1), (2), (3)$ và đặt vế trái của bài toán đề ra là $A$ ta được:
$$A \ge \frac{8}{(2k+t)\sqrt{2k+t}}\left[\frac{a^5}{b^2(a+b)^3} + \frac{b^5}{c^2(b+c)^3} + \frac{c^5}{a^2(c+a)^3}\right].$$

Tiếp theo ta đi đánh giá biểu thức:
$$B = \frac{a^5}{b^2(a+b)^3} + \frac{b^5}{c^2(b+c)^3} + \frac{c^5}{a^2(c+a)^3}.$$

Theo bất đẳng thức Cauchy thì:
$$2\cdot\frac{(2a)^5}{(a+b)^3} + 3(a+b)^2 \ge 5\sqrt[5]{\frac{(2a)^{10}}{(a+b)^6}(a+b)^6} = 20a^2.$$

Do đó:
$$\frac{a^5}{(a+b)^3} \ge \frac{20a^2 - 3(a+b)^2}{64} \ge \frac{20a^2 - 6a^2 - 6b^2}{64},$$
hay $\dfrac{a^5}{(a+b)^3} \ge \dfrac{7a^2 - 3b^2}{32}$.

Suy ra:
$$\frac{a^5}{b^2(a+b)^3} \ge \frac{7a^2}{32b^2} - \frac{3}{32} \quad (4).$$

Tương tự:
$$\frac{b^5}{c^2(b+c)^3} \ge \frac{7b^2}{32c^2} - \frac{3}{32} \quad (5); \qquad \frac{c^5}{a^2(c+a)^3} \ge \frac{7c^2}{32a^2} - \frac{3}{32} \quad (6).$$

Cộng vế với vế của $(4), (5), (6)$ rồi áp dụng bất đẳng thức Cauchy ta thu được:
$$B \ge \frac{7}{32}\left(\frac{a^2}{b^2} + \frac{b^2}{c^2} + \frac{c^2}{a^2}\right) - \frac{9}{32} \ge \frac{7\cdot 3}{32} - \frac{9}{32} = \frac{3}{8}.$$

Vậy $A \ge \dfrac{8}{(2k+t)\sqrt{2k+t}}\cdot\dfrac{3}{8} = \dfrac{3}{(2k+t)\sqrt{2k+t}}$.

Dấu đẳng thức của bài toán xảy ra $\Leftrightarrow a = b = c$. Bài toán được chứng minh.

Dưới đây là một số bài toán dành cho bạn đọc tự giải.

### BÀI TẬP

1. Cho ba số thực dương $a, b, c$ thỏa mãn $a^4 + b^4 + c^4 = 3$. Chứng minh rằng
$$\frac{ab}{\sqrt{3a^2 + 2ab + 3b^2}} + \frac{bc}{\sqrt{3b^2 + 2bc + 3c^2}} + \frac{ca}{\sqrt{3c^2 + 2ca + 3a^2}} \le \frac{3}{\sqrt{8}}.$$

2. Cho ba số thực dương $a, b, c$ thỏa mãn $a^4 + b^4 + c^4 = 3$. Chứng minh rằng
$$\frac{ab}{\sqrt{a^2 - ab + b^2}} + \frac{bc}{\sqrt{b^2 - bc + c^2}} + \frac{ca}{\sqrt{c^2 - ca + a^2}} \le 3.$$

3. Cho ba số thực dương $a, b, c$ thỏa mãn $a^4 + b^4 + c^4 = 3$. Chứng minh rằng
$$\frac{ab}{\sqrt{2a^2 - 3ab + 2b^2}} + \frac{bc}{\sqrt{2b^2 - 3bc + 2c^2}} + \frac{ca}{\sqrt{2c^2 - 3ca + 2a^2}} \le 3.$$

4. Cho ba số thực dương $a, b, c$ thỏa mãn $a^3 + b^3 + c^3 = 3$. Chứng minh rằng
$$\frac{ab}{\sqrt{2a^2 + 3ab + 2b^2}} + \frac{bc}{\sqrt{2b^2 + 3bc + 2c^2}} + \frac{ca}{\sqrt{2c^2 + 3ca + 2a^2}} \le \frac{3}{\sqrt{7}}.$$

5. Cho $a, b, c$ là ba số thực dương. Chứng minh rằng
$$\frac{a^2}{2a^2 + 5ab + 2b^2} + \frac{b^2}{2b^2 + 5bc + 2c^2} + \frac{c^2}{2c^2 + 5ca + 2a^2} \ge \frac{1}{3}.$$

6. Cho $a, b, c, k, t$ là các số thực dương tùy ý thỏa mãn $t \ge k$. Chứng minh rằng
$$\frac{a^2}{ka^2 + tab + kb^2} + \frac{b^2}{kb^2 + tbc + kc^2} + \frac{c^2}{kc^2 + tca + ka^2} \ge \frac{3}{2k + t}.$$

7. Cho $a, b, c, t, k, r$ là các số thực dương tùy ý thỏa mãn $t \ge k \ge r$. Chứng minh rằng
$$\frac{a^2}{ra^2 + tab + kb^2} + \frac{b^2}{rb^2 + tbc + kc^2} + \frac{c^2}{rc^2 + tca + ka^2} \ge \frac{3}{r + t + k}.$$

8. Cho $a, b, c$ là các số thực dương. Chứng minh rằng
$$\frac{a^5}{b^2\sqrt{(a^2 + 5ab + b^2)^3}} + \frac{b^5}{c^2\sqrt{(b^2 + 5bc + c^2)^3}} + \frac{c^5}{a^2\sqrt{(c^2 + 5ca + a^2)^3}} \ge \frac{3}{7\sqrt{7}}.$$
