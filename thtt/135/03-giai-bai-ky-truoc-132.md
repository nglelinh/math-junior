---
layout: thtt_article
title: "Giải bài kỳ trước (Bài 1/132 – Bài 10/132)"
slug: "03-giai-bai-ky-truoc-132"
section: "Giải bài kỳ trước"
issue: 135
month: "1–2"
year: 1984
magazine_pages: "4–9"
lang: vi
permalink: /thtt/135/03-giai-bai-ky-truoc-132/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/135/photos/giai-bai-ky-truoc.webp' | relative_url }}" alt="Minh họa tiêu đề chuyên mục Giải bài kỳ trước">
</figure>

## Bài 1/132

**Đề bài.** Tìm tất cả các số tự nhiên $n$ sao cho tổng các chữ số của nó bằng $n^2 - 1964n + 20$.

**Lời giải** *(của Trịnh Đào Chiến — trường trung học An Nhơn, Nghĩa Bình).*

Ký hiệu $S(n)$ là tổng các chữ số của số tự nhiên $n$. Khi đó, theo đề ra, ta có:

$$S(n) = n^2 - 1964n + 20. \qquad (1)$$

Nhận xét rằng với mỗi số tự nhiên $n$, ta luôn có:

$$0 < S(n) \le n.$$

Khi đó:

1. Nếu $1 \le n \le 1963$ thì $(n - 1)(n - 1963) \le 0$, hay $n^2 - 1964n + 1963 \le 0$. Do vậy $n^2 - 1964n + 20 < 0$. Trường hợp này $(1)$ không thỏa mãn.
2. Nếu $n = 1964$ thì $S(1964) = 1 + 9 + 6 + 4 = 20$. Do vậy số $n = 1964$ thỏa mãn $(1)$.
3. Nếu $n > 1964$ suy ra $n - 1964 \ge 1$. Do vậy

$$n^2 - 1964n + 20 > n^2 - 1964n = n(n - 1964) \ge n.$$

Suy ra $n$ không thỏa mãn $(1)$ trong trường hợp này.

**Kết luận:** Tồn tại duy nhất một số tự nhiên $n = 1964$ thỏa mãn điều kiện bài ra.

*N. Đ. M.*

## Bài 2/132

**Đề bài.** Trong một cuộc thi đấu cờ quốc tế có $16$ người tham gia và thi đấu theo thể thức người nào cũng đấu với mỗi người khác một ván. Chứng minh rằng:

a) Khi mọi người đều đã đấu ít nhất $11$ ván thì với một người $A$ bất kỳ bao giờ cũng tìm được $3$ người khác để cùng với $A$ lập thành nhóm $4$ người đã đôi một đấu với nhau.

b) Khi mọi người đều đã đấu ít nhất $13$ ván thì với một người $E$ bất kỳ bao giờ cũng tìm được $5$ người khác để cùng với $E$ lập thành nhóm $6$ người đã đôi một đấu với nhau.

**Lời giải.**

a) Ta giải bài toán tổng quát: số người tham gia là $3n + 1$ và mỗi người đã đấu ít nhất $2n + 1$ ván.

Xét người $A$ bất kỳ. Giả sử $B$ là một người đã đấu với $A$. Số người chưa đấu với $A$ nhiều nhất là $n - 1$, số người chưa đấu với $B$ nhiều nhất là $n - 1$. Vậy ngoài $A$ và $B$ ra, trong $3n - 1$ người còn lại có ít nhất $n + 1$ người đã đấu với cả $A$ và $B$. Xét người $C$ bất kỳ trong $n + 1$ người đó. Vì $C$ đã đấu ít nhất $2n + 1$ ván nên $C$ đã đấu với một người $D$ nào đó trong nội bộ $n + 1$ người nói trên. Vậy $B, C, D$ là $3$ người cùng với $A$ lập thành nhóm $4$ người đã đôi một đấu với nhau.

Với $n = 5$ ta có câu a của bài toán.

b) Xét người $E$ bất kỳ và $F$ là một người đã đấu với $E$. Số người chưa đấu với $E$ nhiều nhất là $2$ và số người chưa đấu với $F$ nhiều nhất là $2$. Vậy trong $14$ người khác $E$ và $F$, có ít nhất $10$ người đã đấu với $E$ và $F$. Mỗi người trong $10$ người này ít nhất cũng đã đấu với $7$ người trong nội bộ $10$ người. Bài toán tổng quát ở phần a với $n = 3$ cho ta kết luận: với một người $A$ bất kỳ thuộc tập hợp $10$ người đang xét bao giờ cũng tìm được $3$ người $B, C, D$ cùng thuộc tập hợp đó để $A, B, C, D$ là $4$ người đã đôi một đấu với nhau.

Vậy $F, A, B, C, D$ là $5$ người cùng với $E$ lập thành nhóm $6$ người đã đôi một đấu với nhau.

Phần b cũng có thể tổng quát hóa: số người thi đấu là $5n + 1$, mỗi người đã đấu ít nhất $4n + 1$ ván (chứng minh tương tự trên).

*Chú ý:* Có thể phát biểu thành bài toán tổng quát chung: số người dự thi đấu là $an + 1$ ($n$ tự nhiên, $a$ tự nhiên lẻ $\ge 3$), mỗi người đã đấu ít nhất $(a - 1)n + 1$ ván, tìm được nhóm $a + 1$ người.

Các bạn gửi bài đều có lời giải đúng, song không tổng quát hóa như trên.

*P. Q. G.*

## Bài 3/132

**Đề bài.** Hai đường tròn cắt nhau được gọi là trực giao với nhau nếu các tiếp tuyến của hai đường tròn tại giao điểm vuông góc với nhau.

Cho tam giác tù $ABC$ có độ dài các cạnh $BC = a,\ CA = b,\ AB = c$. Chứng minh rằng tồn tại duy nhất đường tròn trực giao với cả ba đường tròn đường kính $BC, CA, AB$. Xác định tâm và tính bán kính của đường tròn đó theo $a, b, c$.

**Lời giải** *(của Trần Quân — lớp 10CT, trường Phan Chu Trinh, Đà Nẵng).*

Giả sử tam giác $ABC$ tù tại $A$. Gọi các đường tròn đường kính $BC, CA, AB$ lần lượt là $(c_1), (c_2), (c_3)$. Để ý rằng hai đường tròn trực giao với nhau thì hai bán kính tại giao điểm của hai đường tròn vuông góc với nhau. Do đó tâm của đường tròn trực giao với hai đường tròn $(c_2)$ và $(c_3)$ nằm trên trục đẳng phương của hai đường tròn này, tức là nằm trên đường cao $AA_1$ của tam giác $ABC$. Tương tự như vậy tâm của đường tròn trực giao với các cặp đường tròn $(c_1), (c_3)$ và $(c_1), (c_2)$ tương ứng sẽ nằm trên các đường cao $BB_1$ và $CC_1$. Ba đường cao này đồng quy tại trực tâm $H$ cho nên tồn tại một đường tròn duy nhất trực giao với cả ba đường tròn $(c_1), (c_2), (c_3)$, có tâm tại $H$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/135/figures/fig-03-bai3-132.svg' | relative_url }}" alt="Hình vẽ Bài 3/132: Tam giác tù ABC, trực tâm H và đường tròn trực giao bán kính R">
</figure>

Gọi $M$ là trung điểm của $BC$, $R$ là bán kính của đường tròn này, ta thấy $R^2 = HM^2 - a^2/4$. Ký hiệu $S$ là diện tích của tam giác $ABC$, ta có $AA_1 = 2S/a,\ BB_1 = 2S/b,\ CC_1 = 2S/c$. Hai tam giác $HBA_1$ và $CBB_1$ là đồng dạng, từ đó

$$HB = \frac{CB \cdot BA_1}{BB_1}.$$

Do đó:

$$HB^2 = \frac{a^2\left[c^2 - (2S/a)^2\right]}{(2S/b)^2} = \frac{b^2(a^2 c^2 - 4S^2)}{(2S)^2},$$

tương tự

$$HC^2 = \frac{c^2(a^2 b^2 - 4S^2)}{(2S)^2}.$$

Theo công thức về đường trung tuyến ta có:

$$4HM^2 = \frac{2b^2(a^2 c^2 - 4S^2)}{(2S)^2} + \frac{2c^2(a^2 b^2 - 4S^2)}{(2S)^2} - a^2 = \frac{a^2 b^2 c^2}{S^2} - (a^2 + 2b^2 + 2c^2).$$

Vậy:

$$R^2 = HM^2 - \frac{a^2}{4} = \frac{a^2 b^2 c^2}{(2S)^2} - \frac{a^2 + b^2 + c^2}{2}$$

hay

$$R^2 = \frac{a^2 b^2 c^2}{4p(p - a)(p - b)(p - c)} - \frac{a^2 + b^2 + c^2}{2},$$

$$R = \sqrt{\frac{a^2 b^2 c^2}{4p(p - a)(p - b)(p - c)} - \frac{a^2 + b^2 + c^2}{2}},$$

trong đó $p = (a + b + c)/2$.

*N. Đ. T.*

## Bài 4/132

**Đề bài.** Hãy xác định các số thực $p, q$ thỏa mãn các điều kiện sau đây:

a) Các phương trình $x^2 + px + 1 = 0,\ x^2 + qx + 2 = 0$ có một nghiệm chung;

b) Tổng $|p| + |q|$ nhỏ nhất.

**Lời giải.**

*Cách 1 (của Trần Quân — 10CT Phan Chu Trinh, Đà Nẵng).* Từ điều kiện a, tồn tại số thực $x$ sao cho

$$\begin{cases} x^2 + px + 1 = 0 \\ x^2 + qx + 2 = 0. \end{cases}$$

Do đó phương trình

$$2x^2 + (p + q)x + 3 = 0 \qquad (1)$$

có nghiệm. Ta có

$$\Delta = (p + q)^2 - 24 \ge 0 \iff |p + q| \ge 2\sqrt{6}.$$

Ta có $|p| + |q| \ge |p + q|$, nên để $|p| + |q|$ nhỏ nhất thì $|p| + |q| = |p + q| = 2\sqrt{6}$. Khi đó $(1)$ có nghiệm kép $x = \pm \sqrt{6}/2$. Thay $x = \pm \sqrt{6}/2$ vào hai phương trình đầu tiên thì tìm được

$$p = \pm \frac{5}{\sqrt{6}}, \qquad q = \pm \frac{7}{\sqrt{6}}.$$

Vì $p, q$ cùng dấu nên chỉ có hai cặp $p, q$ thỏa mãn điều kiện bài toán là

$$\begin{cases} p = 5/\sqrt{6} \\ q = 7/\sqrt{6} \end{cases} \qquad \text{và} \qquad \begin{cases} p = -5/\sqrt{6} \\ q = -7/\sqrt{6}. \end{cases}$$

*Cách 2 (của Lê Thanh Hà — 11 chuyên toán, Lam Sơn, Thanh Hóa).* Gọi $x_0$ là nghiệm chung của hai phương trình trong đầu bài. Thế thì $x_0 \ne 0$. Do đó

$$x_0^2 + px_0 + 1 = 0 \implies |p| = \frac{x_0^2 + 1}{|x_0|},$$

$$x_0^2 + qx_0 + 2 = 0 \implies |q| = \frac{x_0^2 + 2}{|x_0|}.$$

Vậy

$$|p| + |q| = \frac{2x_0^2 + 3}{|x_0|} \ge \frac{2\sqrt{2x_0^2 \cdot 3}}{|x_0|} = 2\sqrt{6}.$$

Giá trị nhỏ nhất của $|p| + |q|$ là $2\sqrt{6}$, đạt được khi $2x_0^2 = 3 \iff x_0 = \pm \sqrt{3/2}$. Từ đó tính được $p, q$ (như cách 1).

## Bài 5/132

**Đề bài.** Cho $a$ là một số dương. Trong tất cả các cặp số $(x, y)$ thỏa mãn điều kiện

$$\log_{x^2 + y^2}(x + ay) \ge 1,$$

hãy tìm cặp số:

a) Có $x$ lớn nhất,

b) Có $y$ lớn nhất.

**Lời giải** *(dựa theo lời giải của Nguyễn Đăng Cử — 11 chuyên toán, Phan Chu Trinh, Đà Nẵng).*

Đặt điều kiện: $x + ay > 0,\ x^2 + y^2 > 0,\ x^2 + y^2 \ne 1$.

a) **Tìm cực đại $x$:** Xét trường hợp $x^2 + y^2 > 1$.

Khi đó $x + ay \ge x^2 + y^2 \implies y^2 - ay + x^2 - x \le 0 \implies$ tam thức bậc $2$ của $y$ có biệt số $\ge 0$:

$$\Delta = a^2 - 4x^2 + 4x \ge 0 \iff \frac{1 - \sqrt{1 + a^2}}{2} \le x \le \frac{1 + \sqrt{1 + a^2}}{2}$$

$\implies x$ lớn nhất là $\frac{1 + \sqrt{1 + a^2}}{2}$. Giá trị này đạt được khi $y = a/2$.

Trường hợp $x^2 + y^2 < 1 \implies x < 1 < \frac{1 + \sqrt{1 + a^2}}{2}$.

Vậy $x$ cực đại với cặp $\left(\dfrac{1 + \sqrt{1 + a^2}}{2},\ \dfrac{a}{2}\right)$.

b) **Tìm cực đại $y$:** Trường hợp $x^2 + y^2 > 1$.

$$x^2 - x + y^2 - ay \le 0 \implies \Delta = 1 - 4y^2 + 4ay \ge 0 \implies \frac{a - \sqrt{a^2 + 1}}{2} \le y \le \frac{a + \sqrt{a^2 + 1}}{2}.$$

Nếu $\dfrac{a + \sqrt{a^2 + 1}}{2} \ge 1$ (tức $a \ge 3/4$) thì $y_{\max} = \dfrac{a + \sqrt{a^2 + 1}}{2}$; giá trị này đạt được với $x = 1/2$.

Trường hợp $x^2 + y^2 < 1$: $y < 1 \le \dfrac{a + \sqrt{a^2 + 1}}{2}$ khi $a \ge 3/4$. Vậy với $a \ge 3/4$, $y$ cực đại với cặp $\left(\dfrac{1}{2},\ \dfrac{a + \sqrt{a^2 + 1}}{2}\right)$.

Nếu $a < 3/4$ thì với $x = 0$, $\dfrac{a + \sqrt{a^2 + 1}}{2} < y < 1$, cặp $(x, y)$ thỏa mãn điều kiện đầu bài $\implies y$ có thể rất gần $1$ nhưng không bằng $1 \implies$ Trường hợp này không có $y$ cực đại.

*Đ. B. K.*

## Bài 6/132

**Đề bài.** Chứng minh rằng nếu có

$$a_1 \cos^2 x + a_2 \cos^2 2x + \dots + a_n \cos^2 nx \ge 1$$

với mọi $x$ và $n \ge 2$, thì cũng có:

$$a_1 + a_2 + \dots + a_n \ge \frac{2n}{n - 1}.$$

**Lời giải.** Trước hết ta chứng minh bổ đề sau:

*Bổ đề:* Nếu $\varphi = \dfrac{2k\pi}{n + 1}$ với $k$ và $n$ là các số nguyên và $k$ không chia hết cho $(n + 1)$ thì

$$S = \cos\varphi + \cos 2\varphi + \dots + \cos n\varphi = -1.$$

Thực vậy, có

$$2\sin\frac{\varphi}{2} \cdot S = \sum_{k=1}^{n} 2\cos k\varphi \sin\frac{\varphi}{2} = \sum_{k=1}^{n}\left[\sin\left(k + \frac{1}{2}\right)\varphi - \sin\left(k - \frac{1}{2}\right)\varphi\right] = \sin\left(\frac{2n + 1}{2}\varphi\right) - \sin\frac{\varphi}{2}.$$

Vậy $S = \dfrac{\sin\left(\frac{2n + 1}{2}\varphi\right)}{2\sin(\varphi/2)} - \dfrac{1}{2}$ (chú ý $\sin(\varphi/2) \ne 0$ vì $k$ không chia hết cho $n + 1$). Do có

$$\frac{2n + 1}{2}\varphi = \frac{2n + 1}{2} \cdot \frac{2k\pi}{n + 1} = \frac{(2n + 1)k\pi}{n + 1} = 2k\pi - \frac{k\pi}{n + 1} = 2k\pi - \frac{\varphi}{2},$$

nên $\sin\left(\dfrac{2n + 1}{2}\varphi\right) = -\sin(\varphi/2)$. Do vậy $S = -1$.

Bây giờ trở lại bài toán. Do đúng với mọi $x$ nên nói riêng với $x_1,\ x_2 = 2x_1,\ \dots,\ x_n = nx_1$ ta có:

$$\begin{cases}
a_1 \cos^2 x_1 + \dots + a_n \cos^2 nx_1 \ge 1 \\
a_1 \cos^2 x_2 + \dots + a_n \cos^2 nx_2 \ge 1 \\
\cdots \\
a_1 \cos^2 x_n + \dots + a_n \cos^2 nx_n \ge 1.
\end{cases} \qquad (1)$$

Chú ý rằng $kx_2 = k \cdot 2x_1 = 2kx_1 = 2x_k$ nên hệ $(1)$ trở thành:

$$\begin{cases}
a_1 \cos^2 x_1 + \dots + a_n \cos^2 x_n \ge 1 \\
a_1 \cos^2 2x_1 + \dots + a_n \cos^2 2x_n \ge 1 \\
\cdots \\
a_1 \cos^2 nx_1 + \dots + a_n \cos^2 nx_n \ge 1.
\end{cases} \qquad (2)$$

Cộng theo từng vế các bất đẳng thức của $(2)$ ta có:

$$a_1 T_1 + a_2 T_2 + \dots + a_n T_n \ge n \qquad (3)$$

ở đó $T_i = \sum_{k=1}^{n} \cos^2 kx_i$.

Ta có:

$$2T_i - n = \sum_{k=1}^{n} (2\cos^2 kx_i - 1) = \sum_{k=1}^{n} \cos k(2x_i).$$

Lấy $2x_i = \dfrac{2i\pi}{n + 1}$; rõ ràng $i$ không chia hết cho $(n + 1)$ vì $1 \le i \le n$, nên theo bổ đề ta có $2T_i - n = -1$ hay

$$T_i = \frac{n - 1}{2} \quad \text{với mọi } i = 1, \dots, n. \qquad (4)$$

Như vậy lấy $x_1 = \dfrac{\pi}{n + 1}$, thì theo cách xác định $x_2, \dots, x_n$ ở trên ta có $x_2 = \dfrac{2\pi}{n + 1}, \dots, x_n = \dfrac{n\pi}{n + 1}$, hay với mọi $1 \le i \le n$ ta có $2x_i = \dfrac{2i\pi}{n + 1}$. Do vậy, theo $(4)$ khi lấy $x_1 = \dfrac{\pi}{n + 1}$ thì từ $(3)$ ta có:

$$\frac{n - 1}{2}(a_1 + a_2 + \dots + a_n) \ge n \quad \text{hay} \quad a_1 + a_2 + \dots + a_n \ge \frac{2n}{n - 1} \qquad (\text{đ.p.c.m.}).$$

*Nhận xét:* Có ít bạn giải đúng bài toán này. Lời giải bài này tốt hơn cả là của các bạn Đỗ Trọng Vinh (11CT Lam Sơn, Thanh Hóa) và Đào Thiện Cường (10I — Chu Văn An, Hà Nội).

## Bài 7/132

**Đề bài.** Cho tam giác $ABC$. Đường phân giác góc $A$ cắt các đường trung tuyến đỉnh $C$ và đỉnh $B$ tại $M$ và $N$. Gọi $G$ là trọng tâm; $p_a, m_b, m_c$ là độ dài đường phân giác đỉnh $A$, độ dài các đường trung tuyến đỉnh $B$ và $C$; $b, c$ là độ dài các cạnh đối diện với các đỉnh $B$ và $C$ của tam giác $ABC$.

Chứng minh rằng: Nếu $b \ge c$ thì:

a) $MN \ge \dfrac{4}{9}\, p_a \dfrac{b - c}{b + c}$;

b) $\dfrac{GN \cdot GM}{NM} = \dfrac{4}{9}\, \dfrac{m_b m_c (b - c)}{p_a (b + c)}$.

**Lời giải.** Gọi $A_1, B_1, C_1$ là chân các đường phân giác đỉnh $A$, các đường trung tuyến đỉnh $B$ và $C$. Từ $A_1$ kẻ đường thẳng song song với $CC_1$ cắt $AB$ ở $A_2$. Ta có:

$$\frac{MA}{MA_1} = \frac{C_1 A}{C_1 A_2} = \frac{BC_1}{C_1 A_2} = \frac{BC}{A_1 C} = 1 + \frac{A_1 B}{A_1 C} = 1 + \frac{c}{b}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/135/figures/fig-03-bai7-132.svg' | relative_url }}" alt="Hình vẽ Bài 7/132: Tam giác ABC với đường phân giác AA1, các trung tuyến BB1, CC1 và giao điểm M, N, G">
</figure>

Do $b \ge c$ nên $MA_1 = MN + NA_1$ và chú ý $\dfrac{MA}{MA_1} + 1 = \dfrac{p_a}{MA_1}$ ta có:

$$\frac{p_a}{MN + NA_1} = \frac{2b + c}{b}. \qquad (1)$$

Tương tự, ta cũng có $\dfrac{NA}{NA_1} = 1 + \dfrac{b}{c}$ và cũng chú ý $\dfrac{NA}{NA_1} + 1 = \dfrac{p_a}{NA_1}$, ta có:

$$\frac{p_a}{NA_1} = \frac{2c + b}{c}. \qquad (2)$$

Từ $(1)$ và $(2)$ ta rút ra được

$$MN = \frac{p_a(b^2 - c^2)}{(c + 2b)(b + 2c)}. \qquad (3)$$

Theo bất đẳng thức Côsi cho $2$ số ta có: $(c + 2b)(b + 2c) \le \dfrac{9}{4}(b + c)^2$. Vậy phần a được chứng minh:

$$MN \ge \frac{4}{9}\, \frac{p_a(b^2 - c^2)}{(b + c)^2} = \frac{4}{9}\, \frac{p_a(b - c)}{b + c}.$$

Tiếp theo, do $b \ge c$ nên $MC_1 = GC_1 - GM$; vậy:

$$\frac{MC_1}{MG} = \frac{\frac{1}{3}m_c - MG}{\frac{2}{3}m_c + MG} = \frac{c}{2b}.$$

Từ đó rút ra được:

$$MG = \frac{2}{3}\, \frac{(b - c)m_c}{c + 2b}. \qquad (4)$$

Chứng minh tương tự (với chú ý do $b \ge c$ nên có $NB_1 = NG + GB_1$) ta có:

$$NG = \frac{2}{3}\, \frac{(b - c)m_b}{2c + b}. \qquad (5)$$

Như vậy, từ $(3)$, $(4)$ và $(5)$ ta có:

$$\frac{GN \cdot GM}{NM} = \frac{4}{9}\, \frac{(b - c)m_b m_c}{(b + c)p_a}.$$

Phần b cũng được chứng minh xong.

*Nhận xét:* Các bạn Nguyễn Ngọc Văn Khoa (10CT Phan Chu Trinh, Đà Nẵng), Nguyễn Thanh Hà (12C Lý Thường Kiệt, Hà Nội) và Nguyễn Văn Hưng (11CT Phan Chu Trinh, Đà Nẵng) có lời giải tương đối tốt.

*T. V. T.*

## Bài 8/132

**Đề bài.** Trên mặt phẳng tọa độ $(Oxy)$ cho điểm $B(-m, 0)$ và điểm $C(m, 0)$. $A$ là điểm trên mặt phẳng thỏa mãn điều kiện tung độ của $A$ bằng ba lần tung độ của tâm $I$ đường tròn nội tiếp tam giác $ABC$.

Tìm quỹ tích của $I$ khi $A$ biến thiên thỏa mãn điều kiện trên.

**Lời giải.** Đặt $AB = c,\ BC = a,\ CA = b$, $r$ là bán kính đường tròn nội tiếp tam giác $ABC$, ta có:

$$(a + b + c)r = 2\operatorname{dt}(ABC) = 6\operatorname{dt}(IBC) = 3ar$$

$$\iff b + c = 2a \iff \sin B + \sin C = 2\sin A = 2\sin(B + C)$$

$$\iff 2\sin\frac{B + C}{2}\cos\frac{B - C}{2} = 4\sin\frac{B + C}{2}\cos\frac{B + C}{2}$$

$$\iff \cos\frac{B - C}{2} = 2\cos\frac{B + C}{2} \iff \cos\frac{B - C}{2} - \cos\frac{B + C}{2} = \cos\frac{B + C}{2}$$

$$\iff 2\sin\frac{B}{2}\sin\frac{C}{2} = \cos\frac{B}{2}\cos\frac{C}{2} - \sin\frac{B}{2}\sin\frac{C}{2}$$

$$\iff \cos\frac{B}{2}\cos\frac{C}{2} = 3\sin\frac{B}{2}\sin\frac{C}{2} \iff \cot\frac{B}{2}\cot\frac{C}{2} = 3.$$

Gọi $K$ là chân đường vuông góc hạ từ $I$ đến trục $Ox$, ta có:

$$\frac{BK \cdot CK}{IK^2} = 3 \iff m^2 - OK^2 = 3IK^2.$$

Giả sử tọa độ của $I$ là $(x, y)$, thế thì $OK = |x|,\ IK = |y|$, và ta có

$$m^2 - x^2 = 3y^2.$$

Vậy quỹ tích của $I$ là đường êlip có phương trình

$$x^2 + 3y^2 = m^2$$

trừ hai điểm $y = 0$.

*P. Q. G.*

## Bài 9/132

**Đề bài.** Xét các tam thức bậc hai $f(x) = ax^2 + bx + c$; $g(x) = \alpha x^2 + \beta x + \gamma$; $g_1(x) = \alpha x^2 + (2\alpha + \beta)x + \alpha + \beta + \gamma$; $f_1(x) = ag_1(1)x^2 + bg_1(0)x + cg_1(-1)$.

Chứng minh rằng nếu các phương trình $f(x) = 0;\ g(x) = 0$ có nghiệm, $g_1(x) \ne 0$ trên đoạn $[-1, 1]$, thì phương trình $f_1(x) = 0$ cũng có nghiệm.

**Lời giải** *(của Trần Quân — lớp 10CT, trường Phan Chu Trinh, Đà Nẵng).*

Để ý rằng $g_1(x) = \alpha(x + 1)^2 + \beta(x + 1) + \gamma = g(x + 1)$ nên ta có thể viết:

$$f_1(x) = ag(2)x^2 + bg(1)x + cg(0) = a(4\alpha + 2\beta + \gamma)x^2 + (\alpha + \beta + \gamma)bx + c\gamma.$$

Để chứng minh phương trình bậc hai $f_1(x) = 0$ có nghiệm thì ta cần phải chứng tỏ rằng

$$\Delta = b^2(\alpha + \beta + \gamma)^2 - 4c\gamma a(4\alpha + 2\beta + \gamma) \ge 0. \qquad (1)$$

Theo giả thiết thì $b^2 \ge 4ac$; $\beta^2 \ge 4\alpha\gamma$ (vì các phương trình $f(x) = 0$ và $g(x) = 0$ có nghiệm) và $g(x) \ne 0$ trên đoạn $[0, 2]$ nên

$$g(0)g(2) = \gamma(4\alpha + 2\beta + \gamma) > 0. \qquad (2)$$

Viết lại $(1)$ dưới dạng:

$$\Delta = (\alpha + \beta + \gamma)^2(b^2 - 4ac) + 4ac\left[(\alpha + \beta + \gamma)^2 - \gamma(4\alpha + 2\beta + \gamma)\right] \ge 0. \qquad (1')$$

Nếu $ac \le 0$ thì $(1)$ luôn luôn đúng (theo $(2)$).

Xét $ac > 0$. Khi đó $(1')$ sẽ đúng nếu ta chỉ ra được rằng

$$(\alpha + \beta + \gamma)^2 - \gamma(4\alpha + 2\beta + \gamma) \ge 0 \qquad (3)$$

hay

$$\alpha^2 + \beta^2 + 2\alpha\beta - 2\alpha\gamma \ge 0. \qquad (3')$$

Vì $g(x) = 0$ có nghiệm và $g(x) \ne 0$ trên đoạn $[0, 2]$ nên phương trình $g(x) = 0$ có các nghiệm nằm ngoài đoạn $[0, 2]$. Ta chia ra ba trường hợp để xét:

1. **Các nghiệm $x_1, x_2$ của phương trình $g(x) = 0$ đều nhỏ hơn $0$.** Khi đó:

$$\begin{cases} x_1 x_2 > 0 \\ x_1 + x_2 < 0 \end{cases} \quad \text{hay} \quad \begin{cases} \gamma/\alpha > 0 \\ -\beta/\alpha < 0. \end{cases}$$

Suy ra $\alpha, \beta, \gamma$ cùng dấu. Vì vậy $|\alpha + \beta + \gamma| \ge |\beta + \gamma|$ hay

$$(\alpha + \beta + \gamma)^2 \ge (\beta + \gamma)^2 = \beta^2 + 2\beta\gamma + \gamma^2 \ge 4\alpha\gamma + 2\beta\gamma + \gamma^2 = \gamma(4\alpha + 2\beta + \gamma).$$

Suy ra $(3)$ đúng.

2. **Các nghiệm $x_1, x_2$ đều lớn hơn $2$.** Khi đó $\alpha g(2) > 0$ và $(x_1 + x_2)/2 > 2$, hay

$$\begin{cases} \alpha(4\alpha + 2\beta + \gamma) > 0 \\ -\beta/\alpha > 4 \end{cases} \implies \begin{cases} \alpha(4\alpha + 2\beta + \gamma) > 0 \\ \alpha(\beta + \gamma) > 0. \end{cases}$$

Suy ra $\alpha$ và $\beta + \gamma$ cùng dấu. Vậy $|\alpha + \beta + \gamma| \ge |\beta + \gamma|$ hay $(\alpha + \beta + \gamma)^2 \ge (\beta + \gamma)^2 \ge \gamma(4\alpha + 2\beta + \gamma)$ (lặp lại cách chứng minh ở trường hợp 1).

3. **Các số $0$ và $2$ nằm trong khoảng hai nghiệm $x_1$ và $x_2$.** Khi đó $\alpha g(0) < 0$. Do vậy $\alpha\gamma < 0$, vì vậy $(3')$ luôn luôn đúng.

*N. Đ. M.*

## Bài 10/132

**Đề bài.** Chứng minh rằng có hình hộp mà tất cả các mặt của nó là hình thoi bằng nhau có góc bằng $60^\circ$.

Các thiết diện thẳng của hình hộp đó là hình gì? Có bao nhiêu thiết diện thẳng là hình thoi?

**Lời giải** *(của Lê Thanh Hà — lớp 11CT, trường Lam Sơn, Thanh Hóa).*

Ta chứng minh bằng cách chỉ ra một cách dựng hình hộp thỏa mãn điều kiện của đầu bài.

Trước tiên ta dựng một tứ diện đều $ABDA'$ có cạnh $a$ rồi dựng các hình bình hành $ABCD$, $AA'B'B$ và $AA'D'D$. Sau đó dựng hình bình hành $BB'C'C$. Hình $ABCD.A'B'C'D'$ là hình hộp thỏa mãn điều kiện của đề bài (các bạn tự chứng minh).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/135/figures/fig-03-bai10-132.svg' | relative_url }}" alt="Hình vẽ Bài 10/132: Hình hộp thoi ABCD.A'B'C'D' và thiết diện thẳng hình ngũ giác EFGHK">
</figure>

Cho $M$ là điểm giữa của $AB$, $N$ là điểm giữa của $CD$ thì vì các tam giác $ABD$, $ABA'$ là tam giác đều nên nếu ta cắt hình hộp $ABCD.A'B'C'D'$ bởi một mặt phẳng vuông góc với các cạnh bên $AB, CD, C'D', B'A'$ tại $M$ thì thiết diện thẳng sẽ là tam giác cân $A'MD$.

Nếu mặt phẳng vuông góc $\alpha$ cắt hình hộp tại $N$ thì do các tam giác $DBC$ và $DD'C$ là các tam giác đều nên thiết diện thẳng đi qua $B, D'$ và $P$ (là điểm giữa của $A'B'$), là một hình thoi có cạnh bằng chiều cao $BN$ của tam giác đều $DBC$.

Nếu mặt phẳng vuông góc $\alpha$ cắt hình hộp tại một điểm $E$ nằm giữa $M$ và $B$ thì thiết diện thẳng sẽ là hình ngũ giác như ngũ giác $EFGHK$.

Nếu mặt phẳng vuông góc $\alpha$ cắt hình hộp tại một điểm nằm trong khoảng từ $A$ đến $M$ ta được các thiết diện thẳng là các tam giác cân.

Nếu mặt phẳng vuông góc $\alpha$ cắt hình hộp tại các điểm trên $D'C'$ tình hình xảy ra cũng tương tự.

Tóm lại các thiết diện thẳng của hình hộp sẽ có dạng là các hình tam giác cân, các hình ngũ giác và chỉ có một thiết diện thẳng là hình thoi.

*N. Đ. T.*
