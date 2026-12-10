---
layout: thtt_article
title: "Giải các bài toán số 147 (Bài 1/147 – Bài 12/147)"
slug: "03-giai-bai-ky-truoc-147"
section: "Giải bài kỳ trước"
issue: 150
month: "7–8"
year: 1986
magazine_pages: "5–9"
lang: vi
permalink: /thtt/150/03-giai-bai-ky-truoc-147/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/150/photos/giai-bai-ky-truoc.webp' | relative_url }}" alt="Minh họa tiêu đề chuyên mục Giải bài kỳ trước">
  <figcaption>Tiêu đề chuyên mục Giải bài kỳ trước (THTT Số 150, tr. 5)</figcaption>
</figure>

## Bài 1/147

**Đề bài.** Với một số thực $x$ ta ký hiệu $[x]$ là số nguyên lớn nhất không vượt quá $x$. Hãy tìm chữ số tận cùng (hàng đơn vị) của số $\left[(\sqrt{3} + \sqrt{2})^{1986}\right]$.

*Bài giải (Nguyễn Lê Dũng 8CT, PTCS Trần Quốc Toản Nha Trang và Phạm Quỳnh Thư 11CT, PTTH Lê Quí Đôn Nha Trang, Lê Hữu Hùng 11B, PTTH Lam Sơn Thanh Hóa, Đàm Xuân Sơn 11BCT Vĩnh Phú).*

$$(\sqrt{3} + \sqrt{2})^{1986} = (5 + 2\sqrt{6})^{993}.$$

Xét $a = 5 + 2\sqrt{6}$ và $b = 5 - 2\sqrt{6}$. Đó là hai nghiệm của phương trình

$$x^2 - 10x + 1 = 0,$$

tức là $a^2 - 10a + 1 = 0$ và $b^2 - 10b + 1 = 0$.

Từ đó, với mọi số tự nhiên $n$ ta đều có

$$\begin{aligned}
a^{n+2} - 10a^{n+1} + a^n &= 0, \\
b^{n+2} - 10b^{n+1} + b^n &= 0.
\end{aligned}$$

Ký hiệu $s_n = a^n + b^n$ ta có

$$s_{n+2} - 10s_{n+1} + s_n = 0.$$

Do vậy $s_{n+2} + s_n$ chia hết cho $10$ và $s_{n+4} - s_n = (s_{n+4} + s_{n+2}) - (s_{n+2} + s_n)$ chia hết cho $10$. Do $s_1 = 10$ vậy $s_1, s_5, s_9, \dots, s_{993}$ đều chia hết cho $10$.

Nhưng do $0 < 5 - 2\sqrt{6} < 1$ nên $0 < (5 - 2\sqrt{6})^{993} < 1$, vậy $\left[(5 + 2\sqrt{6})^{993}\right] = s_{993} - 1$ phải là số chia cho $10$ dư $9$, tức là chữ số hàng đơn vị của nó là $9$.

*Nhận xét.* Bài này có thể giải bằng cách khai triển nhị thức Niutơn cho $(5 + 2\sqrt{6})^{993}$ và $(5 - 2\sqrt{6})^{993}$ như hầu hết các bạn khác đã làm.

*N.Q.T*

## Bài 2/147

**Đề bài.** Ký hiệu $(a, b, \dots, e)$ và $[a, b, \dots, e]$ là ƯSCLN và BSCNN của các số. Hãy chứng minh rằng nếu $a, b, c$ là các số tự nhiên thì

$$\frac{[a, b, c]^2}{[a, b] \cdot [b, c] \cdot [c, a]} = \frac{(a, b, c)^2}{(a, b) \cdot (b, c) \cdot (c, a)}.$$

*Lời giải.* Phân tích ra thừa số nguyên tố

$$a = p_1^{a_1} p_2^{a_2} \dots p_n^{a_n}, \qquad b = p_1^{b_1} p_2^{b_2} \dots p_n^{b_n}, \qquad c = p_1^{c_1} p_2^{c_2} \dots p_n^{c_n}$$

với $a_i, b_i, c_i$ nguyên và không âm.

Khi đó ta có

$$\begin{aligned}
[a, b] &= p_1^{\max\{a_1, b_1\}} \dots p_n^{\max\{a_n, b_n\}}, \\
(a, b) &= p_1^{\min\{a_1, b_1\}} \dots p_n^{\min\{a_n, b_n\}},
\end{aligned}$$

v.v... và

$$\begin{aligned}
[a, b, c] &= p_1^{\max\{a_1, b_1, c_1\}} \dots p_n^{\max\{a_n, b_n, c_n\}}, \\
(a, b, c) &= p_1^{\min\{a_1, b_1, c_1\}} \dots p_n^{\min\{a_n, b_n, c_n\}}.
\end{aligned}$$

Do đó ta chỉ cần chứng minh với mỗi $i$, số mũ của $p_i$ ở hai vế bằng nhau hay là

$$\begin{aligned}
&2\max\{a_i, b_i, c_i\} - \max\{a_i, b_i\} - \max\{b_i, c_i\} - \max\{c_i, a_i\} \\
&= 2\min\{a_i, b_i, c_i\} - \min\{a_i, b_i\} - \min\{b_i, c_i\} - \min\{c_i, a_i\}.
\end{aligned}$$

Do vai trò của $a_i, b_i, c_i$ đối xứng nên ta có thể giả thiết $a_i \ge b_i \ge c_i$. Khi đó đẳng thức trở thành hiển nhiên:

$$2a_i - a_i - b_i - a_i = 2c_i - b_i - c_i - c_i.$$

*Nhận xét.* Phần lớn các bạn gửi bài đến đều có lời giải đúng. Riêng bạn Mai Phước Tuấn áp dụng bừa đẳng thức đối với BCNN và ƯCLN của hai số cho ba số.

*Đ.B.K*

## Bài 3/147

**Đề bài.** Hãy xác định $a$ để bất phương trình sau đây có nghiệm duy nhất:

$$\log_a 11 + \log_{\frac{1}{2}} \sqrt{ax^2 - 2x + 3} \cdot \log_a \left(\sqrt{ax^2 - 2x + 1} + 1\right) \le 0.$$

*Lời giải (của các bạn Đoàn Anh Trung (Nghệ Tĩnh); Đinh Văn Hùng (Quảng Nam – Đà Nẵng)).*

Điều kiện: $a > 0$, $a \neq 1$; $ax^2 - 2x + 1 \ge 0$.

Với điều kiện đó, đặt $\sqrt{ax^2 - 2x + 1} = t$, $t \ge 0$ ta có thể viết bất phương trình đã cho dưới dạng sau:

$$\log_a 2 \cdot \log_2 11 \le \log_a(t + 1) \cdot \log_2\sqrt{t^2 + 2}. \qquad (1)$$

1) Nếu $a > 1$ thì $f(t) = \log_a(t + 1) \cdot \log_2\sqrt{t^2 + 2}$ là hàm đồng biến khi $t \ge 0$ và $f(3) = \log_a 4 \cdot \log_2\sqrt{11} = \log_a 2 \cdot \log_2 11$.

Do vậy $(1) \iff t \ge 3$ hay $ax^2 - 2x + 1 \ge 9$. Bất phương trình này không thể có nghiệm duy nhất.

2) Xét $0 < a < 1$. Khi đó $f(t)$ là hàm nghịch biến khi $t \ge 0$. Do vậy $(1) \iff t \le 3$ hay

$$\begin{cases} ax^2 - 2x + 1 \ge 0 \\ ax^2 - 2x + 1 \le 9 \end{cases} \iff \begin{cases} ax^2 - 2x + 1 \ge 0 \\ ax^2 - 2x - 8 \le 0. \end{cases} \qquad (3)$$

Cần xác định $a$ ($0 < a < 1$) để $(3)$ có nghiệm duy nhất.

Nhận xét rằng với mọi $a$ ($0 < a < 1$) hệ $(3)$ đều có $x = 0$ và $x = 1/2$ thỏa mãn. Suy ra $(3)$ không thể có nghiệm duy nhất.

*Kết luận:* Không tồn tại $a$ để bất phương trình có nghiệm duy nhất.

*N.V.M*

## Bài 4/147

**Đề bài.** Tìm tất cả các hàm số xác định trong $[0, \infty)$ thỏa mãn điều kiện:

$$\begin{aligned}
f(x + y) &= f(x) \cdot f(y) \quad \forall x, y \ge 0, \\
f(0) &= 1, \quad f(1986) = 0.
\end{aligned}$$

*Lời giải (của các bạn: Bùi Vân Anh, Phương Thảo (Hà Nội), Đoàn Anh Trung, Võ Nguyễn Đình Nguyên và nhiều bạn khác).*

Khi $x \ge 1986$ thì

$$f(x) = f[1986 + (x - 1986)] = f(1986) \cdot f(x - 1986) = 0.$$

Khi $0 < x < 1986$, ta có:

$$0 = f(1986) = f(1986/2 + 1986/2) = f(1986/2) \cdot f(1986/2).$$

Vậy $f(1986/2) = 0$, do vậy, theo chứng minh trên, thì $f(x) = 0$ $\forall x \ge 1986/2$. Tiếp tục quá trình như vậy ta suy ra $f(x) = 0$ $\forall x > 0$.

Do vậy:

$$f(x) = \begin{cases} 1 & \text{khi } x = 0, \\ 0 & \text{khi } x > 0. \end{cases}$$

*N.V.M*

## Bài 5/147

**Đề bài.** Tìm các số thực $\alpha_1, \alpha_2, \dots, \alpha_{1986}$ thỏa mãn điều kiện $\dfrac{\pi}{6} \le \alpha_1, \alpha_2, \dots, \alpha_{1986} \le \dfrac{\pi}{2}$ sao cho biểu thức:

$$y = (\sin\alpha_1 + \sin\alpha_2 + \dots + \sin\alpha_{1986})\left(\frac{1}{\sin\alpha_1} + \frac{1}{\sin\alpha_2} + \dots + \frac{1}{\sin\alpha_{1986}}\right)$$

đạt giá trị lớn nhất.

*Lời giải.* Từ giả thiết $\dfrac{\pi}{6} \le \alpha_i \le \dfrac{\pi}{2}$, $i = \overline{1, 1986}$ ta có $\dfrac{1}{2} \le \sin\alpha_i \le 1$ với $i = 1, 2, \dots, 1986$. Ta có

$$\left(\sin\alpha_i - \frac{1}{2}\right)(\sin\alpha_i - 1) \le 0 \iff \sin^2\alpha_i - \frac{3}{2}\sin\alpha_i + \frac{1}{2} \le 0 \iff \sin\alpha_i + \frac{1}{2\sin\alpha_i} \le \frac{3}{2}$$

với mọi $i$, nên:

$$\sum_{i=1}^{1986} \sin\alpha_i + \frac{1}{2}\sum_{i=1}^{1986} \frac{1}{\sin\alpha_i} \le 1986 \cdot \frac{3}{2}. \qquad (1)$$

Lại theo bất đẳng thức Côsi cho $2$ số ta có:

$$\sum_{i=1}^{1986} \sin\alpha_i + \frac{1}{2}\sum_{i=1}^{1986} \frac{1}{\sin\alpha_i} \ge 2\sqrt{\frac{1}{2}\sum_{i=1}^{1986} \sin\alpha_i \cdot \sum_{i=1}^{1986} \frac{1}{\sin\alpha_i}}. \qquad (2)$$

Từ $(1)$ và $(2)$ có:

$$\sum_{i=1}^{1986} \sin\alpha_i \cdot \sum_{i=1}^{1986} \frac{1}{\sin\alpha_i} \le \frac{9}{8} \cdot 1986^2.$$

Dấu bằng xảy ra khi $(1)$ và $(2)$ xảy ra dấu bằng tức là $\sin\alpha_i$ bằng $\dfrac{1}{2}$ hoặc bằng $1$ và

$$\sum_{i=1}^{1986} \sin\alpha_i = \frac{1}{2}\sum_{i=1}^{1986} \frac{1}{\sin\alpha_i}.$$

Gọi số các $\sin\alpha_i$ bằng $\dfrac{1}{2}$ là $p$, số các $\sin\alpha_i$ bằng $1$ là $q$ ta có

$$\begin{cases} p + q = 1986 \\ \dfrac{p}{2} + q = \dfrac{2p + q}{2} \end{cases} \iff p = q = 993.$$

Vậy giá trị lớn nhất của $y$ là $\dfrac{9}{8} \cdot 1986^2$ đạt được khi $993$ số $\alpha_i$ bằng $\dfrac{\pi}{6}$ và $993$ số $\alpha_i$ bằng $\dfrac{\pi}{2}$.

*Nhận xét.* Có nhiều bạn giải sai bài toán này do chưa nắm chắc hệ quả bất đẳng thức Côsi. Các bạn có lời giải tốt bài toán này là: *Đỗ Ngọc Minh Châu* (11A, PTTH Pleiku I, Gia Lai Kontum), *Phạm Quỳnh Thư*, *Châu Minh Trí* (11CT, Lê Quí Đôn, Nha Trang, Phú Khánh), *Lê Hữu Hùng* (11B$_1$, Lam Sơn, Thanh Hóa).

*T.V.T*

## Bài 6/147

**Đề bài.** Chứng minh rằng

$$(\operatorname{cotg} x)^{\cos 2x} \ge \frac{1}{\sin 2x} \qquad \text{với } 0 < x < \frac{\pi}{2}.$$

*Lời giải.* Ta có:

$$\begin{aligned}
(\operatorname{tg} x)^{\cos 2x} \cdot \frac{1}{\sin 2x} &= \left(\frac{\sin x}{\cos x}\right)^{\cos 2x} \cdot \frac{1}{2\sin x \cos x} \\
&= \frac{1}{2(\cos x)^{\cos 2x + 1}(\sin x)^{1 - \cos 2x}} = \frac{1}{2(\cos x)^{2\cos^2 x}(\sin x)^{2\sin^2 x}}
\end{aligned}$$

và $\operatorname{tg} x > 0$ khi $0 < x < \dfrac{\pi}{2}$ nên bất đẳng thức cần chứng minh tương đương với bất đẳng thức:

$$2 \ge \left(\frac{1}{\cos^2 x}\right)^{\cos^2 x} \cdot \left(\frac{1}{\sin^2 x}\right)^{\sin^2 x}. \qquad (1)$$

Áp dụng bất đẳng thức Côsi tổng quát ta có

$$\left(\frac{1}{\cos^2 x}\right)^{\cos^2 x} \left(\frac{1}{\sin^2 x}\right)^{\sin^2 x} \le \frac{\cos^2 x}{\cos^2 x} + \frac{\sin^2 x}{\sin^2 x} = 2.$$

Dấu bằng xảy ra khi $\cos^2 x = \sin^2 x \iff \sin x = \cos x$ (chú ý $\sin x, \cos x > 0$ khi $0 < x < \dfrac{\pi}{2}$) $\iff x = \dfrac{\pi}{4}$. Vậy $(1)$ được chứng minh tức là bất đẳng thức của đề bài cũng được chứng minh.

*Nhận xét.* Đa số các bạn dùng phương pháp đạo hàm để giải bài toán này và có lời giải dài. Các bạn có lời giải tốt hơn cả là: *Mai Phước Tuấn*, *Võ Nguyễn Đình Nguyên* (Phan Chu Trinh, Quảng Nam – Đà Nẵng), *Lê Đình Thông* (10CT, Quốc học Huế, BTT), *Chu An Khoa* (11C, Trần Phú, Hà Nội) và *Võ Tấn Phát* (11 Trưng Vương, Quy Nhơn).

*T.V.T*

## Bài 7/147

**Đề bài.** Cho lục giác đều cạnh bằng $1$, trên các cạnh lấy $2n$ điểm $A_i, B_i$; $i = \overline{1, n}$. Chứng minh rằng nếu đường thẳng bất kỳ qua tâm lục giác đều cắt không quá $10$ đoạn $A_i B_i$ thì $\displaystyle\sum_{i=1}^n A_i B_i \le 30$. Khi nào xảy ra dấu bằng?

*Lời giải (Lê Đình Thông 10CT, Quốc học Huế và Châu Minh Trí 11CT PTTH Lê Quí Đôn, Nha Trang).*

Chúng ta sẽ xét bài toán tổng quát hơn: đa giác đều $2m$ cạnh thay cho lục giác đều và $k$ đoạn thay cho $10$ đoạn và chứng minh

$$\sum_{i=1}^n A_i B_i \le k \cdot m.$$

Do số cạnh chẵn nên tâm của đa giác là tâm đối xứng của nó. Xét thêm các điểm $A_i', B_i'$ là các điểm đối xứng với $A_i, B_i$ qua tâm.

Ký hiệu $\overline{MN}$ (với $M, N$ trên chu vi đa giác) là đường gấp khúc ngắn trên chu vi đa giác nối $M$ và $N$. Khi đó $MN \le \overline{MN}$. Chú ý rằng mỗi đường thẳng qua tâm sẽ cắt $A_i B_i$ khi và chỉ khi cắt $\overline{A_i B_i}$ và khi và chỉ khi cắt $\overline{A_i' B_i'}$. Bởi vậy mỗi điểm trên chu vi đa giác không thể thuộc quá $k$ đoạn $\overline{A_i B_i}$ hoặc $\overline{A_i' B_i'}$. Do đó tổng độ dài tất cả các đường gấp khúc $\overline{A_i B_i}$ và $\overline{A_i' B_i'}$ không lớn hơn $k$ chu vi đa giác. Do $A_i B_i \le \overline{A_i B_i} = \overline{A_i' B_i'}$ nên

$$\sum_{i=1}^n A_i B_i \le \frac{1}{2}\sum_{i=1}^n \left(\overline{A_i B_i} + \overline{A_i' B_i'}\right) \le \frac{1}{2} \cdot k \cdot 2m = k \cdot m.$$

Và muốn có dấu bằng thì ta phải có $A_i B_i = \overline{A_i B_i}$ (với mọi $i$) và mọi điểm trên chu vi đa giác đều thuộc đúng $k$ đoạn $A_i B_i$. Điều đó có nghĩa là $2n$ đoạn $A_i B_i$ và $A_i' B_i'$ phải:

a) mỗi đoạn nằm trên một cạnh;

b) đoạn này nối tiếp đoạn kia, xuất phát từ $1$ điểm đặt nối tiếp nhau lại phải trở về điểm xuất phát sau khi «đi» vòng hết $k$ chu vi đa giác;

c) mỗi đoạn có đoạn đối xứng của nó qua tâm. Chú ý rằng như vậy mỗi đỉnh phải trùng với $2k$ điểm trong số $4n$ điểm $A_i, B_i, A_i', B_i'$. Do đó ta phải có $4n \ge 2m \cdot 2k$.

*N.Q.T*

## Bài 8/147

**Đề bài.** Trong mặt phẳng cho một đường tròn $(v)$ và một đường thẳng $\Delta$ không cắt $(v)$. Hai điểm $M$ và $N$ chuyển động trên $\Delta$ sao cho đường tròn đường kính $MN$ bao giờ cũng tiếp xúc ngoài với đường tròn $(v)$ đã cho. Chứng minh rằng trong mặt phẳng tồn tại một điểm $P$ luôn luôn nhìn các đoạn $MN$ dưới một góc không đổi $\alpha$. Xác định độ lớn của $\widehat{MPN} = \alpha$ theo bán kính $R$ của $(v)$ và khoảng cách $d = CO$ từ tâm $C$ của $(v)$ đến $\Delta$.

*Lời giải (Theo Võ Nguyễn Đình Nguyên, 11CT, Phan Châu Trinh, Đà Nẵng).*

Vì tính đối xứng nên nếu tồn tại điểm $P$ thỏa mãn các điều kiện của đầu bài thì $P$ phải nằm trên đường thẳng $CO$ trục đối xứng chung của đường tròn $(v)$ và đường thẳng $\Delta$; và sẽ có $2$ điểm $P$ như vậy, đối xứng với nhau qua $\Delta$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/150/figures/fig-03-bai8-h1.svg' | relative_url }}" alt="Hình minh họa Bài 8/147: Đường tròn (v) tâm C tiếp xúc ngoài với đường tròn đường kính MN">
  <figcaption>Hình minh họa Bài 8/147</figcaption>
</figure>

Lấy một điểm $P$ bất kỳ trên nửa đường thẳng $OC$ và đặt $OP = x$. Gọi $D$ là điểm giữa của $MN$. Ta có:

$$PM \cdot PN \sin\alpha = x \cdot MN \implies PM \cdot PN = \frac{x \cdot MN}{\sin\alpha}. \qquad (1)$$

Trong $\triangle PMN$ ta có:

$$\begin{aligned}
4PD^2 &= 2(PM^2 + PN^2) - MN^2 = 2(MN^2 + 2PM \cdot PN \cos\alpha) - MN^2 \\
&= MN^2 + 4PM \cdot PN \cos\alpha \implies PM \cdot PN = \frac{4PD^2 - MN^2}{4\cos\alpha}. \qquad (2)
\end{aligned}$$

Từ $(1)$ và $(2)$ suy ra:

$$4\operatorname{cotg}\alpha = \frac{4PD^2 - MN^2}{x \cdot MN}. \qquad (3)$$

Lần lượt xét các tam giác vuông $POD$ và $COD$ ta được:

$$4PD^2 = 4(OD^2 + x^2) = 4x^2 + 4(CD^2 - d^2).$$

Do $2CD = MN + 2R$ nên $4CD^2 = MN^2 + 4R^2 + 4MN \cdot R$. Vì vậy:

$$\begin{aligned}
4PD^2 &= 4x^2 + 4MN \cdot R + 4(R^2 - d^2) + MN^2 \\
\implies 4PD^2 - MN^2 &= 4MN \cdot R + 4x^2 + 4(R^2 - d^2). \qquad (4)
\end{aligned}$$

Từ $(3)$ và $(4)$ ta thấy nếu chọn $x = \sqrt{d^2 - R^2}$ thì sẽ có

$$\operatorname{cotg}\alpha = \frac{R}{\sqrt{d^2 - R^2}} = \text{const}.$$

Từ các lập luận trên suy ra điểm $P$ nằm trên $OC$ và cách $O$ một khoảng $PO = \sqrt{d^2 - R^2}$ thỏa mãn tất cả các điều kiện của đề bài, và khi đó $\widehat{MPN} = \alpha = \operatorname{arctg}\dfrac{\sqrt{d^2 - R^2}}{R}$. Điểm $P'$ đối xứng với $P$ qua $\Delta$ cũng có tính chất tương tự như điểm $P$.

*Nhận xét.* Trong tất cả các bạn gửi lời giải tới tòa soạn, chỉ có bạn *Võ Nguyễn Đình Nguyên* có lời giải đúng.

*N.K.M*

## Bài 9/147

**Đề bài.** Cho tứ diện $ABCD$ có $AB = c$, $BC = a$, $CA = b$ cố định, còn đỉnh $D$ chuyển động sao cho khoảng cách từ $D$ đến đáy $(ABC)$ luôn luôn bằng $h$ không đổi. Tìm vị trí đỉnh $D$ để diện tích toàn phần tứ diện $ABCD$ là nhỏ nhất.

*Lời giải.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/150/figures/fig-03-bai9-h2.svg' | relative_url }}" alt="Hình minh họa Bài 9/147: Tứ diện ABCD với đường cao DH và các đường vuông góc hạ từ H xuống ba cạnh đáy">
  <figcaption>Hình minh họa Bài 9/147</figcaption>
</figure>

Hạ $DH \perp (ABC)$, $HA_1 \perp BC$, $HB_1 \perp CA$ và $HC_1 \perp AB$. Khi đó ta cũng có $DA_1 \perp BC$, $DB_1 \perp CA$ và $DC_1 \perp AB$.

Đặt $HA_1 = |x|$, $HB_1 = |y|$ và $HC_1 = |z|$.

Ta qui ước $x > 0$ khi $A$ và $H$ nằm cùng phía đối với đường thẳng $BC$; $x < 0$ trong trường hợp ngược lại; $x = 0$ khi $H$ nằm trên $BC$. Qui ước tương tự đối với $y$ và $z$. Khi đó ta sẽ có:

$$ax + by + cz = 2S_{ABC}.$$

Từ điều kiện đề bài suy ra diện tích toàn phần tứ diện $ABCD$ nhỏ nhất khi và chỉ khi diện tích xung quanh (ký hiệu là $S_{\text{xq}}$) của tứ diện đó nhỏ nhất. Ta có:

$$2S_{\text{xq}} = a\sqrt{x^2 + h^2} + b\sqrt{y^2 + h^2} + c\sqrt{z^2 + h^2}.$$

Suy ra

$$\begin{aligned}
4S_{\text{xq}}^2 &= a^2(x^2 + h^2) + b^2(y^2 + h^2) + c^2(z^2 + h^2) \\
&\quad + 2ab\sqrt{(x^2 + h^2)(y^2 + h^2)} + 2ac\sqrt{(x^2 + h^2)(z^2 + h^2)} \\
&\quad + 2bc\sqrt{(y^2 + h^2)(z^2 + h^2)}. \qquad (1)
\end{aligned}$$

Áp dụng bất đẳng thức Bunhiacốpxki cho các bộ số $(x, y, h, h)$; $(x, z, h, h)$; và $(y, z, h, h)$ từ $(1)$ ta được:

$$\begin{aligned}
4S_{\text{xq}}^2 &\ge a^2(x^2 + h^2) + b^2(y^2 + h^2) + c^2(z^2 + h^2) \\
&\quad + 2ab(xy + h^2) + 2ac(xz + h^2) + 2bc(yz + h^2). \qquad (2)
\end{aligned}$$

Dấu «$=$» xảy ra khi và chỉ khi $x/h = y/h = z/h$ hay $x = y = z$. Sau khi khai triển và rút gọn vế phải của $(2)$ ta có:

$$\begin{aligned}
(2) &\iff 4S_{\text{xq}}^2 \ge (a + b + c)^2 h^2 + (ax + by + cz)^2 \\
&\iff 4S_{\text{xq}}^2 \ge (a + b + c)^2 h^2 + 4S_{ABC}^2 \\
&\iff S_{\text{xq}} \ge \sqrt{\frac{(a + b + c)^2 h^2}{4} + S_{ABC}^2} = \text{const}.
\end{aligned}$$

Từ đó suy ra $S_{\text{xq}}$ nhận giá trị nhỏ nhất khi và chỉ khi $x = y = z$. Vậy diện tích toàn phần tứ diện $ABCD$ nhỏ nhất khi và chỉ khi $x = y = z$ tức khi và chỉ khi hình chiếu của $D$ xuống mặt phẳng $(ABC)$ trùng với tâm đường tròn nội tiếp $\triangle ABC$.

*Nhận xét.* Đa số các bạn có lời giải không hoàn hảo do bỏ qua trường hợp $H$ nằm ngoài tam giác $ABC$. Các bạn *Đoàn Anh Trung*, và *Châu Minh Trí* có lời giải đúng nhưng dài. Bạn *Lê Hữu Hùng* dùng phương pháp tọa độ để giải cũng cho lời giải đúng.

*N.K.M*

## Bài 10/147

**Đề bài.** Cho tứ diện $ABCD$ có các cạnh là $a_1, a_2, a_3, a_4, a_5, a_6$. Gọi $m, n, p, q$ là độ dài các đoạn thẳng nối các đỉnh của tứ diện với trọng tâm mặt đối diện với đỉnh ấy. Chứng minh hệ thức:

$$m^2 + n^2 + p^2 + q^2 = \frac{4}{9}\sum_{i=1}^6 a_i^2.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/150/figures/fig-03-bai10-h3.svg' | relative_url }}" alt="Hình minh họa Bài 10/147: Tứ diện ABCD với trọng tâm A1 của mặt BCD, trung điểm M của CD và trung điểm K của BA1">
  <figcaption>Hình minh họa Bài 10/147</figcaption>
</figure>

*Lời giải.* Gọi $A_1, B_1, C_1, D_1$ là trọng tâm của các mặt đối diện các đỉnh $A, B, C, D$. Gọi $M$ và $K$ lần lượt là điểm giữa của $CD$ và $BA_1$.

Xét lần lượt các $\triangle AKM$ và $\triangle AA_1B$ ta được:

$$\begin{aligned}
2AA_1^2 &= AM^2 + AK^2 - \frac{KM^2}{2} \\
&= AM^2 + \frac{1}{2}\left(AB^2 + AA_1^2 - \frac{BA_1^2}{2}\right) - \frac{KM^2}{2} \\
\implies 6AA_1^2 &= 4AM^2 + 2AB^2 - BA_1^2 - 2KM^2 \\
&= 4AM^2 + 2AB^2 - \left(\frac{2}{3}BM\right)^2 - 2\left(\frac{2}{3}BM\right)^2 \\
&= 4AM^2 + 2AB^2 - \frac{4}{3}BM^2. \qquad (1)
\end{aligned}$$

Lần lượt xét các $\triangle ACD$ và $\triangle BCD$ ta có:

$$\begin{aligned}
AM^2 &= \frac{1}{2}\left(AC^2 + AD^2 - \frac{CD^2}{2}\right), \qquad (2) \\
BM^2 &= \frac{1}{2}\left(BC^2 + BD^2 - \frac{CD^2}{2}\right). \qquad (3)
\end{aligned}$$

Thay $(2)$ và $(3)$ vào $(1)$ ta được:

$$\begin{aligned}
6AA_1^2 &= 2\left(AC^2 + AD^2 - \frac{CD^2}{2}\right) + 2AB^2 - \frac{2}{3}\left(BC^2 + BD^2 - \frac{CD^2}{2}\right) \\
\implies 3AA_1^2 &= AB^2 + AC^2 + AD^2 - \frac{1}{3}(BC^2 + BD^2 + CD^2). \qquad (4)
\end{aligned}$$

Tương tự ta có:

$$\begin{aligned}
3BB_1^2 &= BA^2 + BC^2 + BD^2 - \frac{1}{3}(AC^2 + CD^2 + DA^2), \qquad (5) \\
3CC_1^2 &= CA^2 + CB^2 + CD^2 - \frac{1}{3}(AB^2 + BD^2 + DA^2), \qquad (6) \\
3DD_1^2 &= DA^2 + DB^2 + DC^2 - \frac{1}{3}(AB^2 + BC^2 + CA^2). \qquad (7)
\end{aligned}$$

Cộng vế với vế các đẳng thức $(4), (5), (6), (7)$ ta được:

$$AA_1^2 + BB_1^2 + CC_1^2 + DD_1^2 = \frac{4}{9}\left(AB^2 + AC^2 + AD^2 + BC^2 + CD^2 + DB^2\right)$$

hay

$$m^2 + n^2 + p^2 + q^2 = \frac{4}{9}\sum_{i=1}^6 a_i^2 \quad (\text{đpcm}).$$

*Nhận xét.* Các bạn *Phạm Quỳnh Thư*, *Võ Tấn Phát*, *Châu Minh Trí*, *Võ Đức Dũng*, *Đào Xuân Sơn* dùng phương pháp véctơ để giải cũng cho lời giải ngắn gọn và chính xác.

*N.K.M*

## Bài 11/147

**Đề bài.** Cô giáo ghi lên bảng $100$ số tự nhiên đầu tiên, rồi gọi một học sinh lên xóa $2$ số bất kỳ và ghi lên bảng số bằng hiệu bình phương hai số vừa xóa. Sau đó, một bạn khác lại xóa đi $2$ số bất kỳ (có thể có số vừa viết) và lại viết lên bảng hiệu bình phương hai số vừa xóa. Hỏi cứ như vậy có lúc nào trên bảng gồm toàn số $0$ không?

*Lời giải (Theo bạn Nguyễn Thị Nguyệt lớp 8T trường PTCS Hoằng Phúc, Hoằng Hóa, Thanh Hóa).*

Nhận xét rằng bình phương của một số nguyên chia cho $3$ hoặc dư $1$ hoặc dư $0$ (dư $1$ khi số đó $\not\vdots 3$, dư $0$ khi số đó $\vdots 3$). Từ đó suy ra hiệu bình phương $2$ số nguyên không chia hết cho $3$ khi và chỉ khi một trong $2$ số đó không chia hết cho $3$. Vì vậy sau mỗi lần xóa $2$ số và thay vào đó hiệu bình phương của chúng, số các số không chia hết cho $3$ hoặc không thay đổi hoặc giảm đi $2$. Mà trong $100$ số tự nhiên đầu tiên có $100 - 33 = 67$ số không chia hết cho $3$. Do đó trên bảng luôn luôn có một số lẻ các số không chia hết cho $3$. Vậy không thể có lúc nào trên bảng gồm toàn số $0$.

*Nhận xét.* Các bạn *Lâm Hồng Thanh*, *Nguyễn Quang Minh*, *Phan Hồng Việt*, *Ngô Đức Chiến*, *Chu Xuân Vinh* (lớp 7A trường PTCS Hồng Bàng, Hải Phòng) cũng có lời giải tốt.

*Đ.B.K*

## Bài 12/147

**Đề bài.** Cho $\triangle ABC$ có $\widehat{B} = 12^\circ$ và $\widehat{C} = 132^\circ$. So sánh độ dài phân giác ngoài các góc $B$ và $C$.

*Lời giải.* Ta có

$$\widehat{BAC} = 36^\circ, \qquad \widehat{ACN} = 24^\circ, \qquad \widehat{ANC} = 36^\circ - 24^\circ = 12^\circ.$$

Suy ra $\triangle BCN$ cân đỉnh $C \implies BC = CN$.

Mặt khác $\widehat{CBM} = 84^\circ$ và $\widehat{BCM} = 180^\circ - 132^\circ = 48^\circ \implies \widehat{BMC} = 180^\circ - 84^\circ - 48^\circ = 48^\circ$.

Suy ra $\triangle BMC$ cân đỉnh $B \implies BC = BM$.

Vậy $BM = CN$ (đpcm).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/150/figures/fig-03-bai12-h4.svg' | relative_url }}" alt="Hình minh họa Bài 12/147: Tam giác ABC có góc B bằng 12 độ, góc C bằng 132 độ và hai phân giác ngoài BM, CN">
  <figcaption>Hình minh họa Bài 12/147</figcaption>
</figure>

*Nhận xét.* Nói chung các bạn gửi bài đến đều giải đúng. Rất hoan nghênh các bạn ở PTCS đã kịp thời hưởng ứng mục đề ra này.

*Đ.K*
