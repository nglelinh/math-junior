---
layout: thtt_article
title: "Giải bài kỳ trước (Bài 1/138 – Bài 10/138)"
slug: "04-giai-bai-ky-truoc-138"
section: "Giải bài kỳ trước"
issue: 141
month: "1–2"
year: 1985
magazine_pages: "5–9"
lang: vi
permalink: /thtt/141/04-giai-bai-ky-truoc-138/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/141/photos/giai-bai-ky-truoc.webp' | relative_url }}" alt="Minh họa tiêu đề chuyên mục Giải bài kỳ trước">
</figure>

## Bài 1/138

*Chứng minh rằng với mọi số tự nhiên $n$ ta luôn có $9^A \times 661^{2A} + 1983^A + 1$ chia hết cho $(3^2 \cdot 661^2 + 2^6 \cdot 31)$. Ở đó:*

$$A = \underbrace{19^{5^{19^{5^{\dots^{19^5}}}}}}_{n\text{ số}}.$$

**Lời giải** *(của Lâm Tùng Giang, 11CT Phan Châu Trinh, Đà Nẵng và nhiều bạn khác)*:

Để ý rằng $3 \cdot 661 = 1983$ và $2^6 \cdot 31 = 1984 = 1983 + 1$, do đó bài toán tương đương với việc chứng minh:

$$1983^{2A} + 1983^A + 1 \mathrel{\vdots} 1983^2 + 1983 + 1.$$

Với $A = 19^{5^{\dots^{19^5}}}$, ta có $19 \equiv 1 \pmod 3$, nên $A$ có dạng $A = 3k + 1$ ($k$ nguyên).

Đặt $B = 1983^2 + 1983 + 1$ ta có:

$$1983^3 - 1 \mathrel{\vdots} B \Rightarrow 1983^{3(2k)} \equiv 1 \pmod B$$

$$\Rightarrow 1983^{2A} = 1983^{6k+2} = 1983^2 \cdot 1983^{3(2k)} \equiv 1983^2 \pmod B,$$

$$1983^A = 1983^{3k} \cdot 1983 \equiv 1983 \pmod B.$$

Do đó $1983^{2A} + 1983^A + 1 \equiv 1983^2 + 1983 + 1 \equiv 0 \pmod B$ (đpcm).

**Nhận xét:** Một số bạn đã đưa ra và chứng minh bài toán tổng quát sau: Với mọi số nguyên $x$ và số tự nhiên $A \not\vdots 3$, số $x^{2A} + x^A + 1$ chia hết cho số $x^2 + x + 1$.

*ĐBK.*

---

## Bài 2/138

*Cho các số $x, y, z \ge 0$ và $x + y + z = 1$. Chứng minh rằng:*

$$x + 2y + z \ge 4(1 - x)(1 - y)(1 - z).$$

**Lời giải — Cách 1** *(Nguyễn Quảng Cường, Đặng Vũ Sơn, Trần Quân, Nguyễn Phú Quý và nhiều bạn khác)*:

Áp dụng bất đẳng thức $(a + b)^2 \ge 4ab$, ta được:

$$\begin{aligned}
4(1 - x)(1 - y)(1 - z) &= \bigl[4(y + z)(1 - z)\bigr](1 - y) \le (1 + y)^2 (1 - y) \\
&= (1 + y)(1 - y^2) \le 1 + y = x + y + z + y = x + 2y + z.
\end{aligned}$$

Dấu đẳng thức xảy ra khi và chỉ khi $x = 1/2$; $y = 0$; $z = 1/2$.

**Cách 2** *(Hải Vinh, Nguyễn Phúc Hiệp, Lê Hoan Quyên và nhiều bạn khác)*:

Đặt

$$\begin{cases} x + y = 2a \\ y + z = 2b \\ z + x = 2c \end{cases}$$

thì $a + b + c = 1$ và $a, b, c \ge 0$, bất đẳng thức đã cho tương đương với:

$$a + b \ge 16abc. \tag{1}$$

Ta có

$$1 = (a + b) + c \ge 2\sqrt{(a + b)c} \iff 1 \ge 4(a + b)c \iff a + b \ge 4(a + b)^2 c \ge 4 \cdot 4ab \cdot c = 16abc.$$

Vậy $(1)$ được chứng minh. Dấu đẳng thức xảy ra khi $c = 2a = 2b$ hay $x = z = 1/2$; $y = 0$.

*N.V.M.*

---

## Bài 3/138

*Hãy tìm mọi đa thức $P(x)$ sao cho $P(0) = 0$ và $P(x^2 + 1) = [P(x)]^2 + 1$.*

**Lời giải** *(của nhiều bạn)*:

Lập dãy $\{\alpha_n\}$ theo công thức quy nạp $\alpha_{n+1} = \alpha_n^2 + 1$ và $\alpha_0 = 0$. Khi đó $\{\alpha_n\}$ là dãy tăng.

Mặt khác bằng quy nạp ta dễ dàng chứng minh rằng:

$$P(\alpha_n) = \alpha_n \qquad \text{với mọi } n.$$

Do đó đa thức $Q(x) = P(x) - x$ bằng $0$ tại vô số điểm $\alpha_n$. Vậy $Q(x) \equiv 0$ hay $P(x) = x$.

**Nhận xét:** Một số bạn dùng đạo hàm để giải nhưng lập luận còn chưa chặt chẽ.

*ĐBK.*

---

## Bài 4/138

*Cho đường cong $y = x^4 + ax^3 + bx^2 + cx + d$ và một đường thẳng $\Delta$ cắt đường cong tại $4$ điểm lần lượt là $A, B, C, D$. Chứng minh rằng nếu $AB = CD$ thì tồn tại một đường thẳng song song với $\Delta$, tiếp xúc với đường cong tại $2$ điểm phân biệt.*

**Lời giải:** Gọi phương trình của đường thẳng $\Delta$ là $y = mx + n$. Hoành độ các giao điểm $A, B, C, D$ lần lượt là $x_1, x_2, x_3, x_4$; khi đó $x_1, x_2, x_3, x_4$ là bốn nghiệm của phương trình:

$$x^4 + ax^3 + bx^2 + cx + d = mx + n,$$

hay

$$x^4 + ax^3 + bx^2 + (c - m)x + d - n = 0.$$

Vậy ta có

$$x^4 + ax^3 + bx^2 + (c - m)x + d - n = (x - x_1)(x - x_2)(x - x_3)(x - x_4).$$

Vì $AB = CD$ nên $x_2 - x_1 = x_4 - x_3$, hay $x_1 + x_4 = x_2 + x_3$.

Đặt $x = X + (x_1 + x_4)/2$ ta có:

$$x^4 + ax^3 + bx^2 + (c - m)x + d - n = \left[X^2 - \left(\frac{x_1 - x_4}{2}\right)^2\right]\left[X^2 - \left(\frac{x_2 - x_3}{2}\right)^2\right].$$

Ký hiệu $p = \left(\frac{x_1 - x_4}{2}\right)^2$, $q = \left(\frac{x_2 - x_3}{2}\right)^2$. Khi đó:

$$x^4 + ax^3 + bx^2 + (c - m)x + d - n = X^4 - (p + q)X^2 + pq = \left(X^2 - \frac{p + q}{2}\right)^2 - \left(\frac{p - q}{2}\right)^2.$$

Vậy phương trình

$$x^4 + ax^3 + bx^2 + (c - m)x + d - n + \left(\frac{p - q}{2}\right)^2 = 0$$

có hai nghiệm kép là

$$\sqrt{\frac{p + q}{2}} + \frac{x_1 + x_4}{2} \qquad \text{và} \qquad -\sqrt{\frac{p + q}{2}} + \frac{x_1 + x_4}{2}.$$

Vậy đường thẳng $y = mx + n - \left(\frac{p - q}{2}\right)^2$ tiếp xúc với đồ thị đã cho tại hai điểm.

**Nhận xét:** Các bạn Lâm Tùng Giang, Nguyễn Phú Quý (11CT Phan Châu Trinh, Đà Nẵng) và Nguyễn Quảng Cường (11CT, ĐHTH Hà Nội) có lời giải tốt.

*N.Q.T.*

---

## Bài 5/138

*Gọi $V$ là thể tích hình chóp tam giác $SABC$. Chứng minh rằng nếu tồn tại một điểm $O$ sao cho $OS = 1$, $OA = OB = OC = 4$ thì có bất đẳng thức $V \le 9\sqrt{3}$.*

**Lời giải** *(của Trần Quân, 11CT Phan Châu Trinh, Đà Nẵng)*:

Hạ $OH$ vuông góc với mặt phẳng $(ABC)$. Do $OA = OB = OC = 4$ nên $HA = HB = HC = \sqrt{16 - h^2}$ với $h = OH$. Ta biết rằng trong các tam giác có cùng đường tròn ngoại tiếp thì tam giác đều có diện tích lớn nhất. Gọi $DEF$ là một tam giác đều có cùng đường tròn ngoại tiếp với tam giác $ABC$. Gọi $Q$ là điểm trên $OH$ kéo dài sao cho $HQ = HO + OS$. Khi đó chiều cao của chóp $QDEF$ là $1 + h$ và không bé hơn chiều cao của chóp $SABC$. Vậy thể tích $V$ của $SABC$ không lớn hơn thể tích $QDEF$, tức là:

$$\begin{aligned}
V &\le \frac{1}{3}(1 + h)\frac{3\sqrt{3}}{4}(16 - h^2) \\
&= \frac{\sqrt{3}}{4}(-h^3 - h^2 + 16h + 16) \\
&= \frac{\sqrt{3}}{4}\bigl(-h(h - 2)^2 - 5(h - 2)^2 + 36\bigr) \le \frac{\sqrt{3}}{4} \cdot 36 = 9\sqrt{3}.
\end{aligned}$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/141/figures/fig-01-bai-5-138.svg' | relative_url }}" alt="Hình vẽ minh họa Bài 5/138: hình chóp SABC, điểm O và đường cao OH">
  <figcaption>Hình vẽ minh họa Bài 5/138</figcaption>
</figure>

Chú ý rằng nếu $h = 2$ thì ta có thể tích $QDEF$ bằng $9\sqrt{3}$ và do đó thể tích $SABC$ bằng $9\sqrt{3}$ khi $ABC$ là tam giác đều có bán kính ngoại tiếp là $\sqrt{12}$, hình chiếu của $S$ lên mặt phẳng $(ABC)$ là tâm ngoại tiếp $ABC$ và cách $ABC$ một khoảng là $3$.

*(Nhiều bạn học sinh chuyên toán ở Đà Nẵng, Hà Nội, Nha Trang, TP. Hồ Chí Minh và Quy Nhơn cũng có lời giải tốt.)*

---

## Bài 6/138

*Giả sử $M$ là điểm nằm trong tam giác vuông cân $ABC$ ($\widehat{B} = 1v$) sao cho $MA : MB : MC = 1 : 2 : 3$. Tính góc $\widehat{AMB}$.*

**Lời giải** *(của Nguyễn Ngọc Vân Khoa, 11CT Phan Châu Trinh, Đà Nẵng và Đặng Vũ Sơn, 11CT ĐHTH Hà Nội)*:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/141/figures/fig-02-bai-6-138.svg' | relative_url }}" alt="Hình vẽ minh họa Bài 6/138: phép quay tâm B góc 90 độ">
  <figcaption>Hình vẽ minh họa Bài 6/138</figcaption>
</figure>

Lấy $B$ làm tâm, quay $\triangle MBC$ một góc $90^\circ$ theo chiều từ $C \to A$. Gọi $N$ là ảnh của $M$ qua phép quay trên. Do $\triangle ABC$ vuông cân tại $B$ nên $A$ là ảnh của $C$ qua phép quay đó. Đặt $MA = x$. Khi đó $MB = 2x$ và $MC = 3x$. Xét tam giác vuông cân $MBN$ ta có: $MN^2 = 2MB^2 = 8x^2$. Do $AN$ là ảnh của $MC$ qua phép quay nên $AN = MC$. Vì vậy:

$$AN^2 = MC^2 = 9x^2 = 8x^2 + x^2 = MN^2 + MA^2.$$

Suy ra $\triangle AMN$ vuông tại $M$. Do vậy:

$$\widehat{AMB} = \widehat{AMN} + \widehat{NMB} = 90^\circ + 45^\circ = 135^\circ \quad \text{(đpt)}.$$

**Nhận xét:** Một số bạn học sinh ở Đà Nẵng và Nha Trang – Phú Khánh cũng có lời giải tốt.

*N.K.M.*

---

## Bài 7/138

*Tìm cặp hàm số $f(x)$ và $g(x)$ thỏa mãn điều kiện*

$$f(x) - f(y) = (x + y)g(x - y) \qquad \text{với mọi } x, y. \tag{1}$$

**Lời giải** *(của nhiều bạn học sinh chuyên toán)*:

Thay $y$ bằng $-x$ trong $(1)$ ta được:

$$f(x) - f(-x) = 0, \qquad \text{vậy } f(-x) = f(x). \tag{2}$$

Cũng từ $(1)$ ta có:

$$f(x + 1) - f(x) = (2x + 1)g(1) \qquad (\text{thay } x \text{ bằng } x + 1;\ y \text{ bằng } x),$$

$$f(x + 1) - f(-x) = 1 \cdot g(2x + 1) \qquad (\text{thay } x \text{ bằng } x + 1;\ y \text{ bằng } -x).$$

Kết hợp với $(2)$ ta suy ra:

$$(2x + 1)g(1) = g(2x + 1), \qquad \forall x.$$

Do vậy $g(x) = ax$, với $a$ tùy ý ($a = g(1)$).

Thay $y = 0$ trong $(1)$ thì $f(x) - f(0) = xg(x) = ax^2$. Vậy $f(x) = ax^2 + b$, với $b$ tùy ý ($b = f(0)$).

Thử lại, ta thấy cặp hàm $g(x) = ax$; $f(x) = ax^2 + b$ ($a, b$ tùy ý) thỏa mãn điều kiện $(1)$.

**Nhận xét:** Một số bạn còn dùng phương pháp tách biến để giải, tuy nhiên phương pháp đó hơi dài dòng so với phương pháp trên đây.

*N.V.M.*

---

## Bài 8/138

*Cho $2n$ số dương $m_1, m_2, \dots, m_n$, $a_1, a_2, \dots, a_n$. Hãy chứng minh rằng:*

$$\sum_{i=1}^{n} \frac{m_i^k}{a_i^m} \ge \frac{\displaystyle\left(\sum_{i=1}^{n} m_i\right)^k}{\displaystyle n^{k-m-1}\left(\sum_{i=1}^{n} a_i\right)^m}$$

*với mọi $m, k$ nguyên và $0 \le m \le k - 1$.*

**Lời giải:** Theo bất đẳng thức Bunhiacôpxki suy rộng (xem báo TH và TT số 6 năm 1983), ta có: với $m, n$ số dương $a_{ij}$ ($i = 1, \dots, m$; $j = 1, \dots, n$) và $m, n$ là các số nguyên không âm thì:

$$\left(\sum_{j=1}^{n} \prod_{i=1}^{m} a_{ij}\right)^m \le \prod_{i=1}^{m} \left(\sum_{j=1}^{n} a_{ij}^m\right).$$

Áp dụng bất đẳng thức này ta được:

$$\begin{aligned}
\left(\sum_{i=1}^{n} m_i\right)^k &= \left(\sum_{i=1}^{n} \underbrace{1 \dots 1}_{k-m-1} \underbrace{\sqrt[k]{a_i} \dots \sqrt[k]{a_i}}_{m} \sqrt[k]{\frac{m_i^k}{a_i^m}}\right)^k \\
&\le (\underbrace{1^k + \dots + 1^k}_{n})^{k-m-1} (a_1 + a_2 + \dots + a_n)^m \left(\frac{m_1^k}{a_1^m} + \dots + \frac{m_n^k}{a_n^m}\right) \\
&= n^{k-m-1} \left(\sum_{i=1}^{n} a_i\right)^m \left(\sum_{i=1}^{n} \frac{m_i^k}{a_i^m}\right).
\end{aligned}$$

Vậy có:

$$\sum_{i=1}^{n} \frac{m_i^k}{a_i^m} \ge \frac{\displaystyle\left(\sum_{i=1}^{n} m_i\right)^k}{\displaystyle n^{k-m-1}\left(\sum_{i=1}^{n} a_i\right)^m} \qquad \text{(đpcm)}.$$

**Nhận xét:** Nhiều bạn ở Hà Nội, Đà Nẵng có lời giải gần giống trên; các bạn Nguyễn Quang Thái (11CT, ĐHSP Hà Nội), Trang Lâm Bằng (12CT, Lê Hồng Phong, TP. Hồ Chí Minh) dùng kiến thức hàm lồi cũng cho lời giải tương đối tốt.

*T.V.T.*

---

## Bài 9/138

*Trên mặt phẳng có $n$ điểm $P_1, P_2, \dots, P_n$. Người ta nối một số điểm với nhau bằng $m$ màu khác nhau, sao cho các điều kiện sau được thỏa mãn:*

1. *Mỗi điểm $P$ có số chẵn $v(P)$ cạnh xuất phát.*
2. *Từ điểm $P$ tùy ý ta có thể đi theo các cạnh để đến một điểm $Q$ tùy ý khác.*
3. *Với mỗi điểm $P$ và mỗi màu thứ $s$ ($1 \le s \le m$), gọi $v_s(P)$ là số cạnh xuất phát từ $P$ và được tô màu thứ $s$ thì: $v_s(P) \le \frac{1}{2}v(P)$.*

*Chứng minh rằng toàn bộ hệ thống điểm $P_1, P_2, \dots, P_n$ và các cạnh được tô bởi $m$ màu này lập thành $1$ hình mà ta có thể vẽ bởi một nét sao cho nét vào và nét ra tại $1$ đỉnh của hình được tô bởi $2$ màu khác nhau.*

**Lời giải:** Từ các điều kiện (1) và (2) của bài toán suy ra hình tạo thành có thể vẽ bởi một nét kín (bài toán Ơle). Ta gọi mỗi nét vào và nét ra tại $1$ đỉnh của hình là một *đoạn đôi* và đoạn đôi có nét vào và nét ra cùng màu được gọi là *đoạn đôi hỏng*.

Xét tập hợp $A$ tất cả các đường một nét kín sinh ra bởi tất cả các cách vẽ hình đã cho bằng một nét kín. Giả sử tất cả các phần tử của $A$ đều có ít nhất một đoạn đôi hỏng.

Theo lập luận ở trên ta thấy $A$ không rỗng và hơn nữa do $n$ hữu hạn nên tập $A$ chỉ có hữu hạn phần tử. Do vậy ta có thể chỉ ra một phần tử của $A$ có số đoạn đôi hỏng nhỏ nhất. Gọi phần tử đó là $K$:

$$K = (X_1, a_1, X_2, a_2, \dots, X_q, a_q, X_{q+1} \equiv X_1)$$

trong đó $X_1, X_2, \dots, X_q$ là các đỉnh $P_1, P_2, \dots, P_n$ (lẽ dĩ nhiên các $X_i$ khác nhau có thể cùng ký hiệu $1$ đỉnh $P_j$), còn $a_1, a_2, \dots, a_q$ là các cạnh của hình đã cho.

Giả sử $K$ chứa đoạn đôi hỏng $(a_i, X_{i+1}, a_{i+1})$ bởi màu $s$ nào đó. Từ điều kiện (3) suy ra tồn tại một đoạn đôi khác $(a_t, X_{t+1} \equiv X_{i+1}, a_{t+1})$ của $K$ cũng đi qua $X_{i+1}$ mà các cạnh $a_t$ và $a_{t+1}$ được tô bởi màu khác $s$. Không mất tổng quát, giả sử $t > i$. Khi đó xét đường một nét kín $K'$ như sau:

$$\begin{aligned}
K' = ( &X'_1 \equiv X_1,\ a'_1 \equiv a_1,\ X'_2 \equiv X_2,\ \dots,\ X'_i \equiv X_i,\ a'_i \equiv a_i, \\
&X'_{i+1} \equiv X_{i+1},\ a'_{i+1} \equiv a_t,\ X'_{i+2} \equiv X_t,\ a'_{i+2} \equiv a_{t-1},\ X'_{i+3} \equiv X_{t-1},\ \dots, \\
&X'_t \equiv X_{i+2},\ a'_t \equiv a_{i+1},\ X'_{t+1} \equiv X_{i+1},\ a'_{t+1} \equiv a_{t+1}, \\
&X'_{t+2} \equiv X_{t+2},\ \dots,\ X'_q \equiv X_q,\ a'_q \equiv a_q,\ X'_{q+1} \equiv X_{q+1} \equiv X_1 \equiv X'_1 ).
\end{aligned}$$

Ta thấy $K' \in A$ và $K'$ có số đoạn đôi hỏng ít hơn số đoạn đôi hỏng của $K$ ít nhất là $1$ (xem hình minh họa).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/141/figures/fig-03-bai-9-138.svg' | relative_url }}" alt="Hình minh họa Bài 9/138: đổi chiều chu trình con tại đỉnh X_{i+1} để giảm số đoạn đôi hỏng">
  <figcaption>Hình minh họa phép biến đổi đường một nét kín $K \to K'$ tại đỉnh $X_{i+1}$</figcaption>
</figure>

Điều này trái với giả thiết $K$ là phần tử của $A$ có số đoạn đôi hỏng nhỏ nhất. Mâu thuẫn này chứng tỏ tồn tại ít nhất một phần tử của $A$ có số đoạn đôi hỏng bằng $0$. Nói một cách khác: hình tạo thành có thể vẽ bởi một nét kín sao cho nét vào và nét ra tại $1$ đỉnh được tô bởi $2$ màu khác nhau (đpcm).

*N.K.M.*

---

## Bài 10/138

*Gọi $MN$ là đường kính tùy ý của đường tròn ngoại tiếp tam giác đều $ABC$ và $AA_1, BB_1, CC_1$ là các dây cung của đường tròn đó và cùng vuông góc với $MN$. Chứng minh:*

$$MA^4 + MB^4 + MC^4 = NA^4 + NB^4 + NC^4 = A_1A^4 + B_1B^4 + C_1C^4.$$

**Lời giải** *(Dựa theo Cao Vĩ Ba, 11CT, Đại học Tổng hợp Hà Nội)*:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/141/figures/fig-04-bai-10-138.svg' | relative_url }}" alt="Hình vẽ minh họa Bài 10/138: tam giác đều ABC nội tiếp đường tròn có đường kính MN">
  <figcaption>Hình vẽ minh họa Bài 10/138</figcaption>
</figure>

Trước hết ta chứng minh rằng

$$MA^4 + MB^4 + MC^4 = 18R^4. \tag{1}$$

Thật vậy, không mất tổng quát ta giả sử $M \in \overset{\frown}{AB}$. Đặt $MA = a$, $MB = b$, $MC = c$. Trên $CM$ lấy điểm $D$ sao cho $CD = MA$, dễ dàng chứng minh được tam giác $MDB$ là đều. Từ đó ta có $c = a + b$ và

$$c^2 = a^2 + b^2 + 2ab \Rightarrow a^2 + b^2 + c^2 = 2(a^2 + b^2 + ab) = 2(a^2 + b^2 - 2ab\cos 120^\circ),$$

nên $a^2 + b^2 + c^2 = 2AB^2 = 6R^2$. Từ đó suy ra:

$$\begin{aligned}
a^4 + b^4 + c^4 &= (a^2 + b^2 + c^2)^2 - 2a^2b^2 - 2c^2(a^2 + b^2) \\
&= (a^2 + b^2 + c^2)^2 - 2\bigl[3R^2 - (a^2 + b^2)\bigr]^2 - 2c^2(a^2 + b^2) \\
&= (a^2 + b^2 + c^2)^2 - 18R^4 + 12R^2(a^2 + b^2) - 2(a^2 + b^2)(a^2 + b^2 + c^2) \\
&= 36R^4 - 18R^4 + 12R^2(a^2 + b^2) - 2(a^2 + b^2)\cdot 6R^2 = 18R^4.
\end{aligned}$$

Vậy $(1)$ được chứng minh.

Mặt khác do $B_1, C_1$ là điểm đối xứng qua $MN$ của $B, C$ nên giao điểm $I$ của $B_1C$ và $C_1B$ nằm trên $MN$. Ta có

$$\widehat{B_1BC_1} = \widehat{BB_1C} = \widehat{BAC} = 60^\circ \Rightarrow \widehat{B_1IB} = \widehat{AC_1B} = 60^\circ \Rightarrow AC_1 \parallel B_1C.$$

Từ đó suy ra $B_1A = C_1C$ $(2)$. Từ $BB_1 \parallel AA_1$ suy ra $\overset{\frown}{A_1B_1} = \overset{\frown}{AB} = \overset{\frown}{AC} \Rightarrow \overset{\frown}{A_1A} = \overset{\frown}{B_1C}$ hay $A_1A = B_1C$ $(3)$. Từ $(2)$ và $(3)$ ta có:

$$A_1A^4 + B_1B^4 + C_1C^4 = B_1C^4 + B_1B^4 + B_1A^4. \tag{4}$$

Cuối cùng, ta thấy $(1)$ vẫn đúng nếu ta thay $M$ bởi $N$ hoặc $B_1$. Nghĩa là ta cũng có:

$$NA^4 + NB^4 + NC^4 = B_1A^4 + B_1B^4 + B_1C^4 = 18R^4. \tag{5}$$

$(1)$, $(4)$ và $(5)$ cho ta đẳng thức kép cần chứng minh.

**Nhận xét:** Nhiều bạn ở Đà Nẵng, Nha Trang, Hà Nội có lời giải tốt; các bạn Lê Hoan Quyên (Nha Trang) giải bằng phương pháp tọa độ, Trần Duy Hinh (Quy Nhơn) giải bằng phương pháp vectơ cũng cho lời giải tương đối tốt.

*T.V.T.*
