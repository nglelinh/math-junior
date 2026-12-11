---
layout: thtt_article
title: "Giải bài kì trước (Các bài T1/257 – T10/257 và L1/257 – L2/257)"
slug: "05-giai-bai-ky-truoc-257"
section: "Giải bài kì trước"
author: "Ban Biên tập THTT"
issue: 261
month: "03"
year: 1999
magazine_pages: "4–11"
pages: "4–11"
lang: vi
permalink: /thtt/261/05-giai-bai-ky-truoc-257/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/261/photos/banner-giai-bai-ki-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kì trước">
</figure>

## Bài T1/257

**Đề bài.** Cho số $A = \overline{\underbrace{100\ldots 0}_{2000\text{ chữ số }0}\underbrace{100\ldots 0}_{1999\text{ chữ số }0}x5}$. Tìm tất cả các chữ số $x$ để $A$ chia hết cho $37$.

**Lời giải.**
$$A = 10^{4002} + 10^{2001} + \overline{x5} = (10^3)^{1334} + (10^3)^{667} + \overline{x5}.$$

Mặt khác: $10^3 = 999 + 1 = 37 \times 27 + 1 \equiv 1 \pmod{37}$.

Từ đó $A \equiv \overline{x7} \pmod{37} \Rightarrow x = 3$. Lúc đó $A \vdots 37$.

**Nhận xét.**
1. Rất nhiều bạn đọc đã gửi lời giải đến. Hầu hết các lời giải đều tốt.
2. Một số ít bạn đã phát biểu và giải bài toán tổng quát nhưng tầm thường.

*TỐ NGUYÊN*

---

## Bài T2/257

**Đề bài.** Xác định các số thực $a, b, c$ sao cho phương trình $ax^2 + bx + c = 0$ có hai nghiệm thuộc đoạn $[0; 1]$. Hãy tìm giá trị lớn nhất của biểu thức:
$$P = \frac{(a - b)(2a - b)}{a(a - b + c)}.$$

**Lời giải** *(của nhiều bạn)*. Gọi 2 nghiệm của phương trình đã cho là $x_1, x_2$; theo định lí Viet ta có:
$$x_1 + x_2 = -\frac{b}{a} \quad \text{và} \quad x_1 x_2 = \frac{c}{a}.$$

Do đó:
$$P = \left(1 - \frac{b}{a}\right)\left(2 - \frac{b}{a}\right) : \left(1 - \frac{b}{a} + \frac{c}{a}\right) = \frac{(1 + x_1 + x_2)(2 + x_1 + x_2)}{1 + x_1 + x_2 + x_1x_2} = 2 + \frac{x_1^2 + x_2^2 + x_1 + x_2}{1 + x_1 + x_2 + x_1x_2}. \tag{1}$$

Không mất tổng quát, giả sử $x_1 \le x_2$. Khi đó từ giả thiết $x_1, x_2 \in [0; 1]$ suy ra:
$$x_1^2 \le x_1 x_2 \le x_2^2 \le 1 \quad \text{và} \quad 1 + x_1 + x_2 + x_1 x_2 > 0.$$

Dẫn tới:
$$\frac{x_1^2 + x_2^2 + x_1 + x_2}{1 + x_1 + x_2 + x_1 x_2} \le \frac{x_1 x_2 + 1 + x_1 + x_2}{1 + x_1 + x_2 + x_1 x_2} = 1.$$

Do vậy, từ $(1)$ ta được: $P \le 3$ $(2)$.

Dễ thấy, khi $a = c = -\dfrac{b}{2} \ne 0$ (lúc đó phương trình có nghiệm kép $x = 1$) thì $P = 3$. Kết hợp với $(2)$ suy ra: $\max P = 3$.

**Nhận xét.**
1. Tòa soạn đã nhận được lời giải của 76 bạn gửi tới. Trong số đó có 5 bạn cho lời giải sai do một trong các nguyên nhân sau: hiểu chưa đúng về giá trị lớn nhất của một biểu thức; vận dụng không đúng các kết quả liên quan tới tam thức bậc 2 (là các kiến thức của bậc THCS).
2. Nhiều bạn cho lời giải quá rườm rà do không biết sử dụng định lí Viet để biến đổi $P$ thành biểu thức của các biến $x_1, x_2$.
3. Bạn *Vũ Quốc Mỹ* (8H, THCS Trưng Vương – Hà Nội) có nhận xét đúng rằng, ngoài giá trị lớn nhất, ta còn có thể tìm được giá trị nhỏ nhất của $P$. Cụ thể: xuất phát từ $(1)$ và $\dfrac{x_1^2 + x_2^2 + x_1 + x_2}{1 + x_1 + x_2 + x_1 x_2} \ge 0$, ta sẽ có $P \ge 2$ và $P = 2 \Leftrightarrow x_1 = x_2 = 0 \Leftrightarrow b = c = 0$. Từ đó: $\min P = 2$.

*NGUYỄN KHẮC MINH*

---

## Bài T3/257

**Đề bài.** Giải hệ phương trình:
$$\begin{cases} x^2 + 3y = 9 \\ y^4 + 4(2x - 3)y^2 - 48y - 48x + 155 = 0. \end{cases}$$

**Lời giải.** Hệ tương đương với:
$$\begin{aligned}
&\begin{cases} x^2 = 9 - 3y \\ y^4 + 8y^2 x + 16(9 - 3y) - 12(y^2 + 4x) + 11 = 0 \end{cases} \\
\Leftrightarrow &\begin{cases} x^2 = 9 - 3y \\ (y^2 + 4x)^2 - 12(y^2 + 4x) + 11 = 0 \end{cases} \\
\Leftrightarrow &\begin{cases} x^2 = 9 - 3y \\ \left[\begin{array}{l} y^2 + 4x = 1 \\ y^2 + 4x = 11 \end{array}\right. \end{cases}
\Leftrightarrow \left[\begin{array}{ll}
\begin{cases} x^2 = 9 - 3y \\ y^2 + 4x = 1 \end{cases} & \text{(I)} \\
\begin{cases} x^2 = 9 - 3y \\ y^2 + 4x = 11. \end{cases} & \text{(II)}
\end{array}\right.
\end{aligned}$$

**Giải (I):**
$$\begin{aligned}
&\begin{cases} \dfrac{y^2}{4} = \dfrac{1}{4} - x \\ 9 - 3y + \dfrac{y^2}{4} = x^2 - x + \dfrac{1}{4} \end{cases}
\Leftrightarrow \begin{cases} \dfrac{y^2}{4} = \dfrac{1}{4} - x \\ \left(3 - \dfrac{y}{2}\right)^2 = \left(x - \dfrac{1}{2}\right)^2 \end{cases} \\
\Leftrightarrow &\begin{cases} \dfrac{y^2}{4} = \dfrac{1}{4} - x \\ \left[\begin{array}{l} 2x + y = 7 \\ 2x - y = -5 \end{array}\right. \end{cases}
\Leftrightarrow \left[\begin{array}{l}
\begin{cases} y = 7 - 2x \\ (7 - 2x)^2 = 1 - 4x \end{cases} \\
\begin{cases} y = 2x + 5 \\ (2x + 5)^2 = 1 - 4x \end{cases}
\end{array}\right. \\
\Leftrightarrow &\left[\begin{array}{l}
\begin{cases} y = 7 - 2x \\ x^2 - 6x + 12 = 0 \end{cases} \\
\begin{cases} y = 2x + 5 \\ x^2 + 6x + 6 = 0 \end{cases}
\end{array}\right.
\Leftrightarrow \left[\begin{array}{ll}
\begin{cases} x = -3 + \sqrt{3} \\ y = 2\sqrt{3} - 1 \end{cases} & (1) \\
\begin{cases} x = -3 - \sqrt{3} \\ y = -2\sqrt{3} - 1. \end{cases} & (2)
\end{array}\right.
\end{aligned}$$

**Giải (II):**
$$\begin{aligned}
&\begin{cases} 2x^2 = 18 - 6y \\ y^2 + 4x = 11 \end{cases}
\Leftrightarrow \begin{cases} y^2 + 4x = 11 \\ 2x^2 - 4x + 2 = y^2 - 6y + 9 \end{cases} \\
\Leftrightarrow &\begin{cases} y^2 + 4x = 11 \\ 2(x - 1)^2 = (y - 3)^2 \end{cases}
\Leftrightarrow \begin{cases} y^2 + 4x = 11 \\ \left[\begin{array}{l} \sqrt{2}(x - 1) = y - 3 \\ \sqrt{2}(x - 1) = 3 - y \end{array}\right. \end{cases} \\
\Leftrightarrow &\left[\begin{array}{l}
\begin{cases} y = \sqrt{2}x + 3 - \sqrt{2} \\ x^2 + 3\sqrt{2}x - 3\sqrt{2} = 0 \end{cases} \\
\begin{cases} y = -\sqrt{2}x + 3 + \sqrt{2} \\ x^2 - 3\sqrt{2}x + 3\sqrt{2} = 0 \end{cases}
\end{array}\right.
\Leftrightarrow \left[\begin{array}{ll}
\begin{cases} x = \dfrac{1}{2}(-3\sqrt{2} + \sqrt{6} + 2\sqrt{3}) \\ y = \sqrt{3} + \sqrt{6} - \sqrt{2} \end{cases} & (3) \\
\begin{cases} x = \dfrac{1}{2}(-3\sqrt{2} - \sqrt{6} - 2\sqrt{3}) \\ y = -\sqrt{3} - \sqrt{6} - \sqrt{2} \end{cases} & (4) \\
\begin{cases} x = \dfrac{1}{2}(3\sqrt{2} + \sqrt{6} - 2\sqrt{3}) \\ y = \sqrt{6} + \sqrt{2} - \sqrt{3} \end{cases} & (5) \\
\begin{cases} x = \dfrac{1}{2}(3\sqrt{2} - \sqrt{6} + 2\sqrt{3}) \\ y = \sqrt{3} + \sqrt{2} - \sqrt{6}. \end{cases} & (6)
\end{array}\right.
\end{aligned}$$

**Tóm lại:** Hệ có 6 nghiệm, gồm 2 nghiệm $(1), (2)$ của (I) và 4 nghiệm $(3), (4), (5), (6)$ của (II) như đã tìm ra ở trên.

**Nhận xét.**
1. Nhiều bạn biến đổi sai nên dẫn đến số nghiệm nhiều hơn hoặc ít hơn; một số bạn chưa rút gọn tốt căn thức nên kết quả còn cồng kềnh.
2. Các bạn có lời giải tốt và gọn hơn tiêu biểu gồm: *Chu Tiến Dũng* (Sơn La), *Đặng Ngọc Dương* (Bắc Giang), *Trần Minh Tùng* (Đồng Tháp), *Lê Anh Vũ* (Đà Nẵng), *Trần Trung Duy* và *Hà Nguyên Vũ* (Khánh Hòa), *Lê Thanh Hùng* (Hà Tĩnh), *Lê Kim Ngân* (TP Hồ Chí Minh), *Nguyễn Hoàng Thạch*, *Nguyễn Hạnh Trang* (Hà Nội), *Trần Quốc Việt* (Nam Định), cùng nhiều bạn học sinh THCS ở các tỉnh thành khác.

*LÊ THỐNG NHẤT*

---

## Bài T4/257

**Đề bài.** Cho $ABCD$ là tứ giác nội tiếp và $P$ là giao điểm của $AD$ và $BC$; $Q$ là giao điểm của $AB$ và $CD$. Tia phân giác góc $\angle AQD$ cắt $PD, PC$ theo thứ tự ở $M, N$. Trên đường trung bình $EF$ của $\triangle PMN$ ($E \in PM$) lấy điểm $O$ sao cho $EO = 2OF$. Đường thẳng vuông góc với $PC$ tại $F$ cắt tia phân giác góc $P$ tại $K$. Chứng minh $OK \perp NE$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/261/figures/fig-t4-257.svg' | relative_url }}" alt="Hình vẽ bài T4/257">
  <figcaption>Hình vẽ minh họa bài T4/257</figcaption>
</figure>

**Lời giải.** Giả sử phân giác góc $P$ cắt $MN$ tại $H$ và cắt $EF$ tại $I$. Đường thẳng $OK$ cắt $EN$ tại $J$ (xem hình). Do tứ giác $ABCD$ nội tiếp đường tròn nên:
$$\angle PMQ = \angle MDQ + \angle MQD = \angle CBQ + \angle NQB = \angle PNM \Rightarrow \triangle PMN \text{ cân tại } P.$$

Gọi $G$ và $K$ tương ứng là trọng tâm và tâm đường tròn ngoại tiếp $\triangle PMN$ (ta đã đưa về bài toán T4/219 THTT tháng 9/1995). Có nhiều cách chứng minh bài này.

**Cách 1.** Do $\dfrac{FO}{FE} = \dfrac{1}{3} = \dfrac{FG}{FM}$ nên $OG \parallel EM$. Vì $EK \perp PM \Rightarrow EK \perp OG$ $(1)$. Mặt khác $PG \perp EF$ $(2)$. Từ $(1)$ và $(2)$ suy ra $K$ là trực tâm $\triangle EGO \Rightarrow OK \perp EN$ (đpcm).

**Cách 2.** Dễ thấy hai tam giác vuông $PEK$ và $POE$ đồng dạng $\Rightarrow \dfrac{EK}{EP} = \dfrac{IE}{IP} \Rightarrow \dfrac{EK}{EP} = \dfrac{4IE}{4IP} = \dfrac{3EO}{3PG} = \dfrac{EO}{PG} \Rightarrow \dfrac{EK}{EO} = \dfrac{PE}{PG}$ $(3)$.

Từ đó và từ $\angle KEO = \angle EPG$ suy ra $\triangle PEG \sim \triangle EKO \Rightarrow \angle EGP = \angle KOE \Rightarrow$ tứ giác $GOIJ$ nội tiếp đường tròn, mà $GI \perp OI \Rightarrow GJ \perp OJ$ (đpcm).

**Nhận xét.** Nhiều bạn chứng minh dài dòng. Các bạn tiêu biểu đã đưa ra ít nhất 2 cách chứng minh gồm: *Triệu Anh Tuấn* (Phú Thọ), *Nguyễn Thành Long* (Hà Tây), *Đinh Thanh Hiện*, *Trần Quốc Việt* (Nam Định), *Nguyễn Tuấn Dương*, *Lê Đình Tiến*, *Vũ Thành Long* (Hải Dương), *Đỗ Mạnh Cường*, *Nguyễn Việt Hà* (Thanh Hóa), *Hoàng Ngọc Tùng*, *Hoàng Tuấn Nhã* (Quảng Bình), *Vũ Thành Trung* (Quảng Ngãi).

*VIỆT HẢI*

---

## Bài T5/257

**Đề bài.** Cho tứ giác $ABCD$ nội tiếp trong đường tròn tâm $O$, bán kính $R = \sqrt{5}$, có hai đường chéo $AC, BD$ vuông góc với nhau tại $I$, $OI = 1$. Gọi $S$ là diện tích $\triangle ICD$. Chứng minh rằng $1 \le S \le 4$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/261/figures/fig-t5-257.svg' | relative_url }}" alt="Hình vẽ bài T5/257">
  <figcaption>Hình vẽ minh họa bài T5/257</figcaption>
</figure>

**Lời giải.** Gọi $AE$ là đường kính của $(O)$. Ta có $BD \parallel CE$ nên $BC = DE$. Suy ra:
$$IA^2 + IB^2 + IC^2 + ID^2 = AD^2 + BC^2 = AD^2 + DE^2 = AE^2 = 20. \tag{1}$$

Mặt khác $IA \cdot IC = IB \cdot ID = R^2 - OI^2 = 4$ nên:
$$IA = \frac{4}{IC}, \qquad IB = \frac{4}{ID}. \tag{2}$$

Thay $(2)$ vào $(1)$, ta được:
$$20 = (IC^2 + ID^2)\left(1 + \frac{16}{IC^2 \cdot ID^2}\right) \ge 2IC \cdot ID \left(1 + \frac{16}{IC^2 \cdot ID^2}\right) = 4S\left(1 + \frac{16}{4S^2}\right) = 4S + \frac{16}{S}.$$

Do đó $20 \ge 4S + \dfrac{16}{S}$. Suy ra $S^2 - 5S + 4 \le 0$ hay $1 \le S \le 4$. Có $S = 1$ khi $IC = ID = \sqrt{2}$ và $S = 4$ khi $IC = ID = 2\sqrt{2}$.

**Nhận xét.** Các bạn giải tốt bài này tiêu biểu gồm: *Trần Mạnh Hà*, *Nguyễn Thị Hồng Phương* (Vĩnh Phúc), *Đặng Ngọc Dương* (Bắc Giang), *Nguyễn Thế Thủy* (Bắc Ninh), *Vũ Ngọc Doanh* (Hà Tây), *Nguyễn Hoàng Hưng*, *Vũ Thành Nam* (Hải Phòng), *Ngô Xuân Bách*, *Lê Đình Tiến*, *Nguyễn Đức Cương* (Hải Dương), *Nguyễn Hoàng Thạch* (Hà Nội), *Trần Quốc Việt*, *Đinh Thanh Hiện* (Nam Định), *Mai Văn Hà* (Thanh Hóa), *Trần Huy Lập* (Thừa Thiên – Huế), *Hồ Từ Thuấn* (Quảng Ngãi), *Trần Trung Duy* (Khánh Hòa), cùng nhiều bạn khác.

*VŨ KIM THỦY*

---

## Bài T6/257

**Đề bài.** Cho các số dương $a_1, a_2, \dots, a_n$ ($n \ge 2$). Chứng minh rằng với mọi $k \in \mathbb{N}^*$ ta có:
$$\frac{a_1^{2^k}}{(a_1 + a_2)(a_1^2 + a_2^2)\dots(a_1^{2^{k-1}} + a_2^{2^{k-1}})} + \dots + \frac{a_i^{2^k}}{(a_i + a_{i+1})(a_i^2 + a_{i+1}^2)\dots(a_i^{2^{k-1}} + a_{i+1}^{2^{k-1}})} + \dots + \frac{a_n^{2^k}}{(a_n + a_1)(a_n^2 + a_1^2)\dots(a_n^{2^{k-1}} + a_1^{2^{k-1}})} \ge \frac{a_1 + a_2 + \dots + a_n}{2^k}.$$
Đẳng thức xảy ra khi nào?

**Lời giải** *(của các bạn Nguyễn Hải Yến, 12A, PTTH chuyên Vĩnh Phúc và Nguyễn Hữu Quang, 12B, PTTH Nguyễn Gia Thiều, Gia Lâm, Hà Nội)*.

Đặt vế trái của BĐT cần chứng minh là $P$ và đặt:
$$Q = \frac{a_2^{2^k}}{(a_1 + a_2)\dots(a_1^{2^{k-1}} + a_2^{2^{k-1}})} + \dots + \frac{a_1^{2^k}}{(a_n + a_1)(a_n^2 + a_1^2)\dots(a_n^{2^{k-1}} + a_1^{2^{k-1}})}.$$

Dễ dàng thấy rằng:
$$P - Q = (a_1 - a_2) + (a_2 - a_3) + \dots + (a_n - a_1) = 0$$
do đó $P = Q$, thành thử:
$$2P = P + Q = \frac{a_1^{2^k} + a_2^{2^k}}{(a_1 + a_2)(a_1^2 + a_2^2)\dots(a_1^{2^{k-1}} + a_2^{2^{k-1}})} + \dots + \frac{a_i^{2^k} + a_{i+1}^{2^k}}{(a_i + a_{i+1})(a_i^2 + a_{i+1}^2)\dots(a_i^{2^{k-1}} + a_{i+1}^{2^{k-1}})} + \dots + \frac{a_n^{2^k} + a_1^{2^k}}{(a_n + a_1)(a_n^2 + a_1^2)\dots(a_n^{2^{k-1}} + a_1^{2^{k-1}})}.$$

Ta có:
$$\begin{cases}
2(a_1^2 + a_2^2) \ge (a_1 + a_2)^2 \\
2(a_1^4 + a_2^4) \ge (a_1^2 + a_2^2)^2 \\
\dots \\
2(a_1^{2^k} + a_2^{2^k}) \ge (a_1^{2^{k-1}} + a_2^{2^{k-1}})^2.
\end{cases} \tag{I}$$

Nhân các bất đẳng thức trên vế với vế ta được:
$$a_1^{2^k} + a_2^{2^k} \ge \frac{1}{2^k}(a_1 + a_2)^2(a_1^2 + a_2^2)\dots(a_1^{2^{k-1}} + a_2^{2^{k-1}})$$
$$\Rightarrow \frac{a_1^{2^k} + a_2^{2^k}}{(a_1 + a_2)(a_1^2 + a_2^2)\dots(a_1^{2^{k-1}} + a_2^{2^{k-1}})} \ge \frac{a_1 + a_2}{2^k}.$$

Tương tự với các số hạng khác của tổng $P + Q$ ta được:
$$2P = P + Q \ge \frac{a_1 + a_2}{2^k} + \frac{a_2 + a_3}{2^k} + \dots + \frac{a_n + a_1}{2^k} \Rightarrow P \ge \frac{a_1 + \dots + a_n}{2^k}.$$

Dấu đẳng thức xảy ra khi và chỉ khi xảy ra đồng thời các dấu đẳng thức ở $(I)$ tức là khi và chỉ khi $a_1 = a_2 = \dots = a_n$.

**Nhận xét.** Có vài trăm bạn tham gia giải bài toán này và tất cả đều làm đúng. Các bạn có lời giải tốt tiêu biểu: *Vũ Anh Hải* (Hà Giang), *Trần Trung Duy* (Khánh Hòa), *Tô Thị Kim Phượng* (Đà Nẵng), *Trần Ngọc Đức* (Hưng Yên), *Phan Thanh Trung* (Nghệ An), *Nguyễn Đức Hạnh* (Thái Nguyên), *Hoàng Phi Dũng* (Kon Tum), *Nguyễn Hoài Vũ* (Vĩnh Phúc), *Nguyễn Trung Hòa* (Thừa Thiên – Huế), *Phạm Hồng Quân* (Hải Dương)... Bạn *Đinh Khánh Quỳnh* (12A, PTTH Phan Chu Trinh) nhận xét rằng bài toán này là sự tổng quát của bài T2/195 (9/1993).

*ĐẶNG HÙNG THẮNG*

---

## Bài T7/257

**Đề bài.** Cho số thực $a > 1$. Dãy số $\{u_n\}_{n=1}^{\infty}$ được xác định bởi:
$$u_1 = a \quad \text{và} \quad u_{n+1} = u_n^2 - u_n + 1, \quad \forall n \in \mathbb{N}^*.$$
Hãy tính $\lim_{n \to +\infty}\left(\dfrac{1}{u_1} + \dfrac{1}{u_2} + \dots + \dfrac{1}{u_n}\right)$.

**Lời giải** *(của đa số các bạn)*. Do $a > 1$, $u_{n+1} = u_n + (u_n - 1)^2\ \forall n \in \mathbb{N}^*$, chứng minh bằng quy nạp theo $n = 1, 2, 3, \dots$ ta có:
$$1 < a = u_1 < u_2 < u_3 < \dots$$

Mặt khác do phương trình $u = u + (u - 1)^2$ không có nghiệm $u > 1$ ($u = 1$ là nghiệm duy nhất) nên:
$$\lim_{n \to +\infty} u_n = +\infty. \tag{1}$$

Từ $u_{i+1} = u_i^2 - u_i + 1$ suy ra $u_{i+1} - 1 = u_i(u_i - 1)$, suy ra tiếp:
$$\frac{1}{u_{i+1} - 1} = \frac{1}{u_i - 1} - \frac{1}{u_i}, \quad \text{tức là } \frac{1}{u_i} = \frac{1}{u_i - 1} - \frac{1}{u_{i+1} - 1}.$$

Hệ quả:
$$\sum_{i=1}^{n} \frac{1}{u_i} = \frac{1}{u_1 - 1} - \frac{1}{u_{n+1} - 1} = \frac{1}{a - 1} - \frac{1}{u_{n+1} - 1}. \tag{2}$$

Từ $(1)$ và $(2)$ ta có:
$$\lim_{n \to +\infty} \sum_{i=1}^{n} \frac{1}{u_i} = \frac{1}{a - 1}.$$

**Nhận xét.**
1. Đa số trong hơn 200 bạn gửi lời giải tới Tòa soạn giải đúng. Biểu dương các bạn đang học lớp 10 đã giải tốt bài toán này, tiêu biểu: *Triệu Thanh Hải* (Yên Bái), *Nguyễn Mạnh Thắng*, *Ngô Quốc Anh* (ĐHQG Hà Nội), *Nguyễn Thanh Hải* (Hải Dương), *Nguyễn Trọng Dũng* (Hải Phòng), *Trần Mạnh Hùng*, *Trần Lê Minh* (Thanh Hóa), *Nguyễn Đức Trường* (ĐHSP Vinh), *Trần Việt Anh* (Quảng Trị), *Nguyễn Dư Thái* (Thừa Thiên – Huế), *Phạm Tuấn Anh*, *Lương Thế Nhân* (ĐHQG TP Hồ Chí Minh).
2. Bằng việc thay liên tiếp $u_{n+1} = 1 + (u_n - 1)u_n = 1 + (u_{n-1} - 1)u_{n-1}u_n = \dots$, ta thấy dãy số $\{u_n\}_{n=1}^\infty$ còn có thể được xác định dưới dạng: $u_1 = a$ và $u_{n+1} = 1 + (u_1 - 1)u_1 u_2 \dots u_n$, $\forall n \in \mathbb{N}^*$. Từ đây ta thấy ngay $u_{n+1} \ge 1 + (a - 1)a^n$, $\forall n \ge 1$, cho một chứng minh khác cho kết luận $\lim_{n\to+\infty} u_n = +\infty$. Hoan nghênh bạn *Nguyễn Thị Bích Thủy* ($11A_1$, THCB Sơn Tây, Hà Tây) đã nhấn mạnh kết quả này.
3. Hai bạn *Trần Lê Minh* ($10E_3$, THCB Đào Duy Từ) và *Phan Văn Tiến* (10T, PTTH Lam Sơn, Thanh Hóa) đã chỉ ra hai bài toán tương tự rất tốt để rèn luyện thêm:
   - **Bài 1.** Cho $u_1 = a > 0$, $u_{n+1} = u_n^2 + u_n$, $\forall n = 1, 2, 3, \dots$ Tính $\lim_{n \to +\infty}\left(\dfrac{1}{1 + u_1} + \dfrac{1}{1 + u_2} + \dots + \dfrac{1}{1 + u_n}\right)$.
   - **Bài 2.** Cho $u_1 = 3$, $u_{n+1} = u_n^2 - 3u_n + 4$, $\forall n = 1, 2, 3, \dots$ Chứng minh $u_1 < u_2 < u_3 < \dots$, $\lim_{n \to +\infty} u_n = +\infty$ và tính $\lim_{n \to +\infty}\left(\dfrac{1}{u_1 - 1} + \dfrac{1}{u_2 - 1} + \dots + \dfrac{1}{u_n - 1}\right)$.

*NGUYỄN MINH ĐỨC*

---

## Bài T8/257

**Đề bài.** Cho hai phương trình:
$$\cos 2x + a\cos x + 2 = 0, \qquad \cos 2x + b\cos x + 2 = 0.$$
Giả sử mỗi phương trình đều có 4 nghiệm phân biệt thuộc khoảng $(0, 2\pi)$. Chứng minh rằng phương trình:
$$\cos 2x + (a + b)\cos x + 5 = 0$$
vô nghiệm.

**Lời giải** *(của đa số các bạn)*. Vì phương trình $\cos 2x + a\cos x + 2 = 0$ có 4 nghiệm phân biệt thuộc $(0, 2\pi)$ nên phương trình $f(t) = 2t^2 + at + 1 = 0$ có 2 nghiệm phân biệt $t_1, t_2$ thỏa mãn điều kiện $-1 < t_1 < t_2 < 1$. Tương tự, phương trình $g(t) = 2t^2 + bt + 1 = 0$ có 2 nghiệm phân biệt $t_3, t_4$ thỏa mãn điều kiện $-1 < t_3 < t_4 < 1$. Theo định lí thuận về dấu của tam thức bậc hai thì:
$$\begin{cases} f(1) > 0 \\ f(-1) > 0 \\ g(1) > 0 \\ g(-1) > 0 \end{cases} \Leftrightarrow \begin{cases} -3 < a < 3 \\ -3 < b < 3. \end{cases} \tag{*}$$

Phương trình $\cos 2x + (a + b)\cos x + 5 = 0$ $(**)$ có thể đưa về hệ sau:
$$\begin{cases} F(t) = 2t^2 + (a + b)t + 4 = 0 \\ |t| < 1. \end{cases} \tag{***}$$

Nếu $\Delta < 0$ thì $(**)$ vô nghiệm. Nếu $\Delta \ge 0$ thì từ $(*)$ có $F(-1) > 0$ và $F(1) > 0$ nên $\pm 1$ nằm ngoài khoảng hai nghiệm của $F(t) = 0$. Trường hợp $t', t'' \in (-1, 1)$ không xảy ra vì $t' t'' = 2$. Các trường hợp còn lại không thỏa mãn $|t| < 1$ nên $(**)$ vô nghiệm.

**Nhận xét.** Bạn *Nguyễn Đình Quân* (12A1 Phan Bội Châu, Nghệ An) có nêu cách kiểm tra trực tiếp hệ $(***)$ vô nghiệm bằng phương pháp phản chứng.

*NGUYỄN VĂN MẬU*

---

## Bài T9/257

**Đề bài.** Chứng minh rằng trong một tam giác vuông, hai đường trung tuyến thuộc hai cạnh góc vuông cắt nhau theo một góc nhọn có cosin không nhỏ hơn $0,8$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/261/figures/fig-t9-257.svg' | relative_url }}" alt="Hình vẽ bài T9/257">
  <figcaption>Hình vẽ minh họa bài T9/257</figcaption>
</figure>

**Lời giải 1** *(dựa theo Nguyễn Tuấn Dương, 9A, PTCS Nguyễn Trãi, Hải Dương)*. Giả sử tam giác $ABC$ vuông ở $C$, có độ dài các cạnh $CA = a$, $CB = b$ và hai đường trung tuyến $AD, BE$ cắt nhau ở $G$. Góc nhọn $\theta$ tạo bởi hai đường trung tuyến đó là góc $\angle EGA$ (hoặc $\angle BGD$) được xác định bởi hệ thức (định lí Hàm số cosin):
$$\cos\theta = \frac{GA^2 + GE^2 - AE^2}{2GA \cdot GE},$$
trong đó:
$$GA = \frac{2}{3}AD = \frac{2}{3}\sqrt{a^2 + \frac{b^2}{4}}, \qquad GE = \frac{1}{3}BE = \frac{1}{3}\sqrt{b^2 + \frac{a^2}{4}}, \qquad AE = \frac{a}{2}.$$

Thay vào hệ thức trên, ta được:
$$\cos\theta = \frac{2(a^2 + b^2)}{\sqrt{(4a^2 + b^2)(a^2 + 4b^2)}}. \tag{1}$$

Mặt khác, theo bất đẳng thức Côsi thì:
$$2\sqrt{(4a^2 + b^2)(a^2 + 4b^2)} \le (4a^2 + b^2) + (a^2 + 4b^2) = 5(a^2 + b^2). \tag{2}$$

Từ $(1)$ và $(2)$, ta được:
$$\cos\theta \ge \frac{4}{5} = 0,8 \quad (\text{đpcm}).$$

Dấu $=$ xảy ra khi và chỉ khi $4a^2 + b^2 = a^2 + 4b^2$, nghĩa là $a = b$ và $\triangle ABC$ là vuông cân.

**Lời giải 2** *(dựa theo Trần Văn Cường, $11A_4$, PTTH Đông Hà, Quảng Trị và một số bạn khác)*. Chọn đỉnh góc vuông $C$ của tam giác $ABC$ làm gốc tọa độ của hệ tọa độ vuông góc $Oxy$, $A \in Ox$, $B \in Oy$ (hình vẽ trên).

Trong hệ tọa độ này: $C(0, 0)$, $A(a, 0)$, $B(0, b)$, $D\left(0, \dfrac{b}{2}\right)$, $E\left(\dfrac{a}{2}, 0\right)$ và $G\left(\dfrac{a}{3}, \dfrac{b}{3}\right)$.

Từ đó ta được $\overrightarrow{GE}\left(\dfrac{a}{6}, -\dfrac{b}{3}\right)$, $\overrightarrow{GA}\left(\dfrac{2a}{3}, -\dfrac{b}{3}\right)$ và:
$$GE = \sqrt{\left(\frac{a}{6}\right)^2 + \left(-\frac{b}{3}\right)^2} = \frac{\sqrt{a^2 + 4b^2}}{6}, \qquad GA = \sqrt{\left(\frac{2a}{3}\right)^2 + \left(-\frac{b}{3}\right)^2} = \frac{\sqrt{4a^2 + b^2}}{3},$$
$$\overrightarrow{GE} \cdot \overrightarrow{GA} = \left(\frac{a}{6}\right)\left(\frac{2a}{3}\right) + \left(-\frac{b}{3}\right)\left(-\frac{b}{3}\right) = \frac{a^2 + b^2}{9},$$
$$\cos\theta = \frac{\overrightarrow{GE} \cdot \overrightarrow{GA}}{GE \cdot GA} = \frac{2(a^2 + b^2)}{\sqrt{(a^2 + 4b^2)(4a^2 + b^2)}}.$$

Sau đó, cũng sử dụng BĐT $(2)$ ở trên thì được kết quả cần tìm.

**Lời giải 3** *(dựa theo Trần Văn Hà, 11CT, PTNK Trần Phú, Hải Phòng và một số bạn khác)*. Góc nhọn $\theta$ tạo bởi hai đường trung tuyến $AD$ và $BE$ cũng là góc của hai vectơ $\overrightarrow{BE}$ và $\overrightarrow{DA}$. Với hình vẽ và kí hiệu như trên thì:
$$\cos\theta = \frac{\overrightarrow{BE} \cdot \overrightarrow{DA}}{BE \cdot DA} = \frac{(\overrightarrow{BC} + \overrightarrow{BA})(\overrightarrow{BA} + \overrightarrow{CA})}{4BE \cdot AD} = \frac{\overrightarrow{BC}\cdot\overrightarrow{BA} + \overrightarrow{BA}\cdot\overrightarrow{CA} + \overrightarrow{BA}^2}{4AD \cdot BE} = \frac{AB^2}{2AD \cdot BE}. \tag{i}$$

Mặt khác:
$$2AD \cdot BE \le AD^2 + BE^2 = \frac{1}{2}\left[\left(AB^2 + AC^2 - \frac{1}{2}BC^2\right) + \left(BC^2 + BA^2 - \frac{1}{2}AC^2\right)\right] = \frac{5}{4}AB^2. \tag{ii}$$

Từ $(i)$ và $(ii)$ ta được: $\cos\theta \ge \dfrac{4AB^2}{5AB^2} = 0,8$ (đpcm). Dấu đẳng thức đạt được khi và chỉ khi $AD = BE$, tức tam giác $ABC$ vuông cân ở $C$.

**Nhận xét.**
1. Tòa soạn nhận được gần 600 lời giải gửi đến. Các bạn có lời giải tốt tiêu biểu: *Ngô Quốc Anh*, *Trần Tất Đạt* (Hà Nội), *Nguyễn Tường Việt* (Hà Tây), *Doãn Hoan* (Hưng Yên), *Phạm Ngọc Toàn* (Yên Bái), *Phan Văn Sơn* (Hà Tĩnh), *Nguyễn Trung Hòa* (Thừa Thiên – Huế), *Phan Thanh Hiếu* (Khánh Hòa), *Bùi Hiếu Nghĩa* (Đồng Tháp), *Nguyễn Trung Lập*, *Đỗ Mạnh Tùng* (Vĩnh Phúc), *Phạm Hồng Quang* (Nghệ An), *Trịnh Minh Phương* (Thanh Hóa)...
2. Bạn *Trịnh Minh Phương* (10T, PTTH Lam Sơn, Thanh Hóa) đề xuất và giải đúng bài toán tổng quát hơn như sau: Hai trung tuyến $AD$ và $BE$ của một tam giác $ABC$ tạo thành một góc nhọn $\theta$ thì:
$$\cos\theta \ge \frac{4 - 5\cos C}{5 - 4\cos C}.$$
Khi $\widehat{C} = 90^\circ$, ta được kết quả như bài toán đã cho.

*NGUYỄN ĐĂNG PHÁT*

---

## Bài T10/257

**Đề bài.** Cho tứ diện $ABCD$, trọng tâm $G$. Cho $M$ là một điểm bất kì trong không gian, $N$ là điểm thỏa mãn điều kiện $MN = 4MG$. Chứng minh rằng:
$$NA + NB + NC + ND \le 2MN + MA + MB + MC + MD. \tag{*}$$
Đẳng thức xảy ra khi nào?

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/261/figures/fig-t10-257.svg' | relative_url }}" alt="Hình vẽ bài T10/257">
  <figcaption>Hình vẽ minh họa bài T10/257</figcaption>
</figure>

**Lời giải** *(dựa theo lời giải của bạn Nguyễn Hữu Hạo, $11A_1$, PTTH Nguyễn Trãi, Hải Dương)*.

**Trường hợp 1:** $M \equiv G$. Khi đó $M \equiv N$. Dễ thấy $(*)$ đúng; hơn thế, đẳng thức xảy ra.

**Trường hợp 2:** $M \not\equiv G$. Gọi $O$ là trung điểm của $MN$. Ta có:
$$\begin{cases} \overrightarrow{AN} + \overrightarrow{AM} = 2\overrightarrow{AO} \\ \overrightarrow{AN} - \overrightarrow{AM} = \overrightarrow{MN} \end{cases} \Rightarrow AN^2 - AM^2 = 2\overrightarrow{AO} \cdot \overrightarrow{MN} \Rightarrow AN - AM = \frac{2\overrightarrow{AO} \cdot \overrightarrow{MN}}{AN + AM} \Rightarrow AN - AM \le \frac{2\overrightarrow{AO} \cdot \overrightarrow{MN}}{MN}. \tag{1}$$

Tương tự như vậy, ta có:
$$BN - BM \le \frac{2\overrightarrow{BO} \cdot \overrightarrow{MN}}{MN}, \tag{2}$$
$$CN - CM \le \frac{2\overrightarrow{CO} \cdot \overrightarrow{MN}}{MN}, \tag{3}$$
$$DN - DM \le \frac{2\overrightarrow{DO} \cdot \overrightarrow{MN}}{MN}. \tag{4}$$

Từ $(1), (2), (3), (4)$ suy ra:
$$(AN + BN + CN + DN) - (AM + BM + CM + DM) \le \frac{2(\overrightarrow{AO} + \overrightarrow{BO} + \overrightarrow{CO} + \overrightarrow{DO})\cdot\overrightarrow{MN}}{MN} = \frac{2 \cdot 4\overrightarrow{GO}\cdot\overrightarrow{MN}}{MN} = \frac{2\overrightarrow{MN}^2}{MN} = 2MN.$$

Với chú ý đẳng thức không thể đồng thời xảy ra ở $(1), (2), (3), (4)$ ta có:
$$NA + NB + NC + ND < 2MN + MA + MB + MC + MD.$$

**Tóm lại:** $(*)$ đúng; đẳng thức xảy ra khi và chỉ khi $M \equiv G$.

**Nhận xét.**
1. Có 27 bạn tham gia giải bài này; các bạn có lời giải tốt tiêu biểu: *Trần Tuấn Anh* (Khánh Hòa), *Lê Hải Bình*, *Hoàng Tùng*, *Hàn Thế Anh* (Hà Nội), *Đỗ Quang Dương* (Hòa Bình)...
2. Ngoài cách giải trên, đa số các bạn cho lời giải đúng nhờ bổ đề sau: *"Cho bốn vectơ $\vec{x}, \vec{y}, \vec{z}, \vec{t}$. Khi đó: $|\vec{x} + \vec{y} + \vec{z}| + |\vec{y} + \vec{z} + \vec{t}| + |\vec{z} + \vec{t} + \vec{x}| + |\vec{t} + \vec{x} + \vec{y}| \le 2|\vec{x} + \vec{y} + \vec{z} + \vec{t}| + |\vec{x}| + |\vec{y}| + |\vec{z}| + |\vec{t}|$."*
3. Các bạn *Nguyễn Hùng Dũng* ($11A_1$, PTTCT-Tin, ĐHSP-ĐHQG Hà Nội) và *Cao Thế Thụ* ($12A_1$, PTTH chuyên Vĩnh Phúc) đã phát biểu và giải bài toán tổng quát sau: *"Cho $n$ điểm $A_1, A_2, \dots, A_n$ ($n \ge 3$). Các điểm $G, M, N$ thỏa mãn điều kiện $\sum_{1 \le i \le n}\overrightarrow{GA_i} = \vec{0}$; $\overrightarrow{MN} = n\overrightarrow{MG}$. Chứng minh rằng: $\sum_{1 \le i \le n} NA_i \le \sum_{1 \le i \le n} MA_i + (n - 2)MN$."*

*NGUYỄN MINH HÀ*

---

## Bài L1/257

**Đề bài.** Một quả cầu nhỏ khối lượng $m_1 = 200\text{g}$ trượt tự do không vận tốc ban đầu từ vị trí mà bán kính hợp với phương thẳng đứng một góc $\alpha = 60^\circ$ (vị trí $A$) bên trong một máng bán trụ nằm ngang. Biết bán kính của máng $R = 50\text{cm}$. Lấy gia tốc rơi tự do $g = 10\text{m/s}^2$. Bỏ qua ma sát.

- a) Tính vận tốc của quả cầu tại vị trí mà bán kính hợp với phương thẳng đứng góc $\varphi = 30^\circ$ (vị trí $B$).
- b) Tính phản lực của máng tác dụng lên quả cầu cũng tại vị trí $B$. Vượt qua $B$ phản lực đạt cực đại khi nào và có giá trị bằng bao nhiêu?
- c) Khi chuyển động tới vị trí $I$ (điểm tiếp xúc của máng với mặt phẳng ngang) quả cầu khối lượng $m_1$ va chạm tuyệt đối đàn hồi với quả cầu khối lượng $m_2 = m_1$ đang đứng yên, hỏi các quả cầu sẽ chuyển động thế nào sau va chạm?

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/261/figures/fig-l1-257.svg' | relative_url }}" alt="Hình vẽ bài L1/257">
  <figcaption>Hình vẽ minh họa bài L1/257</figcaption>
</figure>

**Hướng dẫn giải.**

a) Gọi $v$ là vận tốc quả cầu tại $B$, áp dụng định luật bảo toàn cơ năng ta có:
$$v = \sqrt{2gR(\cos\varphi - \cos\alpha)} \approx 1,91\text{ m/s}.$$

b) Áp dụng định luật II Niutơn tại $B$:
$$N - P\cos\varphi = \frac{m_1 v^2}{R} \Rightarrow N = m_1 g(3\cos\varphi - 2\cos\alpha) \approx 3,20\text{ N}.$$

Khi quả cầu vượt qua $B$, $\cos\varphi$ tăng, suy ra $N_{\max}$ khi $\cos\varphi = 1 \Rightarrow N_{\max} = m_1 g(3 - 2\cos\alpha) = 4\text{ N}$.

c) Vận tốc của $m_1$ ngay trước khi va chạm:
$$v_I = \sqrt{2gR(1 - \cos\alpha)} = \sqrt{5} \approx 2,2\text{ m/s}.$$

Do va chạm tuyệt đối đàn hồi ta có:
$$m_1 v_I = m_1 v_1 + m_2 v_2 \quad \text{và} \quad \frac{m_1 v_I^2}{2} = \frac{m_1 v_1^2}{2} + \frac{m_2 v_2^2}{2},$$
với $v_1$ và $v_2$ là vận tốc của $m_1$ và $m_2$ ngay sau va chạm.

Giải ra ta có $v_1 = 0$, $v_2 = v_I = \sqrt{5}\text{ m/s}$: sau va chạm, quả cầu $m_1$ dừng lại, còn quả cầu $m_2$ chuyển động đi lên dọc theo máng với vận tốc ban đầu $v_2 = \sqrt{5}\text{ m/s}$ và lên tới độ cao cực đại $h_2$ được xác định từ phương trình của định luật bảo toàn cơ năng:
$$\frac{m_2 v_2^2}{2} = m_2 g h_2 \Rightarrow h_2 = 0,25\text{ m}$$
($h_2 < R$ nên $m_2$ vẫn bám máng). Như vậy $m_2$ lên tới vị trí $A'$ đối xứng với $A$ qua $OI$. Sau đó $m_2$ lại lăn xuống tới $I$, va chạm với $m_1$ rồi dừng lại, và $m_1$ lại lên tới vị trí $A$, với quá trình lặp đi lặp lại.

**Nhận xét.** Các bạn có lời giải gọn và đầy đủ tiêu biểu: *Nguyễn Đức Tiến* (Thái Nguyên), *Phạm Quang Huy* (Quảng Ngãi), *Thái Nguyên* (Đà Nẵng), *Nguyễn Công Hưng*, *Hà Mạnh Hùng* (Vĩnh Phúc), *Đinh Văn Trung* (Đắc Lắc), *Nguyễn Văn Hòa* (Bình Thuận), *Bùi Hùng Sơn* (Hưng Yên), *Mai Thị Thu* (Thanh Hóa), *Nguyễn Khắc Chính* (Hà Tĩnh), *Nguyễn An Phú* (Kon Tum), *Lê Khắc Vinh* (Thừa Thiên – Huế), *Đàm Hữu Thu* (Phú Yên).

*MAI ANH*

---

## Bài L2/257

**Đề bài.** Cho mạch điện xoay chiều như hình vẽ. Cuộn dây thuần cảm kháng $L = \dfrac{2}{\pi}\text{ H}$; $C = \dfrac{10^{-4}}{\pi}\text{ F}$; $R = 100\ \Omega$; $U_{AB} = 100\sqrt{2}\sin 100\pi t\text{ (von)}$. Vôn kế có điện trở rất lớn. Tìm số chỉ vôn kế.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/261/figures/fig-l2-257-mach.svg' | relative_url }}" alt="Sơ đồ mạch điện bài L2/257">
  <figcaption>Sơ đồ mạch điện bài L2/257</figcaption>
</figure>

**Hướng dẫn giải.** Vì $R_V = \infty$ nên mạch điện có sơ đồ: $R \text{ nt } [L \parallel (C \text{ nt } R)]$.

Ta có $Z_L = 200\ \Omega$; $Z_C = 100\ \Omega = R$.

$i_C$ sớm pha so với $U_{MB}$ góc $\varphi_1$ mà:
$$\operatorname{tg}\varphi_1 = \frac{Z_C}{R} = 1 \Rightarrow \varphi_1 = \frac{\pi}{4}.$$

Ta có $I_C = \dfrac{U_{MB}}{Z_1}$, với $Z_1 = \sqrt{R^2 + Z_C^2} = 100\sqrt{2}\ \Omega$; $I_L = \dfrac{U_{MB}}{Z_L} = \dfrac{I_C}{\sqrt{2}}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/261/figures/fig-l2-257-vecto.svg' | relative_url }}" alt="Giản đồ vectơ bài L2/257">
  <figcaption>Giản đồ vectơ bài L2/257</figcaption>
</figure>

Vẽ giản đồ vectơ, chọn $\vec{U}_{MB}$ làm trục gốc; vẽ các vectơ $\vec{I}_C$, $\vec{I}_L$ và $\vec{I} = \vec{I}_C + \vec{I}_L$. Suy ra $\vec{I}$ trùng phương với $\vec{U}_{MB}$ và $I = I_L = \dfrac{I_C}{\sqrt{2}}$.

Vì $i$ cùng pha với $U_{MB}$ và $U_{AM}$ nên $U_{MB}$ và $U_{AM}$ cùng pha, từ đó $U_{MB} + U_{AM} = U_{AB} = 100\text{ V}$.

Mặt khác, $U_{AM} = I R$, $U_{MB} = I_L Z_L \Rightarrow U_{MB} = 200 I = 2 U_{AM}$, từ đó suy ra:
$$U_{AM} = \frac{100}{3}\text{ V} \quad \text{và} \quad U_{MB} = \frac{200}{3}\text{ V}.$$

Ta có $U_{MN}$ trễ pha góc $\dfrac{\pi}{2}$ so với $i_C$, nên $U_{MN}$ trễ pha góc $\dfrac{\pi}{2} - \dfrac{\pi}{4} = \dfrac{\pi}{4}$ so với $U_{MB}$; hơn nữa $U_{MN} = I_C \cdot Z_C = \sqrt{2} \cdot I \cdot 100$.

Từ đó $U_{MN} = U_{AM}\sqrt{2} = \dfrac{100\sqrt{2}}{3}\text{ V}$.

Vẽ vectơ $\vec{U}_{MN}$ và $\vec{U}_{AN} = \vec{U}_{AM} + \vec{U}_{MN}$. Ta có:
$$U_{AN} = \sqrt{U_{AM}^2 + U_{MN}^2 + 2U_{AM} U_{MN}\cos\frac{\pi}{4}} \Rightarrow U_{AN} = \frac{100\sqrt{5}}{3} \approx 74,5\text{ V}.$$

Vôn kế chỉ $74,5\text{ V}$.

**Nhận xét.** Các bạn có lời giải đúng và gọn tiêu biểu: *Nguyễn Thành Lập*, *Nguyễn Công Hưng*, *Lê Quốc Hưng* (Vĩnh Phúc), *Nguyễn Thành Hưng* (Thanh Hóa), *Lê Huyền Đức* (Bà Rịa – Vũng Tàu), *Thái Quang Nhật* (Bình Thuận), *Hoàng Quốc Hoa* (Phú Yên), *Đào Anh Đức*, *Nguyễn Nghĩa Lâm* (Nghệ An), *Đinh Văn Trung* (Đắc Lắc), *Đỗ Nguyễn Nam Quân* (Đà Nẵng), *Nguyễn Thị Mai* (Hà Nội), *Phan Nhật Quang* (Quảng Nam), *Bùi Xuân Hạnh* (Vĩnh Long), *Lê Công Trung* (Phú Thọ).

*MAI ANH*
