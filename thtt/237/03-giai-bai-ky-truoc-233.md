---
layout: thtt_article
title: "Giải bài kì trước (Các bài T1/233 – T10/233 và L1/233 – L2/233)"
slug: "03-giai-bai-ky-truoc-233"
section: "Giải bài kì trước"
author: "Tòa soạn Toán học và Tuổi trẻ"
issue: 237
month: "03"
year: 1997
magazine_pages: "3–9"
pages: "3–9"
lang: vi
permalink: /thtt/237/03-giai-bai-ky-truoc-233/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/237/photos/giai-bai-ky-truoc.webp' | relative_url }}" alt="Giải bài kì trước — THTT Số 237">
</figure>

## Bài T1/233

**Đề bài.** Cho dãy số nguyên $(a_n)_{n=0}^\infty$ thỏa mãn:
$$a_{n+2} + a_{n-1} = 2(a_{n+1} + a_n) \tag{1}$$
Chứng tỏ rằng tồn tại số nguyên $M$ không phụ thuộc vào $n$ sao cho $M + 4a_{n+1} a_n$ là số chính phương $\forall n \ge 0$.

**Lời giải.** Đặt $u_n = a_{n+2} - a_{n+1} - a_n$. Từ điều kiện (1) suy ra $u_n = u_{n-1} + 2a_n$.
$$\begin{aligned}
u_n^2 &= (u_{n-1} + 2a_n)^2 = u_{n-1}^2 + 4u_{n-1} a_n + 4a_n^2 \\
&= u_{n-1}^2 + 4(a_{n+1} - a_n - a_{n-1})a_n + 4a_n^2 \\
&= u_{n-1}^2 + 4a_{n+1} a_n - 4a_n a_{n-1} \\
\Rightarrow u_n^2 - 4a_{n+1} a_n &= u_{n-1}^2 - 4a_n a_{n-1}.
\end{aligned}$$

Vậy $u_n^2 - 4a_{n+1} a_n$ là hằng số (không phụ thuộc $n$). Gọi hằng số đó là $M$. Khi đó:
$$M + 4a_{n+1} a_n = u_n^2 \quad \forall n \ge 0 \quad \text{(đpcm)}.$$

**Nhận xét:** Số bạn giải bài này không nhiều. Một số bạn có lời giải tốt tiêu biểu: Nguyễn Hoàng Quân (Vĩnh Long), Trần Khoa Văn, Nguyễn Đình Quân, Nguyễn Huy Vũ (Nghệ An), Nguyễn Trọng Kiên (Nam Định), Hoàng Tùng (Bắc Ninh), Ngô Anh Viên (Bắc Giang), Trần Tất Đạt (Hà Nội), Nguyễn Kim Thắng (Hải Phòng).

*ĐẶNG HÙNG THẮNG*

## Bài T2/233

**Đề bài.** Chứng minh rằng nếu $(a + c)(a + b + c) < 0$ thì
$$(b - c)^2 > 4a(a + b + c).$$

**Lời giải** *(của Nguyễn Thị Xuân Nương, 9 Anh văn, chuyên Nguyễn Nghiêm, Đức Phổ, Quảng Ngãi)*.

- Nếu $a = 0$ thì từ $c(b + c) < 0$ suy ra $b \neq c$ và có điều phải chứng minh.
- Nếu $a \neq 0$, xét phương trình:
  $$f(x) = ax^2 + (b - c)x + a + b + c = 0.$$
  Ta có $f(0) = a + b + c$, $f(-1) = 2(a + c)$ và
  $$f(0)f(-1) = 2(a + c)(a + b + c) < 0 \quad \text{(theo giả thiết)}.$$
  Nên phương trình $f(x) = 0$ phải có hai nghiệm phân biệt. Do đó $\Delta = (b - c)^2 - 4a(a + b + c) > 0$ (đpcm).

**Nhận xét:**
1. Đa số các bạn biện luận trực tiếp từ điều kiện $(a + c)(a + b + c) < 0$ suy ra $(b - c)^2 > 4a(a + b + c)$ hơi dài dòng.
2. Các bạn có lời giải tốt tiêu biểu: Phạm Hải Trung (Hà Nội), Phạm Tuấn Ngọc (Ninh Bình), Trần Hoàng Thắng (Thanh Hóa), Phạm Tuấn Quang (Nghệ An), Đào Xuân Hoàng (Hà Tĩnh), Đặng Thị Tố Như (Quảng Bình), Lê Quang Lợi, Huỳnh Minh Sơn (Quảng Ngãi), Nguyễn Quốc Hưng (Quy Nhơn), Trần Thế Minh (Minh Hải).

*TỐ NGUYÊN*

## Bài T3/233

**Đề bài.** Các số nguyên không âm $a, b, c, d$ thỏa mãn điều kiện:
$$\begin{cases} a^2 + 2b^2 + 3c^2 + 4d^2 = 36 & (1) \\ 2a^2 + b^2 - 2d^2 = 6 & (2) \end{cases}$$
Tìm giá trị nhỏ nhất của $p = a^2 + b^2 + c^2 + d^2$.

**Lời giải** *(của nhiều bạn)*. Cộng từng vế của (1) và (2) ta có:
$$3(a^2 + b^2 + c^2 + d^2) = 42 + d^2 \Rightarrow 3p \ge 42 \Rightarrow p \ge 14.$$
Ta thấy $p = 14 \Leftrightarrow d = 0$. Với $d = 0$ thì hệ đã cho trở thành:
$$\begin{cases} a^2 + 2b^2 + 3c^2 = 36 & (1') \\ 2a^2 + b^2 = 6 & (2') \end{cases}$$
Từ $(2') \Rightarrow \begin{cases} b \text{ chẵn} \\ b < 3 \end{cases} \Rightarrow b = 0$ hoặc $b = 2$ (vì $b$ không âm).
- Nếu $b = 0$ thì $a^2 = 3$ không cho giá trị nguyên của $a$.
- Nếu $b = 2$ thì $a^2 = 1 \Leftrightarrow a = 1$ ($a$ không âm). Từ đó dễ có $c = 3$.

Vậy $p$ nhỏ nhất bằng $14$ khi $(a, b, c, d) = (1, 2, 3, 0)$.

**Nhận xét:**
1. Có $295$ bạn gửi lời giải về, trong đó có $16$ bạn giải sai vì sau khi được $p \ge 14$ lại kết luận ngay $p$ nhỏ nhất là $14 \Leftrightarrow d = 0$ (mà không chỉ ra các giá trị $a, b, c$).
2. Có $8$ bạn (tiêu biểu: Mai Thị Thu Sánh – Thanh Hóa, Nguyễn Thị Xuân Nương – Quảng Ngãi, Hoàng Tiến – Nam Định, Võ Bá Thi – Bến Tre, Phạm Tuấn Quang – Nghệ An, Võ Thị Bạch Yến – Khánh Hòa, Nguyễn Minh Kiên – Vĩnh Phúc) đã chứng minh: *"Chỉ có duy nhất một bộ số $a = 1; b = 2; c = 3; d = 0$ thỏa mãn giả thiết nên $p$ chỉ nhận một giá trị duy nhất là $14$"*. Bạn đọc nhỏ tuổi nhất tham gia giải và giải đúng là Trịnh Tuấn Anh, lớp 4G, Tiểu học Lam Sơn II, Thanh Hóa.

*LÊ THỐNG NHẤT*

## Bài T4/233

**Đề bài.** Cho $\triangle ABC$ nhọn. Gọi $(O, 1)$ là đường tròn tâm $O$, bán kính bằng $1$ ngoại tiếp $\triangle ABC$. Chứng minh rằng $a + b + c \ge abc$. Dấu "$=$" xảy ra khi nào?

**Lời giải.**

*Cách 1.* Từ $S = \dfrac{abc}{4R}$ và giả thiết $R = 1$ suy ra $abc = 4S$ (1). Mặt khác theo công thức Hêrông ta có:
$$\begin{aligned}
S^2 &= p(p - a)(p - b)(p - c) \\
&= p\sqrt{(p - a)(p - b)} \cdot \sqrt{(p - b)(p - c)} \cdot \sqrt{(p - a)(p - c)} \\
&\le p \cdot \frac{p - a + p - b}{2} \cdot \frac{p - b + p - c}{2} \cdot \frac{p - a + p - c}{2} = p \cdot \frac{abc}{8}. \tag{2}
\end{aligned}$$
Từ (1) và (2) suy ra:
$$S^2 \le p \cdot \frac{S}{2} \Rightarrow 4S \le 2p = a + b + c \Rightarrow abc \le a + b + c.$$
Dấu "$=$" xảy ra $\Leftrightarrow a = b = c$, tức $\triangle ABC$ đều.

*Cách 2.* Gọi $R, r$ lần lượt là bán kính đường tròn ngoại tiếp, nội tiếp $\triangle ABC$ và $d$ là khoảng cách giữa $2$ tâm. Theo hệ thức Ơle:
$$R^2 - d^2 = 2Rr \Rightarrow R^2 \ge 2Rr \Rightarrow r \le \frac{1}{2} \quad (\text{vì } R = 1).$$
Mặt khác $S = \dfrac{(a + b + c)r}{2} = \dfrac{abc}{4R}$, nên:
$$a + b + c = \frac{abc}{2Rr} \ge \frac{abc}{2 \cdot 1 \cdot \frac{1}{2}} = abc \quad \text{(đpcm)}.$$
Dấu "$=$" xảy ra $\Leftrightarrow \triangle ABC$ đều.

*Cách 3.* Sử dụng công thức $R \ge 2r$ mà $R = 1 \Rightarrow r \le \dfrac{1}{2}$. Mà $r = \dfrac{S}{p} \Rightarrow 2S \le p$. Do $S = \dfrac{abc}{4R} = \dfrac{abc}{4}$ suy tiếp ra $abc \le a + b + c$.

**Nhận xét:** Một số bạn đã giải đúng bài toán tổng quát hơn. Rất nhiều bạn trên khắp cả nước (Quảng Ninh, Tuyên Quang, Bắc Giang, Phú Thọ, Vĩnh Phúc, Hòa Bình, Bắc Ninh, Hà Tây, Hưng Yên, Hà Nội, Nam Định, Thanh Hóa, Nghệ An, Hà Tĩnh, Đà Nẵng, Quảng Ngãi, Khánh Hòa, Đắk Lắk, Bà Rịa – Vũng Tàu, TP HCM, Cần Thơ, An Giang, Vĩnh Long) đã gửi lời giải tốt.

*VŨ KIM THỦY*

## Bài T5/233

**Đề bài.** Cho tam giác vuông $ABC$ ($\widehat{A} = 90^\circ$), đường cao $AH$, trung tuyến $BM$ và phân giác $CD$ đồng quy tại một điểm. Chứng minh rằng:
$$\sin B = \frac{\sqrt{5} - 1}{2}.$$
Từ đó suy ra cách dựng một tam giác có tính chất nêu trên.

**Lời giải.** Gọi $O$ là giao điểm $AH, BM, CD$. Áp dụng định lí Céva ta có:
$$\frac{AD}{DB} \cdot \frac{BH}{HC} \cdot \frac{CM}{MA} = 1. \tag{1}$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/237/figures/fig-03-t5-233.svg' | relative_url }}" alt="Hình vẽ Bài T5/233 — Tam giác vuông ABC có đường cao AH, trung tuyến BM và phân giác CD đồng quy tại O">
  <figcaption>Hình vẽ Bài T5/233</figcaption>
</figure>

Do $MA = MC$ và $\dfrac{AD}{DB} = \dfrac{AC}{CB}$ (vì $\widehat{C}_1 = \widehat{C}_2$) nên thế vào (1), ta có:
$$\frac{AC}{CB} \cdot \frac{BH}{HC} = 1, \quad \text{hay } AC \cdot BH = CB \cdot HC. \tag{2}$$
Mặt khác, $CB \cdot HC = AC^2$ (vì $\widehat{A} = 90^\circ$, $\widehat{H} = 90^\circ$) nên $AC^2 = AC \cdot BH$, suy ra $AC = BH$.

Thế vào (2) rồi biến đổi đơn giản được phương trình bậc hai đối với $HC$:
$$HC^2 + BH \cdot HC - BH^2 = 0. \tag{3}$$
Tính ra $HC = 0{,}5(\sqrt{5} - 1)BH$.

Hơn nữa, $\widehat{B} = \widehat{A}_1$ (vì cùng phụ $\widehat{C}$) nên:
$$\sin B = \sin A_1 = \frac{HC}{CA} = \frac{HC}{BH} = 0{,}5(\sqrt{5} - 1).$$

**Đảo lại**, xét $\triangle A'B'C'$ với $\widehat{A'} = 90^\circ$ đồng thời $\sin B' = 0{,}5(\sqrt{5} - 1)$ thì $\triangle A'B'C'$ đồng dạng với $\triangle ABC$. Do đó, khi kẻ đường cao $A'H'$, trung tuyến $B'M'$, phân giác $C'D'$, ta có các tỉ số tương ứng bằng nhau: $A'D' : D'B' = AD : DB$; $B'H' : H'C' = BH : HC$; $C'M' : M'A' = CM : MA$. Đem thế vào (1), ta có:
$$\frac{A'D'}{D'B'} \cdot \frac{B'H'}{H'C'} \cdot \frac{C'M'}{M'A'} = 1.$$
Áp dụng định lí Céva đảo, ta có ba đường thẳng $A'H', B'M', C'D'$ đồng quy. Do đó, bằng phương pháp đại số, ta dễ dàng dựng tam giác $ABC$ thỏa mãn yêu cầu của bài toán như sau: dựng đoạn $CD = a\sqrt{5}$ (cạnh huyền của tam giác vuông có các cạnh góc vuông $a, 2a$ với $a$ là một đoạn tùy ý); điểm $E$ nằm giữa $C, D$ sao cho $DE = a$; trung điểm $A$ của $CE$; đường thẳng $Ax$ vuông góc với $CD$; điểm $B$ là một trong các giao điểm của $Ax$ với đường tròn $(C; a)$.

**Nhận xét:** Có $51$ bài giải, tất cả đều giải đúng phần chứng minh (thuận), nhưng phần dựng thì đa số có thiếu sót không nêu chứng minh. Một số bạn có lời giải tốt: Đỗ Quang Anh, Trần Tất Đạt (Hà Nội), Vũ Trụ (Hưng Yên), Đỗ Thu Hà (Hòa Bình), Ngô Anh Viên (Bắc Giang), Chung Nhân Phú (TP HCM), Hoàng Thanh Lâm (An Giang).

*ĐẶNG VIỄN*

## Bài T6/233

**Đề bài.** Cho $m$ là số thực dương. Với mỗi $n$ nguyên dương, dãy số thực $\{a_{n,i}\}_{i=0}^n$ được xác định như sau:
$$a_{n,0} = 1, \qquad a_{n,i+1} = a_{n,i}\left(1 + \frac{a_{n,i}}{m \cdot n}\right) \quad \text{với } i = 0, 1, \dots, n - 1.$$
1. Chứng minh rằng nếu $m \le 1$ thì $a_{n,n} > \sqrt{n + 1}$ với mọi $n \in \mathbb{Z}^+$.
2. Giả sử $m > 1$. Chứng minh rằng:
   a) $a_{n,n} < \dfrac{m}{m - 1}$ với mọi $n \in \mathbb{Z}^+$.
   b) $\displaystyle\lim_{n \to \infty} a_{n,n} = \frac{m}{m - 1}$.

**Lời giải** *(của đa số các bạn)*. Nhận xét rằng:
$$1 = a_{n,0} < a_{n,1} < \dots < a_{n,n} \tag{1}$$
và
$$\frac{1}{a_{n,i+1}} = \frac{1}{a_{n,i}} - \frac{1}{a_{n,i} + m \cdot n}.$$
Suy ra:
$$\sum_{i=0}^{n-1} \frac{1}{a_{n,i+1}} = \sum_{i=0}^{n-1} \frac{1}{a_{n,i}} - \sum_{i=0}^{n-1} \frac{1}{a_{n,i} + m \cdot n},$$
hay:
$$\frac{1}{a_{n,n}} = 1 - \sum_{i=0}^{n-1} \frac{1}{a_{n,i} + m \cdot n}. \tag{2}$$

1. Với $0 < m \le 1$, từ (1) và (2) suy ra:
   $$\frac{1}{a_{n,n}} < 1 - \frac{n}{a_{n,n} + n} = \frac{a_{n,n}}{a_{n,n} + n} < \frac{a_{n,n}}{n + 1},$$
   hay $a_{n,n} > \sqrt{n + 1}$.

2. Với $m > 1$, từ (1) và (2), thì:
   $$\frac{1}{a_{n,n}} > 1 - \frac{n}{1 + m \cdot n} > 1 - \frac{1}{m} \Rightarrow a_{n,n} < \frac{m}{m - 1}. \tag{3}$$
   Mặt khác, cũng từ (1), (2) và (3), thì:
   $$\frac{1}{a_{n,n}} < 1 - \frac{n}{\dfrac{m}{m - 1} + m \cdot n}.$$
   Vậy:
   $$\frac{m - 1}{m} < \frac{1}{a_{n,n}} < 1 - \frac{n}{\dfrac{m}{m - 1} + m \cdot n}.$$
   Chuyển qua giới hạn ($n \to \infty$) và sử dụng công thức $\displaystyle\lim_{n \to +\infty} \frac{n}{\dfrac{m}{m - 1} + m \cdot n} = \frac{1}{m}$, ta được:
   $$\lim_{n \to \infty} \frac{1}{a_{n,n}} = 1 - \frac{1}{m}, \quad \text{hay } \lim_{n \to \infty} a_{n,n} = \frac{m}{m - 1} \quad \text{(đpcm)}.$$

**Nhận xét:** Nhiều bạn có lời giải tốt tiêu biểu ở Quảng Bình, Bắc Ninh, Thanh Hóa, Đà Nẵng, Quảng Ngãi, Nghệ An, Hà Nội, TP HCM, Bắc Thái, Huế, Hải Phòng.

*NGUYỄN VĂN MẬU*

## Bài T7/233

**Đề bài.** Cho đa thức $f(x) = x^4 + 4x^3 - 2x^2 - 12x + 1$. Hãy tính tổng
$$S = \sum_{i=1}^n \frac{2x_i^2 + 1}{(x_i^2 - 1)^2}$$
ở đó $n$ là số nghiệm và $x_i$ là nghiệm của đa thức $f(x)$.

**Lời giải.**

*Cách 1* *(của bạn Nguyễn Đình Trung, 12A, Bỉm Sơn, Thanh Hóa)*.
Ta có:
$$\begin{aligned}
f(x) = 0 &\Leftrightarrow (x^2 + 2x)^2 - 6(x^2 + 2x) + 9 = 8 \\
&\Leftrightarrow (x^2 + 2x - 3)^2 = 8 \\
&\Leftrightarrow \begin{cases} x^2 + 2x - 3 + \sqrt{8} = 0 & (1) \\ x^2 + 2x - 3 - \sqrt{8} = 0 & (2) \end{cases}
\end{aligned}$$
Gọi $x_1, x_2$ là nghiệm của (1) và $x_3, x_4$ là nghiệm của (2). Khi đó $x_1, x_2, x_3, x_4$ là $4$ nghiệm của $f(x)$.

Ta tính:
$$\begin{aligned}
S_1 &= \frac{2x_1^2 + 1}{(x_1^2 - 1)^2} + \frac{2x_2^2 + 1}{(x_2^2 - 1)^2} = \frac{2x_1^2 + 1}{(4 - \sqrt{8})(x_1 - 1)^2} + \frac{2x_2^2 + 1}{(4 - \sqrt{8})(x_2 - 1)^2} \\
&\quad (\text{vì } (x_1 + 1)^2 = (x_2 + 1)^2 = 4 - \sqrt{8}) \\
&= \frac{1}{4 - \sqrt{8}}\left[\frac{(2x_1^2 + 1)(x_2 - 1)^2 + (2x_2^2 + 1)(x_1 - 1)^2}{[(x_1 - 1)(x_2 - 1)]^2}\right].
\end{aligned}$$
Dùng định lí Viét để tìm được giá trị của biểu thức trong móc vuông:
$$S_1 = \frac{1}{4 - \sqrt{8}} \cdot \frac{80 - 22\sqrt{8}}{8}.$$
Tương tự:
$$S_2 = \frac{1}{4 + \sqrt{8}} \cdot \frac{80 + 22\sqrt{8}}{8}.$$
Từ đó $S = S_1 + S_2 = \dfrac{9}{2}$.

*Cách 2* *(của bạn Nguyễn Minh Phương, 11A, Hùng Vương, Phú Thọ)*.
Dễ thấy $f(-4)f(-3) < 0$, $f(-3)f(-1) < 0$, $f(-1)f(1) < 0$ và $f(1)f(2) < 0$. Vậy $f(x)$ có $4$ nghiệm $x_1, x_2, x_3, x_4$.

Khi đó:
$$\begin{aligned}
S &= \sum_{i=1}^4 \frac{2x_i^2 + 1}{(x_i^2 - 1)^2} = \sum_{i=1}^4 \frac{2x_i^2 + 1}{12x_i - 4x_i^3} \\
&= \sum_{i=1}^4 \left[-\frac{7}{24}\left(\frac{1}{x_i - \sqrt{3}} + \frac{1}{x_i + \sqrt{3}}\right) + \frac{1}{12x_i}\right] \\
&= -\frac{7}{24}\sum_{i=1}^4 \frac{1}{x_i - \sqrt{3}} - \frac{7}{24}\sum_{i=1}^4 \frac{1}{x_i + \sqrt{3}} + \frac{1}{12}\sum_{i=1}^4 \frac{1}{x_i}.
\end{aligned}$$
Dễ dàng chứng minh được $\forall a \neq x_i$:
$$\sum_{i=1}^4 \frac{1}{x_i - a} = -\frac{f'(a)}{f(a)}.$$
Do đó:
$$S = \frac{7}{24}\frac{f'(\sqrt{3})}{f(\sqrt{3})} + \frac{7}{24}\frac{f'(-\sqrt{3})}{f(-\sqrt{3})} - \frac{1}{12}\frac{f'(0)}{f(0)} = \frac{9}{2}.$$

**Nhận xét:** Bài này được nhiều bạn tham gia giải, có cả các bạn ở PTCS. Đa số các bạn giải theo cách 2 (sử dụng định lí Viét). Có $8$ bạn cho đáp số sai. Một số bạn có lời giải tốt: Hồ Sỹ Ngọc, Đặng Đức Hạnh (Nghệ An), Trần Huỳnh Thế Khanh (Trà Vinh), Lê Trọng Vĩnh (Buôn Ma Thuột), Nguyễn Phan Thành (Tiền Giang), Nguyễn Thu Thủy (Nam Định), Lê Đức Thịnh (Thanh Hóa), Vũ Duy Tuấn (Bắc Giang), Phan Anh Huy (Đà Nẵng), Vũ Tuấn Anh (Thái Nguyên), Trương Vĩnh Lân (Quảng Bình).

*ĐẶNG HÙNG THẮNG*

## Bài T8/233

**Đề bài.** Cho ba số thực $a, b, c$ thỏa mãn điều kiện $a^2 + b^2 + c^2 = 2$. Chứng minh rằng:
1. $|a + b + c - abc| \le 2$.
2. $|a^3 + b^3 + c^3 - 3abc| \le 2\sqrt{2}$.

**Lời giải.**

**1)** Ta có $2 = a^2 + b^2 + c^2 \ge a^2 + 2bc \ge 2bc \Rightarrow bc \le 1$. Vì thế:
$$\begin{aligned}
(a + b + c - abc)^2 &= [a(1 - bc) + (b + c)]^2 \\
&\le [a^2 + (b + c)^2][1 + (1 - bc)^2] \\
&= 2(1 + bc)[1 + (1 - bc)^2] \\
&= 2(1 + bc) + 2(1 - bc)(1 - b^2 c^2) \\
&= 4 - 2b^2 c^2(1 - bc) \le 4.
\end{aligned}$$
Suy ra $|a + b + c - abc| \le 2$ (đpcm). Dấu "$=$" xảy ra khi và chỉ khi trong $3$ số $a, b, c$ có một số bằng $0$, hai số còn lại bằng nhau và bằng $1$ hay $-1$.

**2)** Ta có $(a + b + c)^2 \le 3(a^2 + b^2 + c^2) = 6 \Rightarrow \dfrac{1}{2}(a + b + c)^2 \le 3$. Vì thế:
$$\begin{aligned}
(a^3 + b^3 + c^3 - 3abc)^2 &= [(a + b + c)(a^2 + b^2 + c^2 - ab - ac - bc)]^2 \\
&= (a + b + c)^2\left[2 - \frac{(a + b + c)^2 - (a^2 + b^2 + c^2)}{2}\right]^2 \\
&= (a + b + c)^2\left[3 - \frac{1}{2}(a + b + c)^2\right]^2 \\
&= (a + b + c)^2 \cdot \left[3 - \frac{1}{2}(a + b + c)^2\right] \cdot \left[3 - \frac{1}{2}(a + b + c)^2\right] \\
&\le \left(\frac{6}{3}\right)^3 = 8.
\end{aligned}$$
Suy ra $|a^3 + b^3 + c^3 - 3abc| \le 2\sqrt{2}$ (đpcm). Dấu "$=$" xảy ra khi và chỉ khi:
$$\begin{cases} |a + b + c| = \sqrt{2} \\ a^2 + b^2 + c^2 = 2. \end{cases}$$

**Nhận xét:** Có rất nhiều bạn gửi lời giải cho bài toán và tất cả các bạn đều cho lời giải đúng. Tuy nhiên không ít bạn cho lời giải quá rườm rà.

*NGUYỄN KHẮC MINH*

## Bài T9/233

**Đề bài.** Gọi $a, b, c$ là độ dài các cạnh của một tam giác có diện tích $S$; các đường cao và trung tuyến tương ứng là $h_a, h_b, h_c$ và $m_a, m_b, m_c$. Chứng minh rằng:
1. $a + b + c \ge 2\sqrt[4]{27}\sqrt{S}$.
2. $h_a m_b^4 + h_b m_c^4 + h_c m_a^4 \ge 9\sqrt[4]{3}\, S^2\sqrt{S}$.

**Lời giải** *(của nhiều bạn)*.

**1)** Đặt $2p = a + b + c$. Áp dụng bất đẳng thức Côsi cho ba số dương, ta được:
$$(p - a)(p - b)(p - c) \le \frac{p^3}{27}.$$
Suy ra:
$$S^2 = p(p - a)(p - b)(p - c) \le \frac{p^4}{27} \Rightarrow p \ge \sqrt[4]{27}\sqrt{S},$$
hay là:
$$a + b + c \ge 2\sqrt[4]{27}\sqrt{S}.$$
Dấu đẳng thức xảy ra khi và chỉ khi $p - a = p - b = p - c \Leftrightarrow a = b = c$ (tam giác là đều).

**2)** Ta có:
$$4m_a^2 = 2b^2 + 2c^2 - a^2 \ge (b + c)^2 - a^2 = 4p(p - a) \Rightarrow m_a^2 \ge p(p - a).$$
Tương tự: $m_b^2 \ge p(p - b)$ và $m_c^2 \ge p(p - c)$. Suy ra:
$$m_a^2 m_b^2 m_c^2 \ge p^3(p - a)(p - b)(p - c) = p^2 S^2. \tag{1}$$
Lại có:
$$h_a h_b h_c = \frac{2S}{a} \cdot \frac{2S}{b} \cdot \frac{2S}{c} = \frac{8S^3}{abc} \ge \frac{27S^3}{p^3} \tag{2}$$
(vì $abc \le \dfrac{8p^3}{27}$ theo bất đẳng thức Côsi).

Từ đó ta được:
$$h_a m_b^4 + h_b m_c^4 + h_c m_a^4 \ge 3\sqrt[3]{h_a h_b h_c m_a^4 m_b^4 m_c^4} \ge 9\sqrt[3]{p S^7}. \tag{3}$$
Lại vì $p \ge \sqrt[4]{27}\sqrt{S}$ theo 1°), thay vào (3) ta được:
$$h_a m_b^4 + h_b m_c^4 + h_c m_a^4 \ge 9\sqrt[4]{3}\, S^2\sqrt{S}.$$
Dấu đẳng thức xảy ra khi và chỉ khi dấu đẳng thức đồng thời xảy ra ở (1), (2), (3) và 1°), và do đó xảy ra khi và chỉ khi $a = b = c$, tam giác là đều.

**Nhận xét:**
1. Khá đông các bạn tham gia giải bài toán này, trong đó nhiều bạn lớp 9, có cả một số bạn lớp 8 PTCS.
2. Vẫn còn một số bạn không chỉ ra khi nào dấu đẳng thức đạt được.
3. Bạn Bùi Mạnh Hùng, lớp 10A ĐHKHTN – ĐHQG Hà Nội đã phát biểu và giải đúng bài toán tổng quát hơn như sau: Chứng minh rằng với $n \in \mathbb{N}^+$:
   - 1°) $a^n + b^n + c^n \ge \dfrac{2^n (\sqrt{S})^n}{\sqrt[4]{3^{n-4}}}$
   - 2°) $h_a m_b^{4n} + h_b m_c^{4n} + h_c m_a^{4n} \ge S^{2n}\sqrt{S} \cdot 3^{n+1}\sqrt[4]{3}$.
   Bài toán đã cho ứng với $n = 1$.

*NGUYỄN ĐĂNG PHÁT*

## Bài T10/233

**Đề bài.** Cho tứ diện $ABCD$ và một điểm $P$ sao cho:
$$PA^2 + BC^2 + CD^2 + DB^2 = PB^2 + CD^2 + DA^2 + AC^2 = PC^2 + DA^2 + AB^2 + BD^2 = PD^2 + AB^2 + BC^2 + CA^2. \tag{*}$$
Chứng minh rằng tồn tại trong không gian một điểm $M$ thỏa mãn:
$$AG_1 = BG_2 = CG_3 = DG_4 \tag{**}$$
trong đó $G_1, G_2, G_3$ và $G_4$ lần lượt là trọng tâm của các tứ diện $MBCD, MCDA, MDAB$ và $MABC$.

**Lời giải 1** *(Dựa theo Ngô Anh Tuấn, 10A, chuyên Toán ĐHSP Vinh)*.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/237/figures/fig-03-t10-233.svg' | relative_url }}" alt="Hình vẽ Bài T10/233 — Tứ diện ABCD với trọng tâm G, tâm mặt cầu ngoại tiếp O và hai điểm P, M">
  <figcaption>Hình vẽ Bài T10/233</figcaption>
</figure>

Vì $G_1$ là trọng tâm tứ diện $MBCD$ nên ta có hệ thức:
$$4\overrightarrow{AG_1} = \overrightarrow{AM} + \overrightarrow{AB} + \overrightarrow{AC} + \overrightarrow{AD}.$$
Bình phương vô hướng hai vế, rồi thay $2\overrightarrow{AB}\cdot\overrightarrow{AC}$ bởi $AB^2 + AC^2 - BC^2$ và những hệ thức tương tự, ta được:
$$\begin{aligned}
16AG_1^2 &= (AM^2 + AB^2 + AC^2 + AD^2) + (AM^2 + AB^2 - BM^2) + (AM^2 + AC^2 - CM^2) \\
&\quad + (AM^2 + AD^2 - DM^2) + (AB^2 + AC^2 - BC^2) + (AB^2 + AD^2 - BD^2) + (AC^2 + AD^2 - CD^2).
\end{aligned}$$
Rút gọn, ta được:
$$16AG_1^2 = 5(AM^2 + AB^2 + AC^2 + AD^2) - (MA^2 + MB^2 + MC^2 + MD^2 + \sigma), \tag{1}$$
trong đó $\sigma$ là tổng bình phương các cạnh của tứ diện $ABCD$:
$$\sigma = AB^2 + AC^2 + AD^2 + BC^2 + CD^2 + DB^2.$$

Tương tự như trên:
$$16BG_2^2 = 5(BM^2 + BC^2 + BD^2 + BA^2) - (MA^2 + MB^2 + MC^2 + MD^2 + \sigma). \tag{2}$$

Đối chiếu (1) và (2), suy ra (để ý đến các hệ thức $(*)$ nữa):
$$AG_1 = BG_2 \Leftrightarrow MA^2 - MB^2 = BC^2 + BD^2 - (AC^2 + AD^2) = -(PA^2 - PB^2). \tag{i}$$
Tương tự, ta được:
$$BG_2 = CG_3 \Leftrightarrow MB^2 - MC^2 = CA^2 + CD^2 - (AB^2 + BD^2) = -(PB^2 - PC^2); \tag{ii}$$
$$CG_3 = DG_4 \Leftrightarrow MC^2 - MD^2 = AD^2 + BD^2 - (BC^2 + CA^2) = -(PC^2 - PD^2). \tag{iii}$$

Để ý rằng mỗi đẳng thức (i), hoặc (ii), hoặc (iii) biểu thị một quỹ tích của $M$ là một mặt phẳng, lần lượt vuông góc với $AB, BC$ và $CD$ (ở một điểm xác định). Cụ thể như sau:
- $\{M \mid \text{(i)}\}$ là mặt phẳng $\pi(AB) \perp (AB)$ ở $M_1$ xác định;
- $\{M \mid \text{(ii)}\}$ là mặt phẳng $\pi(BC) \perp (BC)$ ở $M_2$ xác định;
- $\{M \mid \text{(iii)}\}$ là mặt phẳng $\pi(CD) \perp (CD)$ ở $M_3$ xác định.

Từ đó suy ra:
$$(**) \Leftrightarrow M = \pi(AB) \cap \pi(BC) \cap \pi(CD).$$
Điểm $M$ phải tìm là xác định và duy nhất vì $AB, BC$ và $CD$ không đồng phẳng.

Ngoài ra, ta có nhận xét thêm về mối quan hệ giữa các điểm $P$ và $M$ phải tìm. Cũng từ hệ thức (i), ta thấy rằng $\{P \mid \text{(i)}\}$ là mặt phẳng $\pi'(AB)$, đối xứng với $\pi(AB)$ qua mặt phẳng trung trực $t[AB]$ của cạnh $AB$, và do đó, đối xứng với $\pi(AB)$ qua tâm $O$ mặt cầu ngoại tiếp tứ diện $ABCD$: $P \in \pi'(AB) = D_O(\pi(AB))$. Cũng vậy $P \in \pi'(BC) = D_O(\pi(BC))$ và $P \in \pi'(CD) = D_O(\pi(CD))$. Từ đó suy ra $P = D_O(M)$, cũng tức là $M = D_O(P)$: $M$ đối xứng với điểm $P$ qua tâm $O$ mặt cầu $\mathcal{E}(ABCD)$.

**Nhận xét:**
1. Số các bạn tham gia giải bài toán này không nhiều. Đáng tiếc có $3$ bạn giải sai và hai bạn khác mắc sai lầm từ đẳng thức $\overrightarrow{AB}(\overrightarrow{OP} + \overrightarrow{OM}) = 0$ suy ra $\overrightarrow{OP} + \overrightarrow{OM} = \vec{0}$ (cần lưu ý từ $\vec{a}^2 - \vec{b}^2 = (\vec{a}+\vec{b})(\vec{a}-\vec{b}) = 0$ với $\vec{a} \neq \vec{0}, \vec{b} \neq \vec{0}$ chỉ có thể kết luận $\vec{a} + \vec{b} \perp \vec{a} - \vec{b}$).
2. Số còn lại chứng minh điểm $M$ đối xứng với $P$ qua tâm $O$ mặt cầu ngoại tiếp tứ diện:
   $$\begin{aligned}
   AG_1 = BG_2 &\Leftrightarrow AM^2 - BM^2 = BP^2 - AP^2 \Leftrightarrow AM^2 + AP^2 = BM^2 + BP^2 \\
   &\Leftrightarrow 2(AM^2 + AP^2) - MP^2 = 2(BM^2 + BP^2) - MP^2 \\
   &\Leftrightarrow 4OA^2 = 4OB^2 \Leftrightarrow OA = OB
   \end{aligned}$$
   (trong đó $O$ là trung điểm đoạn thẳng $MP$). Tương tự suy ra $OA = OB = OC = OD \Leftrightarrow$ trung điểm $MP$ trùng tâm $O$ mặt cầu $\mathcal{E}(ABCD) \Leftrightarrow M = D_O(P)$.
3. Tuy nhiên, lập luận trên chỉ nói lên rằng sự tồn tại của $M$ phụ thuộc vào sự tồn tại của $P$. Chính vì vậy, lời giải 1 chỉ rõ cách dựng trực tiếp điểm $M$ (hoặc $P$).
4. Có thể thiết lập hệ thức (1) nhanh hơn bằng công thức Lagrange và Jacobi:
   $$MA^2 + MB^2 + MC^2 + MD^2 = GA^2 + GB^2 + GC^2 + GD^2 + 4GM^2 = \frac{1}{4}\sigma + 4MG^2 \quad \forall M.$$
5. Bạn Bùi Mạnh Hùng (10A Toán ĐHKHTN – ĐHQG Hà Nội) đã phát biểu và giải đúng bài toán tổng quát hơn với hệ $n$ điểm $A_i$ nằm trên cùng một mặt cầu ($n \ge 4$).
6. **Lời giải 2 (lời giải véctơ):** Gọi $O, G$ và $Z$ lần lượt là tâm mặt cầu $\mathcal{E}(ABCD)$, trọng tâm của tứ diện $ABCD$ và trọng tâm của hệ $5$ điểm $\{A, B, C, D, M\}$. Thế thì:
   $$\overrightarrow{OA} + 4\overrightarrow{OG_1} = \overrightarrow{OB} + 4\overrightarrow{OG_2} = \overrightarrow{OC} + 4\overrightarrow{OG_3} = \overrightarrow{OD} + 4\overrightarrow{OG_4} = \overrightarrow{OA} + \overrightarrow{OB} + \overrightarrow{OC} + \overrightarrow{OD} + \overrightarrow{OM} = 5\overrightarrow{OZ}.$$
   Từ đó suy ra $5$ đoạn thẳng $AG_1, BG_2, CG_3, DG_4$ và $MG$ đồng quy ở $Z$ và đồng thời:
   $$\frac{AZ}{AG_1} = \frac{BZ}{BG_2} = \frac{CZ}{CG_3} = \frac{DZ}{DG_4} = \frac{MZ}{MG} = \frac{4}{5}.$$
   Suy ra:
   $$AG_1 = BG_2 = CG_3 = DG_4 \Leftrightarrow AZ = BZ = CZ = DZ \Leftrightarrow Z = O \Leftrightarrow \frac{\overline{MO}}{\overline{MG}} = \frac{4}{5} \Leftrightarrow \overrightarrow{GM} = 5\overrightarrow{GO}$$
   $\Leftrightarrow O$ là trọng tâm của hệ $5$ điểm $\{A, B, C, D, M\} \Leftrightarrow M$ là tâm tỉ cự của hệ điểm $A(-1), B(-1), C(-1), D(-1), O(5)$.
   Đẳng thức $\overrightarrow{GM} = 5\overrightarrow{GO}$ chỉ ra ngay $M = V_{(G, k=5)}(O)$, ảnh của $O$ trong phép vị tự tâm $G$, tỉ số $k = 5$.
7. Thực chất, việc cho điểm $P$ thỏa mãn $(*)$ trong đề toán là *thừa* (bạn Nguyễn Minh Phương, 11A chuyên Hùng Vương, Phú Thọ đã mạnh dạn phát hiện và đề nghị sửa lại đề). Rất hoan nghênh tinh thần đào sâu khai thác bài toán như vậy.

*NGUYỄN ĐĂNG PHÁT*

## Bài L1/233

**Đề bài.** Từ hai điểm $A$ và $B$ cách nhau $100\,\text{m}$, xe 1 và xe 2 cùng xuất phát với cùng vận tốc $v_1 = v_2 = 10\,\text{m/s}$. Xe 1 đi theo hướng hợp với $AB$ góc $60^\circ$. Biết rằng $2$ xe sẽ gặp nhau ở $C$. Hãy xác định:
- Hướng chuyển động của xe 2;
- Thời điểm $2$ xe gặp nhau;
- Tọa độ điểm $C$.

**Hướng dẫn giải.** Chọn hệ trục tọa độ $Oxy$, có gốc $O$ trùng $A$, trục $Ox$ trùng với $AB$; lấy gốc thời gian $t = 0$ là lúc hai xe xuất phát. Viết phương trình chuyển động của hình chiếu hai xe trên các trục tọa độ:
$$x_1 = 10(\cos 60^\circ)t, \qquad y_1 = 10(\sin 60^\circ)t;$$
$$x_2 = 100 - 10(\cos\alpha)t, \qquad y_2 = 10(\sin\alpha)t$$
(với $\alpha$ là góc giữa hướng chuyển động của xe 2 và $BA$).

Hai xe gặp nhau tại $C \Leftrightarrow x_{1C} = x_{2C};\; y_{1C} = y_{2C}$. Suy ra $\alpha = 60^\circ$, $t = 10\,\text{s}$ và $x_C = 50\,\text{m};\; y_C = 50\sqrt{3}\,\text{m}$.

**Nhận xét:** Các em có lời giải đúng và gọn tiêu biểu: Lê Tuấn Thế Duy, Nguyễn Thị Phương Uyên (Quảng Ngãi), Hoàng Tuấn Vinh (Thanh Hóa), Nguyễn Trung Dũng, Trần Đăng Ninh (Nam Định), Võ Bá Thi (Bến Tre), Trần Thanh Thọ (Vĩnh Yên), Nguyễn Trọng Trần Hòa (Quảng Bình), Trịnh Quốc Chung (Nghệ An), Dương Minh Ngọc (Bình Định), Ninh Văn Tuấn (Ninh Bình).

*MAI ANH*

## Bài L2/233

**Đề bài.** Một điện tích điểm $q = +2 \cdot 10^{-8}\,\text{C}$ đứng cách một tấm kim loại phẳng nối đất một khoảng $a = 3\,\text{cm}$. Hãy xác định lực tương tác giữa điện tích $q$ và tấm kim loại đó khi đặt chúng trong chân không.

**Hướng dẫn giải.** Do cảm ứng tĩnh điện, hai bề mặt tấm kim loại xuất hiện các điện tích bằng nhau và trái dấu: Bề mặt 1 đối diện với $q$ xuất hiện điện tích âm, còn bề mặt kia mang điện tích dương. Nhưng do tấm kim loại nối đất nên bề mặt 2 trở thành trung hòa điện. Kết quả là giữa tấm kim loại (bề mặt 1) và điện tích có lực hút.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/237/figures/fig-03-l2-233.svg' | relative_url }}" alt="Hình vẽ Bài L2/233 — Điện tích điểm +q trước tấm kim loại phẳng nối đất và ảnh điện tích -q">
  <figcaption>Hình vẽ Bài L2/233</figcaption>
</figure>

Tấm kim loại nối đất trở thành mặt đẳng thế, có điện thế bằng không; điều này giống như điện tích $+q$ đã làm xuất hiện một điện tích $-q$ đối diện với nó qua tấm kim loại. Và tương tác giữa điện tích $q$ với tấm kim loại có thể được coi như tương tác giữa hai điện tích $q$ và $-q$ ở cách nhau một khoảng $r = 2a$. Vậy lực tương tác giữa $q$ và tấm kim loại là lực hút, có độ lớn:
$$F = 9 \cdot 10^9 \frac{q^2}{4a^2} = 10^{-3}\,\text{N}.$$

**Nhận xét:** Các em có lời giải gọn và đúng: Trần Mai Sơn (Quảng Bình), Phan Văn Đức (Nghệ An), Lê Doãn Cường (Đà Nẵng), Hoàng Duy Khang (Phú Thọ), Nguyễn Xuân Hà (Quảng Ngãi), Đàm Hữu Thu (Phú Yên).

*MAI ANH*
