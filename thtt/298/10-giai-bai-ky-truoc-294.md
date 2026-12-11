---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 294)"
slug: "10-giai-bai-ky-truoc-294"
section: "Giải bài kì trước"
author: "Ban biên tập"
issue: 298
month: "04"
year: 2002
magazine_pages: "14–21"
pages: "14–21"
lang: vi
permalink: /thtt/298/10-giai-bai-ky-truoc-294/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/298/photos/banner-giai-bai-ky-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kì trước">
</figure>

## Bài T1/294 *(bản in gốc ghi nhầm là Bài T1/293)*

*Tìm tất cả các số tự nhiên $n$ sao cho số $2^8 + 2^{11} + 2^n$ là số chính phương.*

**Lời giải.**

*Cách 1.* Giả sử $2^8 + 2^{11} + 2^n = a^2$ với $a \in \mathbb{N}$ thì $2^n = a^2 - (2^8 + 2^{11}) \iff 2^n = a^2 - 48^2 \iff 2^n = (a - 48)(a + 48)$.
Từ đó có $\begin{cases} a + 48 = 2^p \\ a - 48 = 2^q \end{cases}$ với $p, q \in \mathbb{N}$ và $p + q = n, p > q$.
Suy ra $2^p - 2^q = 96 \iff 2^q(2^{p-q} - 1) = 2^5 \cdot 3 \implies q = 5$ và $p - q = 2 \implies p = 7 \implies n = 5 + 7 = 12$.
Thử lại có $2^8 + 2^{11} + 2^{12} = 80^2$.

*Cách 2.*
- Nếu $n \le 8$: Từ $48^2 = 2^8 + 2^{11} < 2^8 + 2^{11} + 2^n \le 2^8 + 2^{11} + 2^8 = 2560 < 51^2$ suy ra $a^2 = 2^8 + 2^{11} + 2^n$ chỉ có thể lấy giá trị $49^2$ hoặc $50^2$, nhưng không có $n \in \mathbb{N}$ thỏa mãn.
- Nếu $n > 8$: đặt $n = 8 + m$ thì $a^2 = 2^8 + 2^{11} + 2^{8+m} = 2^8(2^m + 9) = 16^2(2^m + 9)$, suy ra $2^m + 9 = b^2 \iff 2^m = b^2 - 3^2$ với $b \in \mathbb{N}$. Giải tiếp tương tự như cách 1 được $m = 4$. Do đó $n = 12$.

*Nhận xét (Việt Hải): Đông đảo các bạn THCS trên toàn quốc có lời giải tốt.*

## Bài T2/294

*Tính giá trị biểu thức $\dfrac{a + 1}{\sqrt{a^4 + a + 1} - a^2}$ trong đó $a$ là nghiệm dương của phương trình $4x^2 + \sqrt{2}x - \sqrt{2} = 0$.*

**Lời giải.** *(của Hoàng Tuấn Dũng, 8A7, THCS Phan Chu Trinh, Buôn Ma Thuột, Đắc Lắc)*

Phương trình $4x^2 + \sqrt{2}x - \sqrt{2} = 0$ có hai nghiệm trái dấu nên ta có $4a^2 + \sqrt{2}a - \sqrt{2} = 0$ $(1)$ ($a > 0$).
Từ $(1)$ dễ thấy $a^2 = \dfrac{1 - a}{2\sqrt{2}}$ và $a^4 = \dfrac{1 - 2a + a^2}{8}$.
Gọi biểu thức cần tính là $S$, ta có:
$$S = \frac{a + 1}{\sqrt{a^4 + a + 1} - a^2} = \sqrt{a^4 + a + 1} + a^2 = \sqrt{\frac{1 - 2a + a^2 + 8a + 8}{8}} + \frac{1 - a}{2\sqrt{2}} = \frac{a + 3}{2\sqrt{2}} + \frac{1 - a}{2\sqrt{2}} = \sqrt{2}.$$

*Nhận xét (Tố Nguyên): Nhiều bạn có lời giải tốt từ Bắc Giang, Phú Thọ, Vĩnh Phúc, Hải Phòng, Hải Dương, Cần Thơ, Hà Tây, Thừa Thiên – Huế, Bạc Liêu.*

## Bài T3/294

*Gọi $x$ là số lớn nhất trong ba số thực dương $x, y, z$. Tìm giá trị nhỏ nhất của biểu thức $\dfrac{x}{y} + \sqrt{1 + \dfrac{y}{z}} + \sqrt[3]{1 + \dfrac{z}{x}}$.*

**Lời giải.** Sử dụng bất đẳng thức Cô-si cho các số trong căn, ta có:
$$\begin{aligned}
A &= \frac{x}{y} + \sqrt{1 + \frac{y}{z}} + \sqrt[3]{1 + \frac{z}{x}} \ge \frac{x}{y} + \sqrt{2}\sqrt[4]{\frac{y}{z}} + \sqrt[3]{2}\sqrt[6]{\frac{z}{x}} \\
&= \frac{1}{2\sqrt{2}}\left(\frac{x}{y} + 4\sqrt[4]{\frac{y}{z}} + 6\sqrt[6]{\frac{z}{x}}\right) + \left(1 - \frac{1}{2\sqrt{2}}\right)\frac{x}{y} + \left(\sqrt[3]{2} - \frac{6}{2\sqrt{2}}\right)\sqrt[6]{\frac{z}{x}}. \qquad (1)
\end{aligned}$$
Sử dụng BĐT Cô-si cho $11$ số, ta có:
$$\frac{1}{2\sqrt{2}}\left(\frac{x}{y} + 4\sqrt[4]{\frac{y}{z}} + 6\sqrt[6]{\frac{z}{x}}\right) \ge \frac{11}{2\sqrt{2}}\sqrt[11]{\frac{x}{y} \cdot \frac{y}{z} \cdot \frac{z}{x}} = \frac{11}{2\sqrt{2}}. \qquad (2)$$
Mặt khác theo giả thiết đã cho $x = \max\{x, y, z\}$, cho nên $\dfrac{x}{y} \ge 1 \ge \dfrac{z}{x}$ và vì $1 - \dfrac{1}{2\sqrt{2}} > 0 > \sqrt[3]{2} - \dfrac{6}{2\sqrt{2}}$ nên từ $(1), (2)$ ta có:
$$A \ge \frac{11}{2\sqrt{2}} + \left(1 - \frac{1}{2\sqrt{2}}\right) + \left(\sqrt[3]{2} - \frac{6}{2\sqrt{2}}\right) = 1 + \sqrt{2} + \sqrt[3]{2}.$$
Đẳng thức chỉ xảy ra khi $x = y = z$. Vậy giá trị nhỏ nhất của $A$ là $1 + \sqrt{2} + \sqrt[3]{2}$ khi $x = y = z$.

*Nhận xét (Vũ Đình Hòa): Có nhiều bạn gửi lời giải đúng đến từ Đắc Lắc, Hà Tĩnh, Quảng Trị, Cần Thơ, Nam Định, Bắc Giang, Vĩnh Phúc.*

## Bài T4/294

*Cho tam giác $ABC$ nội tiếp đường tròn tâm $O$. Gọi $M$ là điểm nào đó trên cạnh $AC$ ($M$ khác $A, C$). Đường thẳng $BM$ cắt đường tròn lần nữa tại $N$. Đường thẳng qua $A$ vuông góc với $AB$ và đường thẳng qua $N$ vuông góc với $NC$ cắt nhau tại điểm $Q$. Chứng minh rằng đường thẳng $QM$ luôn đi qua một điểm cố định khi $M$ di chuyển trên cạnh $AC$.*

**Lời giải.**

**1. Khi $Q$ nằm ngoài đường tròn (Hình 1).** $AQ$ cắt đường tròn ở $B'$ và ta có $BB'$ là đường kính. Ta có $\widehat{B'NB} = \widehat{N_1} + \widehat{N_2} = 90^\circ$. Mà $\widehat{N_3} + \widehat{N_2} = 90^\circ$ nên $\widehat{B'NC} + \widehat{N_2} = 180^\circ$. Mặt khác do tứ giác $AB'NC$ nội tiếp nên $\widehat{B'AC} + \widehat{B'NC} = 180^\circ$. Vậy $\widehat{B'AM} = \widehat{N_2}$ $(1)$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/298/figures/fig-298-10-t4-294-h1.svg' | relative_url }}" alt="Hình 1 Bài T4/294: Q nằm ngoài đường tròn">
  <figcaption>Hình 1</figcaption>
</figure>

Lấy $N'$ đối xứng với $N$ qua $MQ$ có ngay $\widehat{MN'Q} = \widehat{MNQ}$, mà $\widehat{MNQ} + \widehat{N_2} = 180^\circ$. Suy ra $\widehat{MN'Q} + \widehat{N_2} = 180^\circ$ $(2)$.

Từ $(1)$ và $(2)$ ta có $\widehat{MAQ} + \widehat{MN'Q} = 180^\circ$. Chứng tỏ tứ giác $AMN'Q$ nội tiếp. Suy ra $\widehat{N'AQ} = \widehat{N'MQ} = \widehat{QMN}$ (tính chất đối xứng). Mặt khác $\widehat{QMN} = \widehat{N_4}$ (góc có cạnh tương ứng vuông góc) nên $\widehat{B'AN'} = \widehat{N_4}$. Suy ra $AB'NN'$ là tứ giác nội tiếp. Vậy $N'$ nằm trên đường tròn $(ABC)$ và $NN'$ là dây cung. Mà $MQ \perp NN'$ nên đường thẳng $MQ$ đi qua tâm $O$ cố định.

**2. Khi $Q$ nằm trong đường tròn (Hình 2).** Chứng minh tương tự trên, chỉ chú ý rằng $\widehat{MAQ} = \widehat{MN'Q}$ (do cùng bằng $\widehat{CNB'}$) và suy ra $AMQN'$ nội tiếp.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/298/figures/fig-298-10-t4-294-h2.svg' | relative_url }}" alt="Hình 2 Bài T4/294: Q nằm trong đường tròn">
  <figcaption>Hình 2</figcaption>
</figure>

*Nhận xét (Vũ Kim Thủy): Có thể dùng định lí Mê-nê-la-uýt đảo hoặc chứng minh phản chứng dựa vào bài toán Con bướm để suy ra $Q, M, O$ thẳng hàng.*

## Bài T5/294

*Gọi $A$ và $B$ là các giao điểm của hai đường tròn tâm $O$ bán kính $R$ và tâm $O'$ bán kính $R'$. Tiếp tuyến chung của hai đường tròn này tiếp xúc với đường tròn tâm $O$ và tâm $O'$ lần lượt tại $T$ và $T'$. Chứng minh rằng điểm $B$ là trọng tâm của tam giác $ATT'$ khi và chỉ khi $OO' = \dfrac{\sqrt{3}}{2}(R + R')$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/298/figures/fig-298-10-t5-294.svg' | relative_url }}" alt="Hình vẽ giải Bài T5/294">
</figure>

**Lời giải.** Giả sử $I$ là giao điểm của $AB$ và $TT'$; $H$ là giao điểm của $OO'$ và $AB$. Nhận thấy $\triangle TBI \sim \triangle ATI$, từ đó $\dfrac{TI}{BI} = \dfrac{AI}{TI}$ hay $TI^2 = AI \cdot BI$ $(1)$.
Tương tự cũng có $T'I^2 = AI \cdot BI$ $(2)$. Từ $(1), (2)$ suy ra $IT = IT'$ $(3)$.
Mặt khác $S_{OTI} + S_{O'T'I} = \dfrac{1}{2}(OT + O'T') \cdot TI = \dfrac{1}{2}S_{OO'T'T}$ nên $S_{OIO'} = \dfrac{1}{2}S_{OO'T'T}$. Vậy $IH \cdot OO' = (R + R') \cdot IT$. Từ đó:
$$OO' = \frac{\sqrt{3}}{2}(R + R') \iff \frac{IT^2}{IH^2} = \frac{3}{4} \iff \frac{IA \cdot IB}{IH^2} = \frac{3}{4} \iff \frac{IH^2 - BH^2}{IH^2} = \frac{3}{4} \iff \frac{BH}{IH} = \frac{1}{2} \iff BI = \frac{1}{3}AI$$
$\iff B$ là trọng tâm $\triangle ATT'$ (đpcm).

*Nhận xét (Hồ Quang Vinh): Nên dùng tam giác đồng dạng thay cho phương tích để phù hợp kiến thức THCS.*

## Bài T6/294

*Cho $p$ là số nguyên tố lớn hơn $3$. Chứng minh rằng $C_{2001p^2 - 1}^{p - 1} - 1$ chia hết cho $p^4$, trong đó $C_n^k$ là tổ hợp chập $k$ của $n$.*

**Lời giải.** *(của bạn Hoàng Ngọc Minh, 11A1, THPT chuyên Hùng Vương, Phú Thọ)*

Ta sẽ chứng minh kết quả tổng quát sau: Nếu $p$ là số nguyên tố lớn hơn $3$ thì $C_{mp^k - 1}^{p - 1} - 1$ chia hết cho $p^{k+2}$ với mọi $m, k \in \mathbb{N}^*$.

**Định lí La-grăng:** *Cho số nguyên tố $p$. Xét đa thức $P(x) = a_n x^n + a_{n-1}x^{n-1} + \dots + a_1 x + a_0$ với $n \in \mathbb{N}^*$, $a_i \in \mathbb{Z}$. Giả sử có $n + 1$ số nguyên $\alpha_1, \alpha_2, \dots, \alpha_{n+1}$ sao cho $\alpha_i \not\equiv \alpha_j \pmod{p}$ nếu $i \ne j$ và $P(\alpha_i) \equiv 0 \pmod{p}$ $\forall i = 1, 2, \dots, n + 1$. Khi đó $a_i \equiv 0 \pmod{p}$ $\forall i = 0, 1, 2, \dots, n$.*

*Chứng minh định lí bằng quy nạp theo $n$:* Dễ thấy định lí đúng với $n = 1$. Giả sử định lí đúng với mọi đa thức hệ số nguyên với bậc nhỏ hơn $n$. Đặt $G(x) = P(x) - a_n(x - \alpha_1)\dots(x - \alpha_n)$. Khi đó $\deg G < n$ và $G(\alpha_i) \equiv 0 \pmod{p}$ ($\forall i = 1, \dots, n$) do đó $G(x) \equiv 0 \pmod{p} \implies G(\alpha_{n+1}) \equiv 0 \pmod{p} \implies a_n(\alpha_{n+1} - \alpha_1)\dots(\alpha_{n+1} - \alpha_n) \equiv 0 \pmod{p} \implies a_n \equiv 0 \pmod{p}$. Xét $H(x) = P(x) - a_n x^n$ có $\deg H < n$ và $H(\alpha_i) \equiv 0 \pmod{p}$ $\forall i = 1, \dots, n$, theo quy nạp $a_0, \dots, a_{n-1} \equiv 0 \pmod{p}$.

Trở lại bài toán. Xét đa thức:
$$f(x) = (x - 1)(x - 2)\dots(x - p + 1) - x^{p-1} - (p - 1)! = a_{p-2}x^{p-2} + \dots + a_1 x.$$
Ta có $f(i) \equiv 0 \pmod{p}$ $\forall i = 1, 2, \dots, p - 1$ (định lí Uyn-xơn và Phec-ma), do đó (vì $\deg f < p - 1$) theo định lí La-grăng có $a_i \equiv 0 \pmod{p}$ $\forall i = 1, 2, \dots, p - 2$.

Lại có $f(p) = a_{p-2}p^{p-2} + \dots + a_1 p = -p^{p-1} \equiv 0 \pmod{p^3}$ do $p > 3$. Mặt khác vì $a_2 \vdots p$ nên $f(p) \equiv a_2 p^2 + a_1 p \equiv a_1 p \pmod{p^3}$, suy ra $a_1 p \equiv 0 \pmod{p^3} \implies a_1 \equiv 0 \pmod{p^2}$.

Ta có $C_{mp^k - 1}^{p - 1} = \dfrac{(mp^k - 1)\dots(mp^k - p + 1)}{(p - 1)!}$. Vậy
$$(p - 1)!\left[C_{mp^k - 1}^{p - 1} - 1\right] = f(mp^k) + (mp^k)^{p-1} = a_{p-2}(mp^k)^{p-2} + \dots + a_2(mp^k)^2 + a_1(mp^k) + (mp^k)^{p-1}$$
chia hết cho $p^{k+2}$ (do $a_1 \vdots p^2$). Vì $(p - 1)!$ và $p^{k+2}$ nguyên tố cùng nhau, thành thử $\left(C_{mp^k - 1}^{p - 1} - 1\right) \vdots p^{k+2}$.

*Nhận xét (Đặng Hùng Thắng): Đây là một bài toán khó nên có ít bạn gửi lời giải đến.*

## Bài T7/294

*Dãy số $(a_n)$ ($n = 1, 2, 3, \dots$) được xác định bởi $a_n = \dfrac{1}{n^2(n + 2)\sqrt{n + 1}}$ với mọi $n = 1, 2, 3, \dots$ Chứng minh rằng $a_1 + a_2 + \dots + a_n < \dfrac{1}{2\sqrt{2}}$ với mỗi $n = 2, 3, \dots$*

**Lời giải.** Với mỗi $n \in \mathbb{N}^*$ ta có:
$$a_n = \frac{1}{2n\sqrt{n + 1}} \cdot \frac{2}{n(n + 2)} = \frac{1}{2n\sqrt{n + 1}}\left(\frac{1}{n} - \frac{1}{n + 2}\right) = \frac{1}{2n^2\sqrt{n + 1}} - \frac{1}{2n(n + 2)\sqrt{n + 1}} < \frac{1}{2n^2\sqrt{n + 1}} - \frac{1}{2(n + 1)^2\sqrt{n + 2}}.$$
Từ đó:
$$a_1 + a_2 + \dots + a_n < \left(\frac{1}{2\sqrt{2}} - \frac{1}{2 \cdot 4\sqrt{3}}\right) + \left(\frac{1}{2 \cdot 4\sqrt{3}} - \frac{1}{2 \cdot 9\sqrt{4}}\right) + \dots + \left(\frac{1}{2n^2\sqrt{n + 1}} - \frac{1}{2(n + 1)^2\sqrt{n + 2}}\right) = \frac{1}{2\sqrt{2}} - \frac{1}{2(n + 1)^2\sqrt{n + 2}} < \frac{1}{2\sqrt{2}}.$$

*Nhận xét (Nguyễn Minh Đức): Cách khác từ $2n^2 \ge n + 1 \implies a_n \le \dfrac{\sqrt{2}}{2}\left(\dfrac{1}{n(n + 1)} - \dfrac{1}{(n + 1)(n + 2)}\right)$. Bạn Nguyễn Ngọc Cường (10A1, THPT Phan Bội Châu, Nghệ An) còn tổng quát với $a_n = \dfrac{1}{n^m(n + p)\sqrt{n + q}}$.*

## Bài T8/294

*Tìm giá trị nhỏ nhất của biểu thức $a(x^2 + y^2) + z^2$ trong đó $a$ là hằng số thực dương và $x, y, z$ là các biến số thỏa mãn điều kiện $xy + yz + zx = 1$.*

**Lời giải.** Với mọi $\alpha \in (0, a)$ ta đều có:
$$\alpha x^2 + \frac{z^2}{2} \ge 2\sqrt{\frac{\alpha}{2}}\,xz \quad (1), \qquad \alpha y^2 + \frac{z^2}{2} \ge 2\sqrt{\frac{\alpha}{2}}\,yz \quad (2), \qquad \sqrt{\frac{\alpha}{2}}(x^2 + y^2) \ge 2\sqrt{\frac{\alpha}{2}}\,xy \quad (3).$$
Cộng theo từng vế của $(1), (2)$ và $(3)$ và do $xy + yz + zx = 1$ được:
$$\left(\alpha + \sqrt{\frac{\alpha}{2}}\right)(x^2 + y^2) + z^2 \ge 2\sqrt{\frac{\alpha}{2}}.$$
Chọn $\alpha$ sao cho $\alpha + \sqrt{\dfrac{\alpha}{2}} = a \iff \sqrt{\dfrac{\alpha}{2}} = \dfrac{-1 + \sqrt{1 + 8a}}{4}$, ta được
$$a(x^2 + y^2) + z^2 \ge \frac{-1 + \sqrt{1 + 8a}}{2}.$$
Vậy $\min\big(a(x^2 + y^2) + z^2\big) = \dfrac{-1 + \sqrt{1 + 8a}}{2}$ đạt được khi
$$\begin{cases} x = y = \dfrac{1}{\sqrt[4]{1 + 8a}} \\ z = \dfrac{-1 + \sqrt{1 + 8a}}{2\sqrt[4]{1 + 8a}} \end{cases} \qquad \text{hoặc} \qquad \begin{cases} x = y = \dfrac{-1}{\sqrt[4]{1 + 8a}} \\ z = \dfrac{1 - \sqrt{1 + 8a}}{2\sqrt[4]{1 + 8a}}. \end{cases}$$

*Nhận xét (Nguyễn Văn Mậu): Nhiều bạn chỉ nêu $1$ bộ $(x, y, z)$ ứng với GTNN.*

## Bài T9/294

*Cho đường tròn tâm $O$ bán kính $R$ và số tự nhiên lẻ $n$. Tìm vị trí $n$ điểm $A_1, A_2, \dots, A_n$ trên đường tròn sao cho tổng các đoạn thẳng $A_1 A_2 + A_2 A_3 + \dots + A_{n-1} A_n + A_n A_1$ đạt giá trị lớn nhất.*

**Lời giải.** Đặt $\widehat{A_i O A_{i+1}} = x_i \in [0, \pi]$ ($i = 1, 2, \dots, n$), $A_{n+1} \equiv A_1$. Vì $n$ lẻ nên đẳng thức $\widehat{A_i O A_{i+1}} = \pi$ không thể xảy ra với mọi $i = 1, 2, \dots, n$ nên ta có bất đẳng thức:
$$\sum_{1 \le i \le n} x_i < n\pi. \qquad (1)$$
Mặt khác $x_i \equiv (\overrightarrow{OA_i}, \overrightarrow{OA_{i+1}}) \pmod{2\pi}$ hoặc $-x_i \equiv (\overrightarrow{OA_i}, \overrightarrow{OA_{i+1}}) \pmod{2\pi}$ *(tổng góc định hướng bằng $0 \pmod{2\pi}$)* $\implies$ tổng $\displaystyle\sum_{1 \le i \le n} x_i \equiv 0 \pmod{2\pi}$ hay cùng tính chẵn lẻ với $(n-1)\pi$ khi $x_i$ đều định hướng, tổng quát từ $(1), (2)$ suy ra $\displaystyle\sum_{1 \le i \le n} x_i \le (n - 1)\pi$ (vì $n$ lẻ).

Theo định lí hàm số sin và bất đẳng thức Jensen cho hàm lõm $\sin$ trên $\left[0, \dfrac{\pi}{2}\right]$:
$$\sum_{1 \le i \le n} A_i A_{i+1} = 2R\sum_{1 \le i \le n} \sin\frac{x_i}{2} \le 2nR\sin\frac{\sum_{1 \le i \le n} \frac{x_i}{2}}{n} \le 2nR\sin\frac{(n - 1)\pi}{2n}.$$
Đẳng thức xảy ra $\iff x_1 = x_2 = \dots = x_n = \dfrac{(n - 1)\pi}{n} \iff A_1, A_2, \dots, A_n$ là các đỉnh của $n$-giác đều nội tiếp đường tròn $(O, R)$ và $A_1 A_2, A_2 A_3, \dots, A_n A_1$ là các đường chéo dài nhất của $n$-giác đều đó.

*Nhận xét (Nguyễn Minh Hà): Chỉ có $5$ bạn có kết quả đúng đến từ Phú Thọ, Nghệ An, Hải Dương, Hòa Bình.*

## Bài T10/294

*Cho hình chóp tam giác đều $SABC$ có cạnh đáy $AB = a$ và cạnh bên $SA = b$. Gọi $M$ và $N$ lần lượt là trung điểm các cạnh $AB$ và $SC$. Một mặt phẳng thay đổi quay xung quanh $MN$ cắt các cạnh $SA$ và $BC$ theo thứ tự ở $P$ và $Q$ ($P, Q$ không trùng với các đỉnh).*
*a) Chứng minh rằng $\dfrac{AP}{BQ} = \dfrac{b}{a}$.*
*b) Xác định tỉ số $\dfrac{AP}{AS}$ sao cho thiết diện $MPNQ$ có diện tích nhỏ nhất.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/298/figures/fig-298-10-t10-294.svg' | relative_url }}" alt="Hình vẽ giải Bài T10/294">
</figure>

**Lời giải.** *(dựa theo Nguyễn Lâm Tuyển, 12T, THPT chuyên Hoàng Văn Thụ, Hòa Bình)*

a) Nếu mặt phẳng thiết diện $MPNQ \parallel SB$ thì hiển nhiên ta có $\dfrac{AP}{BQ} = \dfrac{b}{a}$.
Nếu mặt phẳng $(MPNQ)$ không song song với $SB$, gọi giao của $(MPNQ)$ và $SB$ là $D$ thì $SB$ giao với $MP$ tại $D \in (NQ)$. Áp dụng định lí Mê-nê-la-uýt vào hai cặp tam giác và cát tuyến $(\triangle ABS, DPM)$; $(\triangle CBS, DNQ)$ ta được hệ thức:
$$\frac{\overline{PS}}{\overline{PA}} \cdot \frac{\overline{MA}}{\overline{MB}} \cdot \frac{\overline{QB}}{\overline{QC}} \cdot \frac{\overline{NC}}{\overline{NS}} = +1. \qquad (1)$$
Vì $\dfrac{\overline{MA}}{\overline{MB}} = \dfrac{\overline{NC}}{\overline{NS}} = -1$ nên từ $(1)$ ta được $\dfrac{\overline{AP}}{\overline{PS}} = \dfrac{\overline{BQ}}{\overline{QC}}$. Lại vì $P$ và $Q$ nằm trong các cạnh $AS$ và $BC$ nên ta có $\dfrac{AP}{PS} = \dfrac{BQ}{QC} \implies \dfrac{AP}{BQ} = \dfrac{PS}{QC} = \dfrac{AS}{BC}$. Vậy $\dfrac{AP}{BQ} = \dfrac{b}{a}$ $(2)$.

b) Đặt $S(MPNQ) = S$, $\dfrac{\overline{AP}}{\overline{AS}} = \dfrac{\overline{BQ}}{\overline{BC}} = \lambda$ ($0 < \lambda < 1$), ta được $\overrightarrow{AP} = \lambda\overrightarrow{AS}$, $\overrightarrow{BQ} = \lambda\overrightarrow{BC}$.
Gọi $R$ là trung điểm của đoạn thẳng $PQ$, thì $2\overrightarrow{MR} = \overrightarrow{AP} + \overrightarrow{BQ} = \lambda(\overrightarrow{AS} + \overrightarrow{BC}) = 2\lambda\overrightarrow{MN}$ $(3)$, chứng tỏ $MN$ đi qua trung điểm $PQ$. Từ đó suy ra $S(MNP) = S(MNQ) = \dfrac{1}{2}S$, hay $S = 2S(MNP)$ $(4)$.

Gọi $G$ là trung điểm của $MN$, $G$ cũng là trọng tâm của hình chóp $SABC$ và $G$ thuộc đường cao $SH$ của $SABC$. Dựng $GK \perp AS$ tại $K$. Gọi $I$ là trung điểm của $SB$, thế thì $IM \parallel SA$, $IN \parallel BC$ và do đó $GK \perp IM$. Mặt khác $\text{mp}(SAH) \perp BC$ nên $GK \perp IN$. Từ đó suy ra $GK \perp \text{mp}(IMN) \implies GK \perp MN$.

Do đó khoảng cách $d(P, MN) \ge d_0 = KG$ và $d(K, MN) = d_0 = KG$. Từ đó và $(4)$ suy ra $S \ge MN \cdot GK$ và $\min S = S_0 = MN \cdot GK$.
Hai tam giác vuông $KSG$ và $HSA$ đồng dạng nên $\dfrac{SK}{SH} = \dfrac{SG}{SA}$. Từ đó ta được:
$$\frac{SK}{SA} = \frac{SH \cdot SG}{SA^2} = \frac{3}{4}\left(\frac{SH}{SA}\right)^2 = \frac{3b^2 - a^2}{4b^2} \quad \left(\text{vì } SH^2 = SA^2 - AH^2 = b^2 - \frac{a^2}{3}\right). \qquad (5)$$
Suy ra $\dfrac{AP}{AS} = \dfrac{AK}{AS} = 1 - \dfrac{KS}{AS} = \dfrac{a^2 + b^2}{4b^2}$. Khi $P \equiv K$ thì $S$ đạt giá trị nhỏ nhất: $\min S = \dfrac{a}{8b}\sqrt{(a^2 + b^2)(3b^2 - a^2)}$.

*Nhận xét (Nguyễn Đăng Phất): Chỉ có hai bạn Hoàng Ngọc Minh và Lê Cường Thịnh (Phú Thọ) tính đầy đủ giá trị nhỏ nhất $S_{\min}$.*

## Bài L1/294

*Cho đoạn mạch $RLC$ mắc nối tiếp. Đặt vào hai đầu của nó hiệu điện thế xoay chiều $u = U\sqrt{2}\sin\omega t$, trong đó $U$ không đổi còn $\omega$ có thể thay đổi. Khi $\omega = \omega_1$ và $\omega = \omega_2 < \omega_1$ thì các dòng điện tương ứng đi trong mạch là $i_1$ và $i_2$ có cùng cường độ hiệu dụng ($I_1 = I_2$) và $i_1$ lệch pha với $i_2$ một góc $2\alpha$.*
*1) Tìm $\omega = \omega_3$ (theo $\omega_1$ và $\omega_2$) để cường độ dòng điện hiệu dụng qua mạch là cực đại ($I_3 = I_{\max}$).*
*2) Tính $L$ và $C$ theo $R, \alpha, \omega_1, \omega_2$ và theo $R = 300\,\Omega$, $\omega_1 = 200\pi\text{ rad/s}$, $\omega_2 = 50\pi\text{ rad/s}$, $\alpha = \pi/4$.*

**Lời giải.**
1) Từ $I_1 = I_2$ suy ra $Z_1 = Z_2 \implies \omega_1 L - \dfrac{1}{\omega_1 C} = \pm\left(\omega_2 L - \dfrac{1}{\omega_2 C}\right)$. Vì $\omega_2 \ne \omega_1$ nên ta có
$$\omega_1 L - \frac{1}{\omega_1 C} = -\omega_2 L + \frac{1}{\omega_2 C} \quad (1) \implies \omega_1 \omega_2 = \frac{1}{LC}. \qquad (2)$$
Khi $I_3 = I_{\max}$ trong mạch có cộng hưởng điện, vì vậy $\omega_3 L = \dfrac{1}{\omega_3 C} \implies \omega_3^2 = \dfrac{1}{LC}$ $(3)$. Từ $(2)$ và $(3)$ tìm được $\omega_3 = \sqrt{\omega_1 \omega_2}$.

2) $i_1$ trễ pha hơn $u$ một góc $\varphi_1$ xác định bởi $\operatorname{tg}\varphi_1 = \dfrac{\omega_1 L - \dfrac{1}{\omega_1 C}}{R}$ $(4)$. Theo trên $i_2$ sớm pha so với $u$ một góc $\varphi_2$ với $\operatorname{tg}\varphi_2 = \dfrac{\dfrac{1}{\omega_2 C} - \omega_2 L}{R} = \operatorname{tg}\varphi_1 \iff \varphi_1 = \varphi_2$. Như vậy $i_2$ sớm pha so với $i_1$ một góc $\varphi_1 + \varphi_2 = 2\varphi_1 = 2\alpha \implies \varphi_1 = \varphi_2 = \alpha$. Từ đó và $(2), (4)$ rút ra:
$$L = \frac{R\operatorname{tg}\alpha}{\omega_1 - \omega_2} \qquad \text{và} \qquad C = \frac{\omega_1 - \omega_2}{R\omega_1 \omega_2 \operatorname{tg}\alpha}.$$
Thay số ta được: $L = \dfrac{2}{\pi}\text{ (H)}$ và $C = \dfrac{10^{-4}}{2\pi}\text{ (F)}$.

*Nhận xét (Mai Anh): Nhiều bạn ở Thanh Hóa, Đồng Nai, Nghệ An, Hà Tĩnh có lời giải đúng.*

## Bài L2/294

*Một người nhìn một vật ở phía sau người đó một khoảng cách $d = 5\text{ m}$ qua kính mắt. Khi đó người ấy trông thấy $2$ ảnh của vật: một ở khoảng cách $d_1 = 5\text{ m}$, một ở khoảng cách $d_2 = 5/7\text{ m}$. Quay mặt về phía vật người ấy nhìn thấy qua kính mắt ảnh của nó ở khoảng cách $d_3 = 2{,}5\text{ m}$. Hãy xác định chiết suất của thủy tinh làm thấu kính của kính mắt.*

**Hướng dẫn giải.** Khi quay mặt về phía vật người ấy nhìn thấy ảnh ảo của nó. Ta có $\dfrac{1}{d} - \dfrac{1}{d_3} = D$ $(1)$, với $D$ là độ tụ của thấu kính.

Khi quay lưng lại vật, một ảnh của vật nhìn thấy được là do phản xạ trên mặt kính hướng về phía người, còn ảnh kia là do phản xạ trên mặt thứ hai của kính. Với ảnh thứ hai, các tia sáng phải đi xuyên qua thấu kính, phản xạ trên mặt gương và sau đó lại đi qua thấu kính lần nữa; có nghĩa là ảnh này được tạo bởi hệ ghép sát "thấu kính + gương" có độ tụ $D' = 2D + \dfrac{2}{R}$ với $R$ là bán kính của mặt thứ hai của kính. Giả thiết rằng ảnh thu được do phản xạ từ mặt trước của kính nằm ở khoảng cách $d_1 = 5\text{ m}$, khi ấy mặt này là mặt phẳng vì $d = 5\text{ m}$. Lúc này đối với ảnh thứ hai ta có:
$$\frac{1}{d} - \frac{1}{d_2} = D' = 2D + \frac{2}{R} \quad (2), \qquad D = (n - 1)\left(\frac{1}{R} + \frac{1}{r}\right) = \frac{n - 1}{R} \quad (3)$$
(mặt trước là mặt phẳng nên $\dfrac{1}{r} = 0$). Từ $(1), (2), (3)$, thay số ($d = 5\text{ m}; d_2 = \dfrac{5}{7}\text{ m}; d_3 = 2{,}5\text{ m}$), ta được $n = 1{,}5$.

Nếu giả thiết là sau khi phản xạ trên mặt trước của kính ảnh nằm ở khoảng cách $\dfrac{5}{7}\text{ m}$, thì tính toán tương tự ta lại tìm được $n = 0{,}75$: vô lí. Vậy $n = 1{,}5$.

*Nhận xét (Mai Anh): Hai bạn Kiều Ngọc Thanh (Vĩnh Phúc) và Nguyễn Thanh Tùng (Nghệ An) có lời giải đầy đủ và đúng.*
