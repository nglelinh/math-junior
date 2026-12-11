---
layout: thtt_article
title: "Giải bài kỳ trước (Bài 1/109 – Bài 10/109)"
slug: "03-giai-bai-ky-truoc-109"
section: "Giải bài kỳ trước"
issue: 112
month: "1–2"
year: 1980
magazine_pages: "8–12"
lang: vi
permalink: /thtt/112/03-giai-bai-ky-truoc-109/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/112/photos/giai-bai-ky-truoc.webp' | relative_url }}" alt="Minh họa tiêu đề chuyên mục Giải bài kỳ trước">
  <figcaption>Tiêu đề chuyên mục Giải bài kỳ trước (THTT Số 112, tr. 8)</figcaption>
</figure>

### Bài 1/109

Cho phương trình

$$(-1)^{[x]}\left(x - 2\left[\frac{x}{2}\right] - 1\right) = \{x\} - 1. \tag{1}$$

Người ta lấy $1979$ nghiệm không âm $x_1, x_2, \dots, x_{1979}$ của phương trình đó thỏa mãn điều kiện $x_{n+1} - x_n \ge 1/2$ ($n = 1, 2, \dots, 1978$).

a. Tìm giá trị nhỏ nhất có thể có của $x_{1979}$.

b. Khi $x_{1979}$ nhận giá trị nhỏ nhất thì trong số $1979$ nghiệm nói trên có thể có nhiều nhất bao nhiêu nghiệm nguyên và có ít nhất bao nhiêu nghiệm nguyên?

**Lời giải** *(của Ngô Duy Ninh — Quy Nhơn).* Ta tìm tất cả các nghiệm không âm của $(1)$.

Lấy $x = 2m + \alpha$ với $0 \le \alpha < 1$ và $m$ nguyên không âm thay vào $(1)$ ta được

$$(-1)^{2m}(2m + \alpha - 2m - 1) = \alpha - 1 \quad \text{hay} \quad \alpha - 1 = \alpha - 1.$$

Như vậy $x = 2m + \alpha$ với $0 \le \alpha < 1$ và $m$ nguyên không âm là nghiệm của $(1)$.

Lấy $x = 2m + 1 + \alpha$ với $0 \le \alpha < 1$ và $m$ nguyên không âm thay vào $(1)$ ta được:

$$(-1)^{2m+1}(2m + 1 + \alpha - 2m - 1) = \alpha - 1 \quad \text{hay} \quad \alpha = \frac{1}{2}.$$

Vậy $(1)$ còn có nghiệm $x = 2m + \dfrac{3}{2}$ *(nguyên bản in $2m + 1/2$)* với $m$ nguyên không âm.

**a.** Như vậy ta có nhận xét nếu lấy các nghiệm theo điều kiện $x_{n+1} - x_n \ge 1/2$ thì trong khoảng $[2m, 2(m+1))$ chỉ có thể lấy nhiều nhất $3$ nghiệm. Do vậy muốn $x_{1979}$ nhỏ nhất thì trong mỗi khoảng $[2m, 2(m+1))$ lấy $3$ nghiệm, tức là $1977$ nghiệm đầu phải lấy trong khoảng $[0, 1318)$:

$$x_{1977} = 1317{,}5, \qquad x_{1978} = 1318, \qquad x_{1979} = 1318{,}5.$$

Giá trị nhỏ nhất phải tìm là $x_{1979} = 1318{,}5$.

**b.** Theo câu a thì $1977$ nghiệm đầu phải lấy trong $659$ khoảng $[2m, 2(m+1))$, mỗi khoảng lấy $3$ nghiệm. Ta thấy trong mỗi khoảng chỉ có một giá trị nguyên là $2m$, vậy trong $1977$ nghiệm đầu có nhiều nhất $659$ nghiệm nguyên. Vậy trong $1979$ nghiệm có nhiều nhất $660$ nghiệm nguyên. Rõ ràng trong $1979$ nghiệm có ít nhất $1$ nghiệm nguyên là $x_{1978} = 1318$.

### Bài 2/109

Trên một bàn cờ châu Âu người ta viết vào các số từ $1$ đến $64$ (mỗi ô viết một số khác nhau). Chứng minh rằng luôn luôn tìm được một ô trắng và một ô đen sao cho hiệu hai số ghi trên đó không bé hơn $5$.

**Lời giải** *(của Vũ Tám — S.P. 10+3 Hà Bắc).* Có thể chứng minh luôn tìm được một ô trắng và một ô đen sao cho hiệu hai số ghi trên đó không bé hơn $31$. Thật vậy gọi $a_i$ là các số viết trong các ô trắng và $b_i$ là các số viết trong các ô đen. Ta có thể giả sử

$$a_1 > a_2 > \dots > a_{32}, \qquad b_1 > b_2 > \dots > b_{32}.$$

Ta có:

$$a_1 \ge a_2 + 1 \ge a_3 + 2 \ge \dots \ge a_{32} + 31,$$

$$b_1 \ge b_2 + 1 \ge b_3 + 2 \ge \dots \ge b_{32} + 31.$$

Như vậy

$$a_1 + b_1 \ge a_{32} + b_{32} + 62,$$

hay

$$(a_1 - b_{32}) + (b_1 - a_{32}) \ge 62.$$

Từ đây suy ra ít nhất một trong hai số $(a_1 - b_{32})$, $(b_1 - a_{32})$ không bé hơn $31$ (đ.p.c.m.).

### Bài 3/109

Cho bốn số tự nhiên $a, b, c, d$; biết rằng tổng của bốn số đó chia hết cho một số bất kỳ trong bốn số đó và một số bất kỳ trong bốn số đó nhỏ hơn tổng của ba số còn lại. Chứng minh rằng có ít nhất hai số bằng nhau.

**Lời giải.** Ta có thể giả thiết $a \le b \le c \le d$. Đặt $p = a + b + c + d$. Theo giả thiết $d < a + b + c$.

Vậy:

$$2d < p \le 4d.$$

Nhưng cũng theo giả thiết $p \mathrel{\vdots} d$ nên chỉ xảy ra hai trường hợp:

1. $p = 4d$, khi đó $a = b = c = d$ và điều kết luận là đúng.
2. $p = 3d$, khi đó $a + b + c = 2d$ $(1)$.

Từ giả thiết ta suy ra:

$$a + b + d = kc \tag{2}$$

$$a + c + d = tb. \tag{3}$$

Nếu không có số nào bằng nhau thì từ $(1)$, $(2)$, $(3)$ suy ra:

$$t > k > 2 \quad \text{hay} \quad t \ge 4. \tag{*}$$

Nhưng cộng $(1)$ với $(2)$ với $(3)$ thì lại được:

$$\begin{aligned}
3a &= (k - 2)c + (t - 2)b \\
&\ge c + (t - 2)b \\
&> a + (t - 2)a,
\end{aligned}$$

hay

$$3a > ta - a \Rightarrow 4a > ta \Leftrightarrow t < 4,$$

mâu thuẫn với $(*)$. Vậy có ít nhất hai số bằng nhau.

### Bài 4/109

Trên đáy lớn $AB$ của hình thang $ABCD$ cho điểm $M$. Tìm trên đáy $CD$ một điểm $N$ sao cho diện tích của tứ giác nhận được do các đường thẳng $AN, BN, CM, DM$ cắt nhau tạo thành là lớn nhất.

**Lời giải.** Gọi $O$ là giao của $AD$ và $BC$, $MO$ cắt $DC$ ở $N$. Ta chứng minh $N$ là điểm phải tìm.

Giả sử $AN, BN$ cắt $DM, CM$ tương ứng ở $E$ và $F$. $N_1$ là một điểm tùy ý trên $DC$ khác $N$; $AN_1, BN_1$ cắt $DM, CM$ tương ứng ở $E_1$ và $F_1$. Ta chứng minh diện tích tứ giác $MENF$ lớn hơn diện tích tứ giác $ME_1N_1F_1$ là xong.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/112/figures/fig-03-b4.svg' | relative_url }}" alt="Hình minh họa Bài 4/109: Hình thang ABCD và tứ giác MENF đạt diện tích lớn nhất">
  <figcaption>Minh họa lời giải Bài 4/109</figcaption>
</figure>

Dễ dàng chứng minh được $EF \parallel AB$. Giả sử đường thẳng qua $EF$ cắt $AN_1$ và $BN_1$ tương ứng ở $L$ và $K$. Ta dễ dàng chứng minh được $EL = FK$. Do đó diện tích $ENN_1L$ bằng diện tích $FNN_1K$. Từ đó nếu gọi $Q$ là giao của $AN_1$ và $BN$ ta sẽ chứng minh được diện tích $EE_1QN$ lớn hơn diện tích $QN_1F_1F$. Từ đó suy ra điều phải chứng minh.

### Bài 5/109

Tìm nghiệm nguyên dương của hệ bất phương trình sau:

$$\begin{cases}
2^x - |y^2 - y| + 1 > 0 \\
2^x + |y - 1| < 5.
\end{cases}$$

**Lời giải** *(của nhiều bạn).* Vì $y \ge 1$ nên $y^2 - y \ge 0$ và $y - 1 \ge 0$, do đó chỉ cần tìm nghiệm nguyên dương của hệ:

$$\begin{cases}
2^x - y^2 + y + 1 > 0 & (1) \\
5 > 2^x + y - 1. & (2)
\end{cases}$$

Cộng $(1)$ và $(2)$ vế với vế ta được:

$$y^2 < 7 \Rightarrow y = 1, 2.$$

- Với $y = 1$, thay vào $(2)$ ta được $2^x < 5 \Rightarrow x = 1, 2$. Thay $(x, y) = (1, 1)$ và $(2, 1)$ vào hệ bất phương trình ta thấy hệ được nghiệm đúng.
- Với $y = 2$, thay vào $(2)$ ta được $2^x < 4 \Rightarrow x = 1$. Thử lại ta cũng thấy $(x, y) = (1, 2)$ là nghiệm của hệ bất phương trình.

Tóm lại hệ bất phương trình có $3$ nghiệm nguyên dương là:

$$x = 1, y = 1; \qquad x = 1, y = 2; \qquad x = 2, y = 1.$$

### Bài 6/109

Giải phương trình

$$\sin^6 x - 3\sin^8 x - \frac{1}{256} = 0$$

với $x$ thỏa mãn điều kiện $|\sin x| < \dfrac{\sqrt{3}}{3}$.

**Lời giải.**

*Cách 1 (của Nguyễn Thanh Nhã — 11 C8 Lê Hồng Phong, TP Hồ Chí Minh).* Phương trình đã cho tương đương với

$$\sin^6 x\,(1 - 3\sin^2 x) = \frac{1}{256}. \tag{*}$$

Vì $|\sin x| < \sqrt{3}/3$ nên $\sin^2 x < 1/3$ hay $1 - 3\sin^2 x > 0$.

Áp dụng bất đẳng thức Côsi cho $4$ số không âm trong đó $1$ số bằng $1 - 3\sin^2 x$ và $3$ số bằng $\sin^2 x$, ta có:

$$\sin^6 x\,(1 - 3\sin^2 x) \le \left[\frac{(1 - 3\sin^2 x) + 3\sin^2 x}{4}\right]^4 = \frac{1}{256}.$$

Vậy đẳng thức $(*)$ xảy ra khi và chỉ khi

$$\sin^2 x = 1 - 3\sin^2 x \quad \text{hay} \quad \sin^2 x = \frac{1}{4}, \qquad x = \pm\frac{\pi}{6} + k\pi.$$

*Cách 2 (của Ngô Duy Ninh — Qui Nhơn).* Ta phải giải phương trình

$$\sin^6 x = 3\sin^8 x + \frac{1}{2^8}. \tag{1}$$

Áp dụng bất đẳng thức Côsi cho $4$ số không âm gồm $3$ số $\sin^8 x$ và số $1/2^8$ ta có:

$$3\sin^8 x + \frac{1}{2^8} \ge 4\sqrt[4]{\frac{\sin^{24} x}{2^8}} = \sin^6 x.$$

Vậy đẳng thức $(1)$ xảy ra $\Leftrightarrow \sin^8 x = 1/2^8 \Leftrightarrow |\sin x| = 1/2 < \sqrt{3}/3 \Leftrightarrow x = \pm\dfrac{\pi}{6} + k\pi$.

*Cách 3 (của nhiều bạn).* Phân tích vế trái của phương trình thành tích:

$$\begin{aligned}
\sin^6 x - 3\sin^8 x - \frac{1}{256} &= \left(\sin^4 x - \frac{\sin^2 x}{2} + \frac{1}{16}\right)\left(-3\sin^4 x - \frac{\sin^2 x}{2} - \frac{1}{16}\right) \\
&= -\left(\sin^2 x - \frac{1}{4}\right)^2\left(3\sin^4 x + \frac{\sin^2 x}{2} + \frac{1}{16}\right).
\end{aligned}$$

Vì $3\sin^4 x + \dfrac{\sin^2 x}{2} + \dfrac{1}{16} > 0$ nên phương trình tương đương với

$$\sin^2 x = \frac{1}{4} \Leftrightarrow |\sin x| = \frac{1}{2} < \frac{\sqrt{3}}{3} \Leftrightarrow x = \pm\frac{\pi}{6} + k\pi.$$

### Bài 7/109

Giải và biện luận hệ phương trình theo thông số $m$:

$$\begin{cases}
\dfrac{2x_1^2 - 4\cos m \cdot x_1 + 1}{x_1 - 2\cos m} = x_2 \\
\dfrac{2x_2^2 - 4\cos m \cdot x_2 + 1}{x_2 - 2\cos m} = x_3 \\
\dotfill \\
\dfrac{2x_{n-1}^2 - 4\cos m \cdot x_{n-1} + 1}{x_{n-1} - 2\cos m} = x_n \\
\dfrac{2x_n^2 - 4\cos m \cdot x_n + 1}{x_n - 2\cos m} = x_1.
\end{cases}$$

**Lời giải.** Giả sử $x_1 > 2\cos m$. Nếu $x_2 < x_1$ thì từ phương trình đầu ta có

$$2x_1^2 - 4\cos m \cdot x_1 + 1 < x_1(x_1 - 2\cos m)$$

hay

$$x_1^2 - 2\cos m \cdot x_1 + 1 < 0$$

hay $(x_1 - \cos m)^2 < \cos^2 m - 1 \le 0$, điều này vô lý, vậy $x_2 \ge x_1$.

Chứng minh tương tự ta có

$$x_1 \le x_2 \le x_3 \le \dots \le x_n \le x_1.$$

Vậy $x_1 = x_2 = \dots = x_n = x$. Ta có phương trình

$$\frac{2x^2 - 4\cos m \cdot x + 1}{x - 2\cos m} = x \quad \text{hay} \quad x^2 - 2\cos m \cdot x + 1 = 0$$

hay $(x - \cos m)^2 = \cos^2 m - 1$.

Muốn có nghiệm thì $\cos^2 m = 1$ và $x = \cos m$, tức là

$$x_1 = x_2 = \dots = x_n = \cos m = -1$$

(nếu $\cos m = 1$ thì do điều giả sử ban đầu $1 = x_1 > 2\cos m = 2$, vô lý).

Giả sử $x_1 < 2\cos m$. Nếu $x_1 < x_2$ thì từ phương trình đầu ta có

$$2x_1^2 - 4\cos m \cdot x_1 + 1 < x_1(x_1 - 2\cos m)$$

hay $x_1^2 - 2\cos m \cdot x_1 + 1 < 0$, vô lý. Vậy $x_1 \ge x_2$.

Chứng minh tương tự ta có

$$x_1 \ge x_2 \ge \dots \ge x_n \ge x_1.$$

Vậy $x_1 = x_2 = \dots = x_n = x$. Giải phương trình $\dfrac{2x^2 - 4\cos m \cdot x + 1}{x - 2\cos m} = x$ đưa về $(x - \cos m)^2 = \cos^2 m - 1$.

Muốn có nghiệm thì $\cos^2 m = 1$ và $x = \cos m$, tức là $x_1 = x_2 = \dots = x_n = \cos m = 1$.

**Tóm lại:**
1. $m = (2k + 1)\pi$: hệ phương trình có nghiệm $x_1 = x_2 = \dots = x_n = \cos m = -1$.
2. $m = 2k\pi$: hệ phương trình có nghiệm $x_1 = x_2 = \dots = x_n = \cos m = 1$.
3. $m \ne k\pi$: hệ phương trình vô nghiệm.

### Bài 8/109

Trong mặt phẳng, hãy tìm các điểm $(x, y)$ mà các tọa độ $x$ và $y$ của chúng thỏa mãn phương trình

$$(x^2 - y^2 + 1)^2 + 4x^2 y^2 - x^2 - y^2 = 0$$

sao cho biểu thức $x^2 + y^2$ đạt giá trị lớn nhất và giá trị bé nhất.

**Lời giải.** Biểu diễn tọa độ của điểm $M$ trong tọa độ cực $\rho$ và $\varphi$ ta có

$$x = \rho\cos\varphi, \qquad y = \rho\sin\varphi, \qquad \rho_M = \sqrt{x^2 + y^2}.$$

Bài toán đưa về việc xác định vị trí của điểm $M$ sao cho $\rho_M^2$ lớn nhất và bé nhất.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/112/figures/fig-03-b8.svg' | relative_url }}" alt="Hình minh họa Bài 8/109: Biểu diễn điểm M trong hệ tọa độ cực (ρ, φ)">
  <figcaption>Minh họa tọa độ cực trong lời giải Bài 8/109</figcaption>
</figure>

Thay $x = \rho\cos\varphi$, $y = \rho\sin\varphi$ vào phương trình $(1)$ ta có:

$$(\rho^2 \cos 2\varphi + 1)^2 + 4\rho^4 \sin^2\varphi \cos^2\varphi - \rho^2 = 0$$

$$\Leftrightarrow \rho^4 + (2\cos 2\varphi - 1)\rho^2 + 1 = 0. \tag{*}$$

Để $(*)$ có nghiệm thì

$$\Delta = (2\cos 2\varphi - 1)^2 - 4 \ge 0 \Leftrightarrow (2\cos 2\varphi - 1)^2 \ge 4$$

$$\Leftrightarrow \begin{cases} 2\cos 2\varphi - 1 \ge 2 \quad \text{hoặc} \\ 2\cos 2\varphi - 1 \le -2 \end{cases} \Leftrightarrow \begin{cases} \cos 2\varphi \ge \dfrac{3}{2} \quad \text{hoặc} \\ -1 \le \cos 2\varphi \le -\dfrac{1}{2}. \end{cases}$$

Bất phương trình thứ nhất không có nghiệm. Vậy để $(*)$ có nghiệm thì

$$\frac{2\pi}{3} + 2k\pi \le 2\varphi \le \frac{4\pi}{3} + 2k\pi \Leftrightarrow \frac{\pi}{3} + k\pi \le \varphi \le \frac{2\pi}{3} + k\pi. \tag{**}$$

Với các giá trị của $\varphi$ thỏa mãn $(**)$ thì phương trình $(*)$ cho ta

$$\rho^2 = \frac{1 - 2\cos 2\varphi \pm \sqrt{(2\cos 2\varphi - 1)^2 - 4}}{2}. \tag{***}$$

Biến thiên của $\rho^2$ theo sự biến thiên của $\varphi$ xét trong khoảng $[\pi/3, 2\pi/3]$ cho trong bảng sau:

| $\varphi$ | $\pi/3$ | | $\pi/2$ | | $2\pi/3$ |
| :--- | :---: | :---: | :---: | :---: | :---: |
| $2\varphi$ | $2\pi/3$ | | $\pi$ | | $4\pi/3$ |
| $\cos 2\varphi$ | $-1/2$ | $\searrow$ | $-1$ | $\nearrow$ | $-1/2$ |
| $\rho^2$ | $\min$ | | $\max$ | | $\min$ |

Từ đó ta có:
- $\rho^2$ lớn nhất khi $\cos 2\varphi = -1$ và trước dấu căn trong $(***)$ lấy dấu cộng. Ta có $\rho_{\max}^2 = \dfrac{3 + \sqrt{5}}{2}$.
- $\rho^2$ bé nhất khi $\varphi = \pi/3$ hoặc $2\pi/3$. Khi đó $\rho_{\min}^2 = 1$.

Vậy các điểm $M$ trong mặt phẳng có $\rho_M^2$ lớn nhất là (trong tọa độ cực):

$$\left(\frac{1 + \sqrt{5}}{2},\ \frac{\pi}{2}\right), \qquad \left(\frac{1 + \sqrt{5}}{2},\ \frac{3\pi}{2}\right)$$

(do $\sqrt{(3 + \sqrt{5})/2} = (1 + \sqrt{5})/2$).

Các điểm $M$ trong mặt phẳng có $\rho_M^2$ bé nhất là:

$$\left(1, \frac{\pi}{3}\right), \quad \left(1, \frac{4\pi}{3}\right), \quad \left(1, \frac{2\pi}{3}\right), \quad \left(1, \frac{5\pi}{3}\right).$$

### Bài 9/109

Trong không gian cho một mặt cầu $S$ và các điểm $M_1, M_2, \dots, M_n$ cố định ($n$ là một số tự nhiên cho trước lớn hơn $1$). Ứng với mỗi điểm $M$ trong không gian ta dựng vectơ

$$\overrightarrow{MK} = \sum_{i=1}^n \overrightarrow{MM_i}.$$

Tìm quĩ tích của điểm $K$ khi $M$ chạy trên mặt cầu $S$.

**Lời giải.** Gọi $G$ là trọng tâm của hệ điểm $M_1, M_2, \dots, M_n$. Ta có

$$\overrightarrow{MG} = \frac{1}{n}\sum_{i=1}^n \overrightarrow{MM_i}.$$

Từ giả thiết ta có $\overrightarrow{MK} = n\overrightarrow{MG}$. Từ đó $\dfrac{\overrightarrow{MK}}{\overrightarrow{GM}} = -n$.

Ta có:

$$\frac{\overrightarrow{GK}}{\overrightarrow{GM}} = \frac{\overrightarrow{GM} + \overrightarrow{MK}}{\overrightarrow{GM}} = 1 + \frac{\overrightarrow{MK}}{\overrightarrow{GM}} = 1 - n.$$

Hệ thức $\dfrac{\overrightarrow{GK}}{\overrightarrow{GM}} = 1 - n$ chứng tỏ $K$ là ảnh của điểm $M$ trong phép vị tự tâm $G$ tỉ số $1 - n$. Vậy quĩ tích cần tìm là mặt cầu $S'$ ảnh của $S$ qua phép vị tự nói trên. Nếu gọi $O$ là tâm, $r$ là bán kính của $S$ thì tâm $O'$ và bán kính $r'$ của $S'$ được xác định bởi các hệ thức:

$$\overrightarrow{GO'} = (1 - n)\overrightarrow{GO}, \qquad r' = |1 - n|r.$$

*(Tòa soạn ghi nhận các bạn Vũ Tám — Hà Bắc, Ngô Duy Ninh — Qui Nhơn, Nguyễn Thanh Nhã — TP Hồ Chí Minh có lời giải tốt.)*

### Bài 10/109

Cho một tam giác đều $ABC$ nội tiếp trong một đường tròn $(c)$. Từ một điểm $M$ tùy ý trên đường tròn $(c)$ kẻ $MH, MI, MK$ vuông góc với $AB, BC, CA$ ($H, I, K$ theo thứ tự nằm trên $AB, BC, CA$). Tìm vị trí điểm $M$ trên đường tròn sao cho

$$d = MA + MI + MB + MK + MC + MH$$

có giá trị nhỏ nhất và lớn nhất.

**Lời giải** *(của Nguyễn Thanh Nhã — 11 C8 Lê Hồng Phong, TP Hồ Chí Minh; Ngô Duy Ninh — Qui Nhơn).* Ta có

$$d = d_1 + d_2$$

với $d_1 = MA + MB + MC$, $d_2 = MI + MK + MH$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/112/figures/fig-03-b10.svg' | relative_url }}" alt="Hình minh họa Bài 10/109: Tam giác đều ABC nội tiếp đường tròn (c) và các đường vuông góc MH, MI, MK">
  <figcaption>Minh họa lời giải Bài 10/109</figcaption>
</figure>

Xét điểm $M$ nằm trên cung nhỏ $BC$. Theo định lý Ptôlêmê cho tứ giác nội tiếp $ABMC$ ta dễ dàng chứng minh $MA = MB + MC$, do đó:

$$d_1 = 2MA. \tag{1}$$

Mặt khác, gọi $a$ là cạnh tam giác đều $ABC$ thì

$$\begin{aligned}
a d_2 &= a MI + a MK + a MH \\
&= 2(\operatorname{dt} MBC + \operatorname{dt} MCA + \operatorname{dt} MAB) \\
&= 2(\operatorname{dt} ABC + 2\operatorname{dt} MBC).
\end{aligned}$$

Do đó

$$d_2 = \frac{2\operatorname{dt} ABC}{a} + \frac{4\operatorname{dt} MBC}{a}. \tag{2}$$

Từ $(1)$ và $(2)$ suy ra $d_1$ và $d_2$ cùng nhỏ nhất khi và chỉ khi $M$ trùng với $B$ hoặc $C$, đồng thời cùng lớn nhất khi và chỉ khi $M$ là điểm giữa của cung $BC$.

Vậy $d$ nhỏ nhất khi và chỉ khi $M$ trùng với một trong các đỉnh của tam giác $ABC$, và $d$ lớn nhất khi và chỉ khi $M$ là điểm giữa của các cung nhỏ $BC, CA, AB$.
