---
layout: thtt_article
title: "Giải bài kỳ trước (Bài 1/106 – Bài 10/106)"
slug: "03-giai-bai-ky-truoc-106"
section: "Giải bài kỳ trước"
category: "Giải bài kỳ trước"
author: "Tòa soạn & Bạn đọc"
issue: 109
month: 4
year: 1979
magazine_pages: "6–10"
pages: "Tr. 6–10"
lang: vi
permalink: /thtt/109/03-giai-bai-ky-truoc-106/
prev_url: /thtt/109/02-nhung-bai-tap-ve-mat-cau/
next_url: /thtt/109/04-de-ra-ky-nay-109/
---

<figure class="thtt-fig thtt-banner">
  <img src="{{ '/public/thtt/109/photos/giai-bai-ky-truoc.webp' | relative_url }}" alt="Tiêu đề mục Giải bài kỳ trước">
</figure>

### Bài 1/106

*Tìm các số tự nhiên có tính chất: khi chuyển chữ số đầu tiên của nó vào vị trí sau cùng thì ta được một số kém $8$ lần số ban đầu.*

**Lời giải** *(của Phạm Văn Hiển – $A_08$ Đại học Tổng hợp Hà Nội).* Gọi số phải tìm là

$$N = \overline{a_1 a_2 a_3 \dots a_n}.$$

Theo đầu bài ta có

$$N = 8\,\overline{a_2 a_3 \dots a_n a_1}.$$

Ta có nhận xét là $a_1$ chỉ có thể bằng $8$ hoặc bằng $9$ còn $a_2 = 1$.

Với $a_1 = 8$ ta có phép tính

$$\begin{array}{r}
1 a_3 \dots a_n 8 \\
\times \phantom{1 a_3 \dots a_n} 8 \\
\hline
8 1 a_3 \dots a_n
\end{array}$$

Thực hiện phép tính trên, đầu tiên tìm ra $a_n = 4$, thay $a_n$ ở số bị nhân bằng $4$ ta tìm ra $a_{n-1} = 8, \dots$

Cứ tiếp tục làm phép tính cho đến khi con số ở số bị nhân là số $1$, và số ở kết quả là số $8$. Khi đó ta được kết quả của phép tính nhân là

$$A = 8101265822784.$$

Với $a_1 = 9$ ta thực hiện phép tính

$$\begin{array}{r}
1 a_3 \dots a_n 9 \\
\times \phantom{1 a_3 \dots a_n} 8 \\
\hline
9 1 a_3 \dots a_n
\end{array}$$

sẽ được kết quả

$$B = 9113924050632.$$

Rõ ràng là các phép tính trên nếu được tiếp tục thực hiện thì ở kết quả ta lại thu được các con số lặp lại các con số đã thu được. Vậy các số $N$ thỏa mãn đầu bài là các số có các dạng:

$$N_1 = \underbrace{\overline{A \dots A}}_{n} \qquad \text{và} \qquad N_2 = \underbrace{\overline{B \dots B}}_{n}$$

với $n = 1, 2, 3, \dots$

---

### Bài 2/106

*Cho $P_n = n^4 + 4^n$. Hãy tìm tất cả các giá trị của $n$ để $P_n$ là số nguyên tố.*

**Lời giải** *(của Trương Đình Tâm – 9E cấp 3 Hùng Vương, Vĩnh Phú).* Ta nhận thấy rằng nếu $n$ là số chẵn thì $P_n = n^4 + 4^n$ là số chẵn lớn hơn $2$. Vậy ta chỉ xét các $n$ lẻ: $n = 2k + 1$, với $k$ nguyên và không âm.

Ta có:

$$\begin{aligned}
P_n &= n^4 + 4^n = (n^2 + 2^n)^2 - 2^{n+1} n^2 \\
&= (n^2 + 2^n)^2 - 2^{2(k+1)} \cdot n^2 \\
&= \underbrace{(n^2 + 2^n + 2^{k+1} n)}_{A_n} \underbrace{(n^2 + 2^n - 2^{k+1} n)}_{B_n}.
\end{aligned}$$

1) Trường hợp $k > 0$.

Ta dễ dàng nhận thấy $A_n > B_n$.

Mặt khác

$$\begin{aligned}
B_n &= n^2 + 2^n - 2^{k+1} n = n^2 + 2^{2k+1} - 2^{k+1} \cdot n \\
&= n^2 + 2^{2k} - 2 \cdot 2^k \cdot n + 2^{2k} \\
&= (n - 2^k)^2 + 2^{2k} > 1.
\end{aligned}$$

Nghĩa là khi $k > 0$, $P_n$ không thể là số nguyên tố.

2) Trường hợp $k = 0$.

Khi đó $n = 1$ và $P_1 = 5$ là số nguyên tố.

Vậy $P_n$ là số nguyên tố khi và chỉ khi $n = 1$.

*L.H.*

---

### Bài 3/106

*Cho ba số dương $a, b, c$. Người ta lập các dãy số $\{u_n\}, \{v_n\}, \{w_n\}$ như sau: $u_1 = a, v_1 = b, w_1 = c$; với $n \ge 2$ thì*

$$u_n = \sqrt{v_{n-1} w_{n-1}}, \qquad v_n = \sqrt{u_{n-1} w_{n-1}}, \qquad w_n = \sqrt{v_{n-1} u_{n-1}}.$$

*Tìm giới hạn của các dãy số đó. Biết rằng $\lim_{x \to 0} A^x = 1$, với $A$ là hằng số dương.*

**Lời giải** *(của Nguyễn Thanh Nhã – lớp 10c, trường cấp 3 Lê Hồng Phong, Thành phố Hồ Chí Minh).* Theo đầu bài ta có:

$$u_n v_n w_n = \sqrt{v_{n-1} w_{n-1}} \cdot \sqrt{u_{n-1} w_{n-1}} \cdot \sqrt{v_{n-1} u_{n-1}} = u_{n-1} v_{n-1} w_{n-1}.$$

Vậy

$$u_n v_n w_n = u_{n-1} v_{n-1} w_{n-1} = \dots = u_1 v_1 w_1 = abc. \tag{1}$$

Mặt khác

$$v_n w_n = \sqrt{u_{n-1} w_{n-1}} \cdot \sqrt{u_{n-1} v_{n-1}} = \sqrt{u_{n-1} v_{n-1} w_{n-1}} \cdot \sqrt{u_{n-1}} = \sqrt{abc}\sqrt{u_{n-1}}. \tag{2}$$

Từ (1) và (2) ta được:

$$u_n = (abc)^{1/2} \cdot u_{n-1}^{-1/2}. \tag{3}$$

Theo (3) ta tìm được:

$$u_n = (abc)^{\frac{1}{2} - \frac{1}{2^2} + \frac{1}{2^3} - \frac{1}{2^4} + \dots + (-1)^n \frac{1}{2^{n-1}}} \times a^{(-1)^{n+1} \frac{1}{2^{n-1}}}.$$

Đặt $p_n = \frac{1}{2} - \frac{1}{2^2} + \dots + (-1)^n \frac{1}{2^{n-1}}$. Khi $n \to \infty$ thì $p_n \to p$:

$$p = \left(\frac{1}{2} + \frac{1}{2^3} + \dots\right) - \left(\frac{1}{2^2} + \frac{1}{2^4} + \dots\right) = \frac{1/2}{1 - 1/2^2} - \frac{1/2^2}{1 - 1/2^2} = \frac{2}{3} - \frac{1}{3} = \frac{1}{3}.$$

Mặt khác ta có:

$$\lim_{n \to \infty} (-1)^{n+1} \frac{1}{2^{n-1}} = 0.$$

Vậy

$$\lim_{n \to \infty} u_n = \lim_{n \to \infty} (abc)^{p_n} \cdot \lim_{n \to \infty} a^{(-1)^{n+1} \frac{1}{2^{n-1}}} = \sqrt[3]{abc}.$$

Một cách hoàn toàn tương tự ta sẽ tìm được

$$\lim_{n \to \infty} v_n = \lim_{n \to \infty} w_n = \sqrt[3]{abc}.$$

*L.H.*

---

### Bài 4/106

*Giải phương trình:*

$$27^{\log_6 x} - 6 \cdot 64^{\log_6 x} = 6x^2 - 11x \cdot 8^{\log_6 x}.$$

**Lời giải** *(của nhiều bạn).* Điều kiện để lôga có nghĩa là $x > 0$. Do $x = 6^{\log_6 x}$ nên phương trình đã cho có thể viết dưới dạng

$$27^{\log_6 x} - 6 \cdot 64^{\log_6 x} = 6 \cdot 36^{\log_6 x} - 11 \cdot 6^{\log_6 x} \cdot 8^{\log_6 x}$$

hay

$$27^{\log_6 x} - 6 \cdot 36^{\log_6 x} + 11 \cdot 48^{\log_6 x} - 6 \cdot 64^{\log_6 x} = 0.$$

Chia hai vế của phương trình cho $64^{\log_6 x}$ ta được phương trình tương đương

$$\left(\frac{3}{4}\right)^{3\log_6 x} - 6\left(\frac{3}{4}\right)^{2\log_6 x} + 11\left(\frac{3}{4}\right)^{\log_6 x} - 6 = 0.$$

Đặt $y = \left(\frac{3}{4}\right)^{\log_6 x}$ ta có

$$y^3 - 6y^2 + 11y - 6 = 0.$$

Giải phương trình này ta được các nghiệm $y_1 = 1$, $y_2 = 2$, $y_3 = 3$. (Chú ý là tổng các hệ số của phương trình bằng $0$ nên nó có nghiệm bằng $1$).

- Từ $\left(\frac{3}{4}\right)^{\log_6 x} = 1$ ta tìm được $x = 1$.
- Từ $\left(\frac{3}{4}\right)^{\log_6 x} = 2$ ta tìm được $x = 6^{\log_{3/4} 2}$.
- Từ $\left(\frac{3}{4}\right)^{\log_6 x} = 3$ ta tìm được $x = 6^{\log_{3/4} 3}$.

Vậy các nghiệm của phương trình ban đầu là

$$x_1 = 1, \qquad x_2 = 6^{\log_{3/4} 2}, \qquad x_3 = 6^{\log_{3/4} 3}.$$

---

### Bài 5/106

*Chứng minh rằng*

$$4498 < \sum_{i=1}^{15^4} \frac{1}{\sqrt[4]{i}} < 4500.$$

**Lời giải** *(của nhiều bạn).* Trước hết ta chứng minh bổ đề:

Với mọi số tự nhiên $n$ thì

$$\frac{4}{3}\left[\sqrt[4]{(n+1)^3} - \sqrt[4]{n^3}\right] < \frac{1}{\sqrt[4]{n}} < \frac{4}{3}\left[\sqrt[4]{n^3} - \sqrt[4]{(n-1)^3}\right].$$

*Chứng minh:*

$$\frac{4}{3}\left[\sqrt[4]{(n+1)^3} - \sqrt[4]{n^3}\right] < \frac{1}{\sqrt[4]{n}} \tag{1}$$

$$\begin{aligned}
&\Leftrightarrow (n+1)^{3/4} - n^{3/4} < \frac{3}{4n^{1/4}} \\
&\Leftrightarrow \left(1 + \frac{1}{n}\right)^{3/4} < 1 + \frac{3}{4n} \\
&\Leftrightarrow \left(1 + \frac{1}{n}\right)^3 < \left(1 + \frac{3}{4n}\right)^4 \\
&\Leftrightarrow \frac{3}{8n^2} + \frac{11}{16n^3} + \frac{81}{256n^4} > 0.
\end{aligned}$$

Bất đẳng thức trên hiển nhiên đúng, vậy (1) đúng.

Biến đổi tương tự ta có:

$$\frac{1}{\sqrt[4]{n}} < \frac{4}{3}\left[\sqrt[4]{n^3} - \sqrt[4]{(n-1)^3}\right] \tag{2}$$

$$\begin{aligned}
&\Leftrightarrow \left(1 - \frac{1}{n}\right)^3 < \left(1 - \frac{3}{4n}\right)^4 \\
&\Leftrightarrow \frac{3}{8n^2} - \frac{11}{16n^3} + \frac{81}{256n^4} > 0 \\
&\Leftrightarrow \left(n - \frac{11}{12}\right)^2 + \frac{1}{288} > 0.
\end{aligned}$$

Bất đẳng thức này cũng hiển nhiên đúng, vậy (2) đúng.

Kết hợp (1) và (2) bổ đề đã được chứng minh.

Áp dụng bổ đề ta có:

$$\begin{aligned}
\frac{4}{3}\left(\sqrt[4]{2^3} - \sqrt[4]{1}\right) &< \frac{1}{\sqrt[4]{1}} < \frac{4}{3}\left(\sqrt[4]{1} - 0\right) \\
\frac{4}{3}\left(\sqrt[4]{3^3} - \sqrt[4]{2^3}\right) &< \frac{1}{\sqrt[4]{2}} < \frac{4}{3}\left(\sqrt[4]{2^3} - \sqrt[4]{1}\right) \\
&\;\;\vdots \\
\frac{4}{3}\left(\sqrt[4]{(n+1)^3} - \sqrt[4]{n^3}\right) &< \frac{1}{\sqrt[4]{n}} < \frac{4}{3}\left(\sqrt[4]{n^3} - \sqrt[4]{(n-1)^3}\right).
\end{aligned}$$

Cộng $n$ bất đẳng thức trên ta được

$$\frac{4}{3}\left[\sqrt[4]{(n+1)^3} - 1\right] < \sum_{i=1}^n \frac{1}{\sqrt[4]{i}} < \frac{4}{3}\sqrt[4]{n^3}.$$

Thay $n = 15^4$ ta có

$$4498 < \frac{4}{3}(15^3 - 1) < \frac{4}{3}\left(\sqrt[4]{(15^4 + 1)^3} - 1\right) < \sum_{i=1}^{15^4} \frac{1}{\sqrt[4]{i}} < \frac{4}{3}\sqrt[4]{15^{4 \cdot 3}} = 4500,$$

tức là

$$4498 < \sum_{i=1}^{15^4} \frac{1}{\sqrt[4]{i}} < 4500 \quad (\text{đ.p.c.m.}).$$

---

### Bài 6/106

*Chứng minh rằng với mọi số tự nhiên $n$ ta có*

$$\sqrt[n]{(n+1)!} \ge 1 + \sqrt[n]{n!}.$$

**Lời giải** *(của Trần Duy Liên – $A_08$ Đại học Tổng hợp Hà Nội).* Bất đẳng thức cần chứng minh tương đương với

$$1 \ge \sqrt[n]{\frac{1}{(n+1)!}} + \sqrt[n]{\frac{n!}{(n+1)!}}.$$

Với $n = 1$ ta có đẳng thức $1 = 1$. Với $n > 1$, áp dụng bất đẳng thức Côsi cho $n$ số dương không bằng nhau ta có:

$$\sqrt[n]{\frac{1}{(n+1)!}} < \frac{1}{n}\left(\frac{1}{2} + \frac{1}{3} + \dots + \frac{1}{n+1}\right),$$

$$\sqrt[n]{\frac{n!}{(n+1)!}} < \frac{1}{n}\left(\frac{1}{2} + \frac{2}{3} + \dots + \frac{n}{n+1}\right).$$

Vậy:

$$\sqrt[n]{\frac{1}{(n+1)!}} + \sqrt[n]{\frac{n!}{(n+1)!}} < \frac{1}{n} \cdot n = 1 \quad (\text{đ.p.c.m.}).$$

Nhiều bạn đã chứng minh bất đẳng thức tổng quát hơn: với $n$ số dương bất kỳ $a_1, \dots, a_n$ thì

$$\sqrt[n]{(1 + a_1)\dots(1 + a_n)} \ge 1 + \sqrt[n]{a_1 \dots a_n}$$

và đều chứng minh bằng phương pháp qui nạp. Có thể dùng ngay cách chứng minh như trên để chứng minh bất đẳng thức tổng quát.

---

### Bài 7/106

*Chứng minh rằng phương trình sau đây không có nghiệm nguyên dương với mọi số tự nhiên $m, n$:*

$$(9 + \sqrt{61})^x + (9 - \sqrt{61})^x = m \cdot 2^{x + n + 1}.$$

**Lời giải.** Chia hai vế của phương trình cho $2^x$ ta được phương trình tương đương

$$\left(\frac{9 + \sqrt{61}}{2}\right)^x + \left(\frac{9 - \sqrt{61}}{2}\right)^x = m \cdot 2^{n+1}. \tag{*}$$

Đặt $y_1 = (9 + \sqrt{61})/2$, $y_2 = (9 - \sqrt{61})/2$ thì $y_1$ và $y_2$ là hai nghiệm của phương trình

$$y^2 - 9y + 5 = 0.$$

Vế phải của phương trình $(*)$ luôn chia hết cho $4$. Ta chứng minh vế trái của nó là số nguyên không chia hết cho $4$. Thực vậy gọi vế trái là $S_x$ ta có

$$\begin{aligned}
S_x &= y_1^x + y_2^x \\
&= (y_1 + y_2)(y_1^{x-1} + y_2^{x-1}) - y_1 y_2 (y_1^{x-2} + y_2^{x-2}) \\
&= 9 S_{x-1} - 5 S_{x-2}.
\end{aligned}$$

Tương tự: $S_{x-1} = 9 S_{x-2} - 5 S_{x-3}$.

Suy ra

$$S_x = 76 S_{x-2} - 45 S_{x-3} = 4(19 S_{x-2} - 11 S_{x-3}) - S_{x-3}.$$

Như vậy $S_x$ và $S_{x-3}$ hoặc cùng chia hết cho $4$ hoặc cùng không chia hết cho $4$.

Nếu $S_x$ chia hết cho $4$ thì $S_{x-3}, S_{x-6}, S_{x-9}, \dots$ đều chia hết cho $4$, do đó một trong các số $S_1, S_2, S_3$ phải chia hết cho $4$. Nhưng

$$\begin{aligned}
S_1 &= y_1 + y_2 = 9, \\
S_2 &= y_1^2 + y_2^2 = (y_1 + y_2)^2 - 2 y_1 y_2 = 9^2 - 2 \cdot 5 = 71, \\
S_3 &= 9 S_2 - 5 S_1 = 9 \cdot 71 - 5 \cdot 9 = 594
\end{aligned}$$

đều là các số không chia hết cho $4$. Vậy $S_x$ không chia hết cho $4$ với mọi số tự nhiên $x$. (Chú ý: vì $S_1, S_2$ là các số nguyên nên từ công thức $S_x = 9 S_{x-1} - 5 S_{x-2}$ suy ra $S_x$ là số nguyên với mọi số tự nhiên $x$). Vì thế phương trình đã cho không có nghiệm nguyên dương.

*T.T.*

---

### Bài 8/106

*Chứng minh rằng nếu hình hộp chữ nhật có ba cạnh là $a, b, c$, thể tích $V$, ba góc tạo bởi đường chéo và ba cạnh $a, b, c$ tương ứng là $\alpha, \beta, \gamma$ thì ta có bất đẳng thức*

$$\frac{a^6}{\cos^{12}\alpha} + \frac{b^6}{\cos^{12}\beta} + \frac{c^6}{\cos^{12}\gamma} \ge 2187 V^2.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/109/figures/fig-03-bai8.svg' | relative_url }}" alt="Hình hộp chữ nhật ba cạnh a, b, c, đường chéo AC và góc alpha">
  <figcaption>Hình vẽ Bài 8/106</figcaption>
</figure>

**Lời giải** *(của nhiều bạn).* Xét tam giác $ABC$, vì $AB \perp BC$ (do $AB$ vuông góc với mặt phẳng đáy) nên ta có

$$\cos\alpha = \frac{a}{AC} = \frac{a}{\sqrt{a^2 + b^2 + c^2}},$$

do đó

$$\frac{a^6}{\cos^{12}\alpha} = \frac{(a^2 + b^2 + c^2)^6}{a^6}.$$

Tương tự ta có:

$$\frac{b^6}{\cos^{12}\beta} = \frac{(a^2 + b^2 + c^2)^6}{b^6}, \qquad \frac{c^6}{\cos^{12}\gamma} = \frac{(a^2 + b^2 + c^2)^6}{c^6}.$$

Cộng ba đẳng thức trên vế với vế, ta được:

$$\frac{a^6}{\cos^{12}\alpha} + \frac{b^6}{\cos^{12}\beta} + \frac{c^6}{\cos^{12}\gamma} = (a^2 + b^2 + c^2)^6 \left(\frac{1}{a^6} + \frac{1}{b^6} + \frac{1}{c^6}\right). \tag{*}$$

Áp dụng bất đẳng thức Côsi với $3$ số dương, lần lượt ta có:

$$a^2 + b^2 + c^2 \ge 3\sqrt[3]{a^2 b^2 c^2},$$

$$\frac{1}{a^6} + \frac{1}{b^6} + \frac{1}{c^6} \ge \frac{3}{a^2 b^2 c^2}.$$

Từ đây suy ra

$$(a^2 + b^2 + c^2)^6 \left(\frac{1}{a^6} + \frac{1}{b^6} + \frac{1}{c^6}\right) \ge 3^7 a^2 b^2 c^2 = 2187 V^2.$$

Kết hợp với đẳng thức $(*)$ ta suy ra điều cần chứng minh.

*T.T.*

---

### Bài 9/106

*Chứng minh rằng*

$$2\sqrt[k]{n} \ge \sqrt[k]{n + \sqrt[n]{k}} + \sqrt[k]{n - \sqrt[n]{k}},$$

*với $n$ và $k$ là số tự nhiên.*

**Lời giải** *(của bạn Nguyễn Ngọc Khánh – 8c Đoàn Kết III Hà Nội và Ngô Duy Ninh – 12c cấp III Quang Trung, Quy Nhơn).*

Trước hết ta chứng minh bất đẳng thức

$$\frac{a^k + b^k}{2} \ge \left(\frac{a + b}{2}\right)^k \tag{*}$$

với $k$ là số tự nhiên và $a, b > 0$.

Với $k = 1$ bất đẳng thức $(*)$ trở thành một đẳng thức đúng. Giả sử bất đẳng thức $(*)$ đúng với $k = n$, tức là ta có

$$\frac{a^n + b^n}{2} \ge \left(\frac{a + b}{2}\right)^n.$$

Nhân hai vế của bất đẳng thức này với $(a + b)/2$ (dương) ta được:

$$\frac{a^n + b^n}{2} \cdot \frac{a + b}{2} \ge \left(\frac{a + b}{2}\right)^{n+1}.$$

Muốn chứng minh $\frac{a^{n+1} + b^{n+1}}{2} \ge \left(\frac{a + b}{2}\right)^{n+1}$ ta chỉ cần chứng minh

$$\frac{a^{n+1} + b^{n+1}}{2} \ge \frac{a^n + b^n}{2} \cdot \frac{a + b}{2}$$

hay

$$2a^{n+1} + 2b^{n+1} - a b^n - a^n b \ge 0$$

$$a^{n+1} + b^{n+1} + a^n(a - b) - b^n(a - b) \ge 0.$$

Để chứng minh bất đẳng thức trên ta chỉ cần chứng minh:

$$(a - b)(a^n - b^n) \ge 0.$$

Bất đẳng thức này luôn luôn đúng (do $a, b > 0$ nên nếu $a \ge b$ thì $a^n \ge b^n$, còn nếu $a < b$ thì $a^n < b^n$).

Như vậy, bất đẳng thức $(*)$ cũng đúng với $k = n + 1$. Theo nguyên lý quy nạp, bất đẳng thức $(*)$ đúng với mọi số tự nhiên $k$.

Bây giờ ta áp dụng bất đẳng thức vừa chứng minh, bằng cách đặt:

$$a = \sqrt[k]{n + \sqrt[n]{k}}, \qquad b = \sqrt[k]{n - \sqrt[n]{k}},$$

ta có

$$\left(\frac{\sqrt[k]{n + \sqrt[n]{k}} + \sqrt[k]{n - \sqrt[n]{k}}}{2}\right)^k \le \frac{n + \sqrt[n]{k} + n - \sqrt[n]{k}}{2} = n.$$

Lấy căn bậc $k$ cả hai vế ta có:

$$\frac{\sqrt[k]{n + \sqrt[n]{k}} + \sqrt[k]{n - \sqrt[n]{k}}}{2} \le \sqrt[k]{n}$$

hay

$$2\sqrt[k]{n} \ge \sqrt[k]{n + \sqrt[n]{k}} + \sqrt[k]{n - \sqrt[n]{k}} \quad (\text{đ.p.c.m.}).$$

*Chú ý:* Trong trường hợp $k$ là số chẵn thì ta phải đặt điều kiện để cho căn có nghĩa, cụ thể là $n \ge \sqrt[n]{k}$ hay $n^n \ge k$.

*T.T.*

---

### Bài 10/106

*Có tồn tại hay không một đa thức $f(x)$ hệ số nguyên không đồng nhất bằng $0$ có giá trị tuyệt đối các hệ số nhỏ hơn $8$ mà chia hết cho đa thức*

$$g(x) = 4x^3 - 4x^2 - 1979?$$

**Lời giải.** Ta chứng minh bổ đề:

Nếu đa thức $f(x) = a_0 x^n + a_1 x^{n-1} + \dots + a_n$ ($a_0 \ne 0$) có một nghiệm là $x_1$ thì

$$x_1 \le 1 + \max |a_i / a_0| \quad (i = 1, 2, \dots, n).$$

*Chứng minh:* Do $x_1$ là nghiệm của phương trình $f(x) = 0$ nên

$$a_0 x_1^n + a_1 x_1^{n-1} + \dots + a_n = 0. \tag{1}$$

Nếu $x_1 \le 1$ thì bất đẳng thức cần chứng minh hiển nhiên là đúng. Giả sử $x_1 > 1$: chia hai vế của (1) cho $a_0$ ta được

$$x_1^n = -\left(\frac{a_1}{a_0} x_1^{n-1} + \dots + \frac{a_n}{a_0}\right) \le |a_1/a_0| x_1^{n-1} + \dots + |a_n/a_0|.$$

Đặt $M = \max |a_i/a_0|$ thì từ bất đẳng thức trên suy ra

$$x_1^n \le M \frac{x_1^n - 1}{x_1 - 1}$$

hay

$$x_1 \le 1 + M - \frac{M}{x_1^n} < 1 + M.$$

Bổ đề được chứng minh.

Giả sử tồn tại đa thức $f(x) = a_0 x^n + a_1 x^{n-1} + \dots + a_n$ thỏa mãn điều kiện của đầu bài:

$$f(x) = g(x) \cdot h(x)$$

($h(x)$ không nhất thiết có hệ số nguyên).

Ta có $g(8) = 4 \cdot 8^3 - 4 \cdot 8^2 - 1979 = -187 < 0$, $g(10) = 4 \cdot 10^3 - 4 \cdot 10^2 - 1979 = 1621 > 0$, nên $g(x)$ có nghiệm $x_0$ mà $8 < x_0 < 10$.

Rõ ràng $x_0$ cũng là nghiệm của $f(x)$. Theo bổ đề ta có

$$x_0 \le 1 + \max |a_i / a_0|.$$

Vậy

$$\max |a_i / a_0| \ge x_0 - 1 > 8 - 1 = 7.$$

Nhưng điều đó không thể có vì $\max |a_i| < 8$ và $|a_0| \ge 1$.

Do đó không tồn tại đa thức $f(x)$ thỏa mãn điều kiện của đầu bài.
