---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 299)"
slug: "08-giai-bai-ky-truoc-299"
section: "Giải bài kì trước"
author: "Nguyễn Huy Đoan, Vũ Đình Hòa, Việt Hải, Vũ Kim Thủy, Hồ Quang Vinh, Đặng Hùng Thắng, Nguyễn Minh Đức, Nguyễn Văn Mậu, Nguyễn Minh Hà, Nguyễn Đăng Phất, Mai Anh"
issue: 303
month: "09"
year: 2002
magazine_pages: "14–21"
pages: "14–21"
lang: vi
permalink: /thtt/303/08-giai-bai-ky-truoc-299/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/303/photos/banner-giai-bai-ky-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kì trước">
</figure>

## Bài T1/299

*Giải phương trình nghiệm nguyên: $x^{2002} + y^{2002} = 2003^{2001}(x^3 + y^3)\;(1)$.*

**Lời giải.** Giả sử $(x, y)$ là một nghiệm nguyên của phương trình. Từ $(1)$ ta suy ra $(x^{2002} + y^{2002}) \vdots 2003\;(2)$.

Vì $2003$ là số nguyên tố, theo ĐL Phec-ma có:
$$a^{2002} \equiv 0 \pmod{2003} \iff a \equiv 0 \pmod{2003}, \qquad a^{2002} \equiv 1 \pmod{2003} \iff (a, 2003) = 1.$$
Vì vậy, $(2)$ xảy ra khi và chỉ khi $x^{2002} \equiv y^{2002} \equiv 0 \pmod{2003}$, tức là $x \vdots 2003$ và $y \vdots 2003\;(*)$.

Đặt $x = 2003x_1,\; y = 2003y_1$ (với $x_1, y_1$ nguyên), thế vào $(1)$ rồi thu gọn, ta được:
$$x_1^{2002} + y_1^{2002} = 2003^2(x_1^3 + y_1^3) \qquad (3)$$
Từ $(3)$ ta lại có $(x_1^{2002} + y_1^{2002}) \vdots 2003$. Lý luận tương tự trên, ta suy ra $x_1 \vdots 2003$ và $y_1 \vdots 2003$. Đặt $x_1 = 2003x_2$ và $y_1 = 2003y_2$ ($x_2, y_2$ nguyên), thế vào $(3)$ rồi thu gọn, ta được:
$$2003^{1997}(x_2^{2002} + y_2^{2002}) = x_2^3 + y_2^3 \qquad (4)$$
Mặt khác, dễ thấy $2003^{1997}a^{2002} \ge a^3$ (đẳng thức chỉ xảy ra khi $a = 0$). Bởi vậy, $(4)$ chứng tỏ rằng $x_2 = 0$ và $y_2 = 0$, kéo theo $x = 0$ và $y = 0$.

Ngược lại, dễ thấy $(x; y) = (0; 0)$ là một nghiệm của $(1)$. Vậy phương trình đã cho có một nghiệm duy nhất là $(x; y) = (0; 0)$.

*Nhận xét:* 1) Trong số 95 bài giải gửi đến tòa soạn, chỉ có 68 bài giải đúng. 2) Sai sót thường gặp: ngộ nhận có thể tiếp tục chia mãi cho $2003$, hoặc dùng sai đẳng thức $x^n + y^n$ cho $n = 2002$ chẵn. 3) Tổng quát: Phương trình $x^{2n} + y^{2n} = p^m(x^k + y^k)$, trong đó $p$ là số nguyên tố dạng $4q + 3$, $n, m, k$ nguyên dương thỏa mãn $\dfrac{m}{2} + k \le 2n < m + k$ có nghiệm nguyên duy nhất là $(0; 0)$. *(Các bạn có lời giải tốt: Ngô Nhất Sơn, Tạ Bảo Trung, Nguyễn Quang Huy, Nguyễn Xuân Trường, Vũ Văn Quang, Trương Ngọc Cương, Đào Thị Huệ, Bùi Ngọc Khôi, Phạm Quỳnh Anh, Nguyễn Duy Mạnh, Vũ Nhật Minh, Đinh Xuân Tuyên, Bùi Khắc Kiên, Nguyễn Ngọc Hòa, Trịnh Thành Đông, Đinh Viết Tú, Bùi Lê Trọng Thanh, Ngô Thanh Hoàng, Nguyễn Minh Luân, Phan Đình Tùng...)* — **Nguyễn Huy Đoan**

---

## Bài T2/299

*Cho hai số dương $m, n$ với $m < n$. Chứng minh rằng:*
$$\frac{a}{b + c} + \frac{b}{c + a} + \frac{c}{a + b} \le \frac{3}{2} + \frac{(n - m)^2}{2m(n + m)}$$
*trong đó các số $a, b, c$ thỏa mãn $m \le a, b, c \le n$. Đẳng thức xảy ra khi nào?*

**Lời giải** *(của bạn Phan Thành Việt, 8D, THCS Lương Thế Vinh, Phú Yên).*

Không mất tổng quát giả sử $a \ge b \ge c$. Đặt $x = b + c,\; y = c + a,\; z = a + b$. Ta có $x \le y \le z$. Suy ra:
$$\left(1 - \frac{y}{x}\right)\left(1 - \frac{z}{y}\right) + \left(1 - \frac{x}{y}\right)\left(1 - \frac{y}{z}\right) \ge 0 \qquad (*)$$
với đẳng thức xảy ra chỉ khi $x = y$ hoặc $z = y$. Từ $(*)$ qua biến đổi đơn giản có:
$$\frac{y + z}{x} + \frac{x + z}{y} + \frac{x + y}{z} \le 2\left(\frac{x}{y} + \frac{z}{x}\right) + 2$$
hay là:
$$2\left(\frac{a}{b + c} + \frac{b}{c + a} + \frac{c}{a + b}\right) + 3 \le 2\frac{(z - x)^2}{xz} + 6 \qquad (1)$$
Mặt khác $0 \le \dfrac{z - x}{x} = \dfrac{a - c}{b + c} \le \dfrac{n - m}{2m}$ và $0 \le \dfrac{z - x}{z} = \dfrac{a - c}{a + b} \le \dfrac{a - c}{a + c} \le \dfrac{n - c}{n + c} \le \dfrac{n - m}{n + m}$, cho nên:
$$\frac{(z - x)^2}{xz} \le \frac{(n - m)^2}{2m(n + m)} \qquad (2)$$
Từ $(1)$ và $(2)$ ta có:
$$\frac{a}{b + c} + \frac{b}{c + a} + \frac{c}{a + b} \le \frac{3}{2} + \frac{(n - m)^2}{2m(n + m)}.$$
Đẳng thức chỉ xảy ra khi có một trong $3$ số $a, b, c$ bằng $n$ và hai số còn lại bằng $m$. *(Các bạn chỉ ra được điều kiện đẳng thức: Nguyễn Trường Thọ, Nguyễn Quang Huy, Nguyễn Duy Mạnh, Doãn Thị Kim Huế, Phạm Huy).* — **Vũ Đình Hòa**

---

## Bài T3/299

*Giải hệ phương trình:*
$$\begin{cases} 12x^2 - 48x + 64 = y^3 & (1) \\ 12y^2 - 48y + 64 = z^3 & (2) \\ 12z^2 - 48z + 64 = x^3. & (3) \end{cases}$$

**Lời giải.** (Tất cả các bạn đều phát hiện và giải trong trường hợp ở phương trình (3) số mũ của $z$ là $2$ chứ không phải $3$.)

Giả sử bộ ba số $(x, y, z)$ là nghiệm của hệ phương trình trên thì dễ thấy $(y, z, x)$ và $(z, x, y)$ cũng là nghiệm của hệ PT này, do đó có thể giả sử $x$ là số lớn nhất: $x \ge y$ và $x \ge z\;(4)$.

Từ $12x^2 - 48x + 64 = 12(x - 2)^2 + 16 \ge 16$ suy ra $y > 2$. Tương tự $z > 2,\; x > 2\;(5)$.

Trừ theo từng vế $(1)$ và $(3)$ được:
$$x^3 - y^3 = 12(z^2 - x^2) - 48(z - x) = 12(z - x)(z + x - 4) \qquad (6)$$
Theo $(4), (5)$ có $x^3 - y^3 \ge 0$, $z - x \le 0$, $z + x - 4 > 0$ nên từ $(6)$ suy ra $x = y = z\;(7)$. Thay vào $(1)$ được $x^3 - 12x^2 + 48x - 64 = 0 \iff (x - 4)^3 = 0 \iff x = 4$. Từ $(7)$ suy ra hệ phương trình có nghiệm duy nhất là $(4, 4, 4)$.

*(Các bạn có lời giải gọn: Nguyễn Thùy Linh, Phan Tuấn Anh, Nguyễn Lệnh Quân, Nguyễn Văn Huyên, Nguyễn Thanh Tùng, Nguyễn Thị Mai, Vũ Thị Kim Thúy, Phạm Duy Thành, Dương Đỗ Nhuận, Trần Phan Bình, Trần Văn, Nguyễn Nam, Nguyễn Ngọc Tú, Trần Nguyên Công).* — **Việt Hải**

---

## Bài T4/299

*Cho tam giác cân $ABC$ ($AB = AC$). Lấy điểm $P$ nào đó trên đường thẳng $BC$ ($P$ khác $B, C$). Gọi $M, N$ lần lượt là điểm đối xứng của $P$ qua $AB, AC$. Dựng hình bình hành $MPNQ$. Chứng minh rằng điểm $Q$ luôn nằm trên một đường thẳng khi $P$ di chuyển trên đường thẳng $BC$.*

**Lời giải.** Xét $P$ nằm trong đoạn $BC$. Gọi $C', B'$ lần lượt là điểm đối xứng của $C$ và $B$ qua $AB, AC$. Như vậy $C', B'$ cố định. Gọi $W$ là giao của $CC'$ và $BB'$. Ta có $B, M, C'$ thẳng hàng; $C, N, B'$ thẳng hàng. Kẻ $NQ \parallel CC'$ ($Q \in B'C'$) và $MK \parallel BB'$ ($K \in CC'$).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/303/figures/fig-t4-299.svg' | relative_url }}" alt="Hình vẽ giải bài T4/299">
</figure>

Áp dụng định lí Ta-lét cho các đường thẳng song song ta có:
$$\frac{QB'}{QC'} = \frac{B'N}{NC} = \frac{BP}{PC} = \frac{BM}{MC'} = \frac{KW}{KC'}.$$
Từ $\dfrac{QB'}{QC'} = \dfrac{KW}{KC'}$ suy ra $QK \parallel B'W$ tức $M, K, Q$ thẳng hàng. Do đó $MPNQ$ là hình bình hành và $Q$ nằm trên đường thẳng cố định $B'C'$. Nếu $P$ nằm ngoài đoạn $BC$ chứng minh tương tự. Vậy $Q$ luôn nằm trên đường thẳng cố định $B'C'$ khi $P$ di chuyển trên $BC$.

*Nhận xét:* Chứng minh trên không dùng tới giả thiết tam giác $ABC$ là cân; bài toán vẫn đúng với tam giác bất kì. Trong trường hợp $\triangle ABC$ cân thì $B'C' \parallel BC$, $\triangle ABC$ đều thì $B'C' \parallel BC$ và đi qua $A$. *(Các bạn có lời giải tốt: Lưu Thị Thu Trang, Nguyễn Quang Huy, Đỗ Đình Khanh, Nguyễn Duy Mạnh, Nguyễn Hoàng Việt, Vũ Nhật Minh, Đinh Xuân Tuyên, Ngô Hải Đăng, Lê Khánh Chương, Nguyễn Thị Ngọc Thảo).* — **Vũ Kim Thủy**

---

## Bài T5/299

*Cho đường tròn tâm $O$ đường kính $MN$ cố định và một điểm $A$ nằm trong đoạn $MN$. Gọi $\delta$ là tiếp tuyến của đường tròn với tiếp điểm $N$. Đường tròn tâm $T$ nào đó thuộc $\delta$, đi qua $A$, cắt đường tròn tâm $O$ tại $E$ và $F$, cắt $\delta$ tại $B$ và $C$. Chứng minh rằng khi điểm $T$ di chuyển trên $\delta$ thì:*
1) *Đường thẳng $EF$ luôn đi qua một điểm cố định.*
2) *Đường thẳng $PQ$ luôn đi qua một điểm cố định, trong đó $P, Q$ là các giao điểm của $MB, MC$ với đường tròn tâm $O$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/303/figures/fig-t5-299.svg' | relative_url }}" alt="Hình vẽ giải bài T5/299">
</figure>

a) Gọi $I$ là giao điểm của $EF$ với $MN$, $H$ là giao điểm của $MN$ với đường tròn $(T)$. Đặt $AI = x,\; MA = a,\; AN = NH = b$ ($a, b$ là các độ dài không đổi). Từ $\triangle AIF \backsim \triangle EIH$ và $\triangle MIF \backsim \triangle EIN$ ta có $AI \cdot IH = EI \cdot IF = MI \cdot IN$ hay:
$$x(2b - x) = (a + x)(b - x) \implies x = \frac{ab}{a + b} \implies I \text{ cố định (đpcm).}$$

b) Gọi $J$ là giao điểm của $PQ$ với $MN$. Ta có $\triangle MJQ \backsim \triangle PJN \implies \dfrac{MJ}{PJ} = \dfrac{JQ}{JN} = \dfrac{MQ}{PN}$, suy ra:
$$\left(\frac{MJ}{PJ}\right)\left(\frac{JQ}{JN}\right) = \frac{MQ^2}{PN^2} \qquad (1)$$
Tương tự từ $\triangle MJP \backsim \triangle QJN$ ta có:
$$\frac{MJ \cdot PJ}{QJ \cdot JN} = \frac{MP^2}{QN^2} \qquad (2)$$
Từ $(1), (2)$ suy ra:
$$\frac{MJ^2}{JN^2} = \frac{MP^2 \cdot MQ^2}{PN^2 \cdot QN^2} = \frac{MP^2 \cdot MQ^2}{(MP \cdot PB)(MQ \cdot CQ)} = \frac{MP \cdot MQ}{PB \cdot QC} \qquad (3)$$
Mặt khác $\dfrac{MN^2}{NB^2} = \dfrac{MP \cdot MB}{PB \cdot MB} = \dfrac{MP}{PB}$; $\dfrac{MN^2}{NC^2} = \dfrac{MQ}{QC}$, do vậy:
$$\frac{MN^4}{NB^2 \cdot NC^2} = \frac{MP \cdot MQ}{PB \cdot QC} \qquad (4)$$
Từ $(3), (4)$ suy ra:
$$\frac{MJ^2}{JN^2} = \frac{MN^4}{NB^2 \cdot NC^2} = \frac{MN^4}{NA^4} \quad (\text{do } \triangle ANB \backsim \triangle CNH) \quad \text{hay } \frac{MJ}{JN} = \frac{MN^2}{NA^2} \text{ (không đổi).}$$
Điểm $J$ chia $MN$ theo một tỉ số không đổi nên $J$ là điểm cố định (đpcm). *(Các bạn có lời giải đúng và gọn: Bùi Hữu Đức, Phạm Duy Thành, Lê Hoàng Vũ, Ngô Hải Đăng, Đinh Xuân Tuyên, Dương Đỗ Nhuận, Nguyễn Ngọc Tú, Đinh Viết Tú).* — **Hồ Quang Vinh**

---

## Bài T6/299

*Biết rằng $10$ số nguyên tố sau đây lập thành cấp số cộng với công sai $d = 210$: $199, 409, 619, 829, 1039, 1249, 1459, 1669, 1879, 2089$. Chứng minh rằng không tồn tại cấp số cộng gồm $11$ số nguyên tố với công sai $d$ thỏa mãn $1 < d < 2310$.*

**Lời giải** *(của bạn Lưu Thị Thu Trang, 8A, THCS Yên Phong, Bắc Ninh).*

Giả sử tồn tại cấp số cộng gồm $11$ số nguyên tố $(x_i)$ với công sai $1 < d < 2310$, $x_i = a + id$ ($i = 0, 1, 2, \dots, 10$). Ta nhận xét rằng nếu $p$ là số nguyên tố và $(d, p) = 1$ thì dãy số $(x_i + id)$ ($i = 1, 2, \dots, p$) là hệ thặng dư đầy đủ $(\bmod\; p)$ do đó phải có một số chia hết cho $p$. Từ nhận xét đó suy ra $d \vdots 2,\; d \vdots 3,\; d \vdots 5,\; d \vdots 7 \implies d \vdots 210$.

Nếu $d \vdots 11$ thì $d \vdots 2 \cdot 3 \cdot 5 \cdot 7 \cdot 11 = 2310$, trái giả thiết $d < 2310$. Vậy $(d, 11) = 1$. Theo nhận xét trên, trong dãy số nguyên tố $(x_i)$ ($i = 0, 1, \dots, 10$) phải có một số chia hết cho $11$. Suy ra số đó là $11$. Vậy $x_i = 11 + id$ ($i = 0, 1, 2, \dots, 10$) với $d = 210k$ ($k = 1, 2, \dots, 10$). Tuy nhiên với từng giá trị $d$:
- $d = 210 \implies x_1 = 221 = 13 \cdot 17$;
- $d = 420 \implies x_2 = 851 = 23 \cdot 37$;
- $d = 630 \implies x_2 = 1271 = 31 \cdot 41$;
- $d = 840 \implies x_1 = 851 = 23 \cdot 37$;
- $d = 1050 \implies x_3 = 3161 = 109 \cdot 29$;
- $d = 1260 \implies x_1 = 1271 = 31 \cdot 41$;
- $d = 1470 \implies x_2 = 2951 = 227 \cdot 13$;
- $d = 1680 \implies x_1 = 1691 = 89 \cdot 19$;
- $d = 1890 \implies x_2 = 3791 = 223 \cdot 17$;
- $d = 2100 \implies x_4 = 8411 = 13 \cdot 647$.

Vậy dãy số $(a + id)$ ($i = 0, 1, \dots, 10$) không phải gồm toàn các số nguyên tố. *(Các bạn có lời giải tốt: Trương Công Định, Nguyễn Lâm Tuyền, Nguyễn Chí Hiệp, Mai Quang Thành, Nguyễn Cảnh Lâm, Phạm Văn Trung, cùng lớp 10 Toán THPT Trần Phú).* — **Đặng Hùng Thắng**

---

## Bài T7/299

*Giải hệ phương trình:*
$$\begin{cases} x^{19} + y^5 = 1890z + z^{2001} \\ y^{19} + z^5 = 1890x + x^{2001} \\ z^{19} + x^5 = 1890y + y^{2001}. \end{cases}$$

**Lời giải.** Chúng ta sẽ chứng minh hệ phương trình (HPT) trên có nghiệm duy nhất $x = y = z = 0$. Giả sử $(x, y, z)$ là một nghiệm của HPT. Vì khi đó $(-x, -y, -z)$ cũng là một nghiệm của HPT, nên không mất tính tổng quát ta có thể giả thiết có ít nhất hai trong ba số $x, y, z$ không âm. Ví dụ $x \ge 0,\; y \ge 0$. Từ PT thứ nhất ta suy ra $z \ge 0$.

Mặt khác nếu $0 < u \le 1$ thì $1890 + u^{2000} > 2 \ge u^{18} + u^4$; nếu $1 < u$ thì $1890 + u^{2000} > 1 + u^{2000} > 2\sqrt{u^{2000}} = 2u^{1000} > u^{18} + u^4$. Do đó $1890u + u^{2001} > u^{19} + u^5$ với mọi $u > 0$.

Bởi vậy nếu cộng theo từng vế của HPT ta suy ra $x = y = z = 0$ (đpcm). *(Các bạn THCS có lời giải tốt: Tạ Bảo Trung, Lưu Thị Thu Trang, Hoàng Thị Minh Huệ, Phạm Huy, Trần Quốc Hoàn, Lê Đình Huy, Phạm Duy Thành, Nguyễn Tuấn Nam, Hoàng Nghĩa Hào, Lương Thanh Toại, Nguyễn Minh Luân, Tạ Phú Hà Minh).* — **Nguyễn Minh Đức**

---

## Bài T8/299

*Chứng minh bất đẳng thức:*
$$\frac{x_1 + x_2 + \dots + x_n}{n} \le \frac{1}{1 + n(1 - x_1)(1 - x_2)\dots(1 - x_n)}$$
*trong đó $n \ge 2$ và $0 < x_1, x_2, \dots, x_n \le 1$. Đẳng thức xảy ra khi nào?*

**Lời giải.** Đặt $1 - x_i = a_i$ ($i = 1, 2, \dots, n$). Nhận xét rằng $0 \le a_i < 1$ và bất đẳng thức ở đề bài trở thành:
$$\frac{(1 - a_1) + (1 - a_2) + \dots + (1 - a_n)}{n} \le \frac{1}{1 + na_1a_2\dots a_n}$$
hay:
$$(a_1 + a_2 + \dots + a_n)(1 + na_1a_2\dots a_n) \ge n^2 a_1a_2\dots a_n \qquad (1)$$
Theo bất đẳng thức giữa trung bình cộng và trung bình nhân (Cô-si) thì:
$$a_1 + a_2 + \dots + a_n \ge n\sqrt[n]{a_1a_2\dots a_n} \qquad (2)$$
$$1 + na_1a_2\dots a_n \ge 1 + (n - 1)a_1a_2\dots a_n \ge n\sqrt[n]{(a_1a_2\dots a_n)^{n-1}} \qquad (3)$$
Từ $(2)$ và $(3)$ ta thu được $(1) \implies$ đpcm.

Nhận xét rằng đẳng thức ở $(1)$ xảy ra khi và chỉ khi hai vế của $(2)$ cùng bằng $0$, nghĩa là khi $a_1 = a_2 = \dots = a_n = 0$ hay $x_1 = x_2 = \dots = x_n = 1$. *(Nhận xét của bạn Nguyễn Lâm Tuyền: bài ra thừa điều kiện $x_i > 0$).* — **Nguyễn Văn Mậu**

---

## Bài T9/299

*Chứng minh rằng trong tam giác $ABC$ luôn có:*
$$\sin A + \sin B + \sin C \ge \sin^3 A + \sin^3 B + \sin^3 C + \sin A\sin B\sin C.$$

**Lời giải.**

**Cách 1** *(của bạn Trần Ngọc Tuấn Anh, 12A1, khối PTCT–Tin, ĐHSP Hà Nội).* Dùng kí hiệu $\sum, \prod$ thay cho các tổng, tích đối xứng theo $A, B, C$. BĐT đề bài viết dưới dạng:
$$\sum\sin A \ge \sum\sin^3 A + \prod\sin A \qquad (1)$$
$$(1) \iff \sum\sin A \ge \frac{1}{4}\sum(3\sin A - \sin 3A) + \prod\sin A \iff \frac{1}{4}\sum\sin A + \frac{1}{4}\sum\sin 3A \ge \prod\sin A$$
$$\iff \prod\cos\frac{A}{2} - \prod\cos\frac{3A}{2} \ge \prod\sin A \iff \prod\cos\frac{A}{2} - \prod\left(4\cos^3\frac{A}{2} - 3\cos\frac{A}{2}\right) \ge \prod\left(2\sin\frac{A}{2}\cos\frac{A}{2}\right)$$
$$\iff 1 - \prod\left(2(1 + \cos A) - 3\right) \ge 8\prod\sin\frac{A}{2} \iff 1 + \prod(1 - 2\cos A) \ge 2\left(\sum\cos A - 1\right)$$
$$\iff 3 + 1 - 2\sum\cos A + 4\sum\cos B\cos C - 8\prod\cos A \ge 2\sum\cos A$$
$$\iff 4 - 4\sum\cos A + 4\sum\cos B\cos C - 4\prod\cos A \ge 4\prod\cos A \iff \prod(1 - \cos A) \ge \prod\cos A \qquad (2)$$
Nếu $\triangle ABC$ không nhọn thì $\prod\cos A \le 0 < \prod(1 - \cos A) \implies (2)$ đúng $\implies (1)$ đúng.

Nếu $\triangle ABC$ nhọn thì $(2)$ tương đương với:
$$\prod(1 - \cos^2 A) \ge \prod\cos A \prod(1 + \cos A) \iff \prod\sin^2 A \ge \prod\cos A \prod\left(2\cos^2\frac{A}{2}\right)$$
$$\iff \prod\frac{\sin A}{\cos A} \ge \prod\frac{2\cos^2\frac{A}{2}}{\sin A} \iff \prod\tan A \ge \prod\cot\frac{A}{2} \qquad (3)$$
Ta có $\sum\tan A = \sum\dfrac{\tan B + \tan C}{2} \ge \sum\tan\dfrac{B + C}{2} = \sum\cot\dfrac{A}{2}$ (và $\prod\tan A = \sum\tan A$, $\prod\cot\frac{A}{2} = \sum\cot\frac{A}{2}$). Vậy $(3)$ đúng $\implies (2)$ đúng $\implies (1)$ đúng. Đẳng thức xảy ra ở $(1) \iff \triangle ABC$ đều.

**Cách 2.** BĐT tương đương với:
$$4R^2(a + b + c) \ge a^3 + b^3 + c^3 + abc \iff 4R^2 \ge \frac{a^3 + b^3 + c^3 - 3abc}{a + b + c} + \frac{4abc}{a + b + c}$$
$$\iff 4R^2 \ge a^2 + b^2 + c^2 - bc - ca - ab + 8Rr \iff 4R^2 \ge \frac{1}{2}\left[(b - c)^2 + (c - a)^2 + (a - b)^2\right] + 8Rr$$
$$\iff \frac{1}{2} \ge \frac{(b - c)^2 + (c - a)^2 + (a - b)^2}{16R^2} + \frac{r}{R} \qquad (4)$$
Bất đẳng thức trên đúng (Bài T9/224 THTT 2/1996). *(Các bạn có lời giải tốt: Lê Khắc Huyên, Lê Việt Hà, Phạm Minh Hằng, Nguyễn Thanh Hằng, Phạm Tuấn Thành, Phạm Thành Trung, Nguyễn Huy Cung, Phạm Ngọc Sáng, Nguyễn Lâm Tuyền, Đỗ Xuân Doãn, Nguyễn Chí Hiệp).* — **Nguyễn Minh Hà**

---

## Bài T10/299

*Gọi $O$ và $I$ lần lượt là tâm các mặt cầu ngoại tiếp và nội tiếp tứ diện $ABCD$. Năm mặt cầu tâm $Q_1, Q_2, Q_3, Q_4, Q_5$ bán kính bằng nhau, sắp xếp bên trong tứ diện $ABCD$ sao cho các mặt cầu tâm $Q_1, Q_2, Q_3, Q_4$ theo thứ tự tiếp xúc với các mặt của góc tam diện có đỉnh $A, B, C, D$, còn mặt cầu tâm $Q_5$ tiếp xúc với cả $4$ mặt cầu tâm $Q_1, Q_2, Q_3, Q_4$. Chứng minh rằng các điểm $O, I, Q_5$ thẳng hàng.*

**Lời giải** *(Nguyễn Lâm Tuyền, 12T, THPT chuyên Hoàng Văn Thụ, Hòa Bình).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/303/figures/fig-t10-299.svg' | relative_url }}" alt="Hình vẽ giải bài T10/299">
</figure>

Thay $A, B, C, D$ bằng $A_1, A_2, A_3, A_4$. Gọi $R, r$ là bán kính các mặt cầu ngoại và nội tiếp tứ diện $A_1A_2A_3A_4$ và $\rho$ ($\rho < r$) là bán kính các mặt cầu tâm $Q_i$ ($i = 1, 2, 3, 4, 5$).

- Từ giả thiết suy ra mặt phẳng $(Q_iQ_jQ_k)$ song song với mặt phẳng $(A_iA_jA_k)$ ($i \ne j \ne k \in \{1, 2, 3, 4\}$) và nằm cùng phía với tâm $I$, cách $I$ các khoảng $r - \rho$ và $r$. Do đó mặt phẳng $(Q_iQ_jQ_k)$ là ảnh của $(A_iA_jA_k)$ qua phép vị tự $V_I^{\lambda}$ tâm $I$, tỉ số $\lambda = \dfrac{r - \rho}{r}$.
- Mặt khác, mặt cầu $(Q_5, \rho)$ tiếp xúc ngoài với bốn mặt cầu $(Q_i, \rho)$ ($i = 1, 2, 3, 4$) nên khoảng cách từ $Q_5$ đến $Q_i$ ($i \ne 5$) đều bằng $2\rho$; tức $Q_5$ là tâm mặt cầu ngoại tiếp tứ diện $Q_1Q_2Q_3Q_4$.

Từ hai nhận xét trên suy ra phép vị tự $V_I^{\lambda}$ ($\lambda = \dfrac{r - \rho}{r}$) biến tứ diện $A_1A_2A_3A_4$ thành tứ diện $Q_1Q_2Q_3Q_4$, và do đó biến tâm $O$ mặt cầu ngoại tiếp $(A_1A_2A_3A_4)$ thành tâm $Q_5$ mặt cầu ngoại tiếp $(Q_1Q_2Q_3Q_4)$, đồng thời $Q_5$ thẳng hàng với $I, O$ và xác định bởi hệ thức:
$$\overrightarrow{IQ_5} = \frac{r - \rho}{r}\overrightarrow{IO}.$$
Ngoài ra, bán kính $\rho$ được tính từ $\dfrac{r - \rho}{r} = \dfrac{2\rho}{R} \implies \rho = \dfrac{Rr}{R + 2r}$. *(Các bạn có lời giải tốt: Nguyễn Hoàng Thanh, Trần Anh Tuấn, Vũ Quốc Mỹ, Nguyễn Văn Thảo, Lê Việt Hà, Hoàng Ngọc Minh, Nguyễn Ngọc Hà, Bùi Quang Hảo, Nguyễn Thanh Dũng, Vũ Hữu Phương, Nguyễn Tiến Thành, Hoàng Thị Tuyết Mai, Lê Quốc Đô, Phan Tuấn Linh, Nguyễn Danh Tuấn, Nguyễn Huy Cung, Đinh Vũ Quang, Nguyễn Văn Thắng, Phạm Lê Thịnh, Nguyễn Minh Luân, Mạnh Nguyệt Minh, Lưu Anh Tuấn, Trần Võ Huy, Lê Phương).* — **Nguyễn Đăng Phất**

---

## Bài L1/299

*Hai vật hình trụ cấu tạo đồng chất, cùng chiều cao có đường kính tiết diện là $D, d$, được đặt nằm, tiếp xúc nhau trên mặt phẳng ngang. Hệ số ma sát ở mọi mặt tiếp xúc là $k$. Quấn một sợi dây mảnh không dãn quanh trụ lớn và tác dụng vào đầu dây một lực $\vec{F}$ hướng nằm ngang (hình vẽ). Hệ số ma sát $k$ phải có giá trị như thế nào để có thể di chuyển trụ lớn vượt qua trụ nhỏ? Tính giá trị cần thiết của lực $\vec{F}$ để thực hiện được di chuyển trên. Biết $D = 2d$, khối lượng trụ lớn $M = 10\text{ kg}$, lấy $g = 10\text{ m/s}^2$.*

**Lời giải.** Xét hệ ở trạng thái cân bằng giới hạn. Các lực tác dụng vào mỗi vật như trên hình vẽ.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/303/figures/fig-l1-299.svg' | relative_url }}" alt="Hình vẽ giải bài L1/299">
</figure>

Theo phương ngang ta có $F = F_2$. Với trụ nhỏ, nó đứng yên nên ta có (đối với $O_2$):
$$F_2 \cdot \frac{d}{2} = F_1 \cdot \frac{d}{2} \implies F_1 = F_2 = F.$$
Từ các điều kiện $F_2 \le kN_2,\; F_1 \le kN_1 \implies F \le kN_2\;(1)$ và $F \le kN_1\;(2)$.

Lại xét trụ nhỏ, theo phương ngang ta có:
$$N_1\sin\alpha - F_2 - F_1\cos\alpha = 0 \implies N_1 = \frac{F(1 + \cos\alpha)}{\sin\alpha}.$$
Thế vào $(2)$ ta được:
$$k \ge \frac{\sin\alpha}{1 + \cos\alpha} \qquad (3)$$
Với trụ lớn, nó chỉ có thể vượt qua trụ nhỏ nếu quay quanh tâm tức thời $I$, do đó:
$$F(R + R\cos\alpha) = MgR\sin\alpha \implies F = Mg\frac{\sin\alpha}{1 + \cos\alpha} \qquad (4)$$
Mặt khác $N_2 = (M + m)g$ nên kết hợp với $(1)$ ta được:
$$k \ge \frac{M}{M + m}\cdot\frac{\sin\alpha}{1 + \cos\alpha} \qquad (5)$$
Từ $(3)$ và $(5)$ suy ra $k \ge \dfrac{\sin\alpha}{1 + \cos\alpha}$. Biết $\cos\alpha = \dfrac{R - r}{R + r} = \dfrac{D - d}{D + d} \implies \sin\alpha = \dfrac{2\sqrt{Dd}}{D + d}$. Vậy:
$$k \ge \sqrt{\frac{d}{D}} = \frac{1}{\sqrt{2}}.$$
Từ $(4)$ tìm được $F = \sqrt{\dfrac{d}{D}} \cdot Mg = 50\sqrt{2}\text{ (N)}$. *(Các em có lời giải đúng: Lê Hữu Hà, Lê Đức Đạt, Nguyễn Xuân Đức, Lê Duy Cường, Nguyễn Tuấn Linh).* — **Mai Anh**

---

## Bài L2/299

*Trong thí nghiệm I-âng, khoảng cách hai khe là $a = 1\text{ mm}$. Màn quan sát $E$ song song, cách mặt phẳng chứa hai khe là $D = 2\text{ m}$. Điểm $A$ nằm trên đường trung trực của $S_1S_2$, cách trung điểm $I$ của $S_1S_2$ là $d = 40\text{ cm}$. Nguồn $S$ phát ra ánh sáng đơn sắc, chuyển động tròn đều xung quanh $A$ với bán kính quỹ đạo $r = 2\text{ mm}$ (coi $r \ll d$) và vận tốc $v = 3{,}14\text{ mm/s}$ trong mặt phẳng chứa $AI$ và vuông góc với mặt phẳng chứa hai khe; ban đầu $S$ ở trên $IA$.*
a) *Hỏi vân sáng trung tâm dịch chuyển như thế nào?*
b) *Ngay sau $S_1, S_2$ đặt hai bản mặt song song có bề dày và chiết suất tương ứng $l_1 = 10\text{ }\mu\text{m},\; n_1 = 1{,}7$ và $l_2 = 5\text{ }\mu\text{m},\; n_2 = 1{,}6$. Hỏi vân trung tâm dịch chuyển như thế nào?*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/303/figures/fig-l2-299.svg' | relative_url }}" alt="Hình vẽ giải bài L2/299">
</figure>

a) Xét $S$ ở vị trí như trên hình vẽ. Nối $SI$ cắt màn tại $B$. Theo SGK vật lí 12: $d_2 - d_1 \approx a\sin\alpha$. Từ hình vẽ ta có $d'_2 - d'_1 \approx a\sin\alpha$; suy ra hiệu đường đi của $2$ tia $SS_1B$ và $SS_2B$ là $(d_2 + d'_2) - (d_1 + d'_1) = 0 \implies$ tại $B$ là vân sáng trung tâm.

Khi $S$ chuyển động tròn quanh tâm $A$, vì $r \ll d$ nên coi khoảng cách $SI \approx d = 40\text{ cm} = \text{const}$. Theo phương song song với màn, ta coi $S$ dao động điều hòa với phương trình $y = a_0\sin\omega t$ (do ban đầu $S$ ở trên $IA$ nên $\varphi = 0$), với $a_0 = 2\text{ mm}$, $\omega = \dfrac{v}{r} = \dfrac{\pi}{2}\text{ rad/s}$. Như vậy $y = 2\sin\!\left(\dfrac{\pi}{2}t\right)\text{ (mm)}$. Theo định lí Ta-lét ta có:
$$y_1 = y\frac{D}{d} = 5y = 10\sin\!\left(\frac{\pi}{2}t\right)\text{ (mm)}.$$
Vân sáng trung tâm dao động điều hòa xung quanh $H$ với phương trình $y_1 = 10\sin\!\left(\dfrac{\pi}{2}t\right)\text{ (mm)}$.

b) Khi có bản mặt song song, ánh sáng đi qua bản mặt song song tương đương với sự kéo dài đường đi thêm $l(n - 1)$, do đó hiệu đường đi kéo dài thêm $\Delta = l_2(n_2 - 1) - l_1(n_1 - 1)$. Xét cụ thể vân trung tâm khi $S$ ở trên $AI$, hiệu đường đi từ $S$ tới một vân sáng $B'$ trên màn là:
$$\Delta' = \frac{ax}{D} + l_2(n_2 - 1) - l_1(n_1 - 1).$$
Suy ra độ dịch chuyển của vân trung tâm ($\Delta' = 0$):
$$x_0 = \frac{\left[l_1(n_1 - 1) - l_2(n_2 - 1)\right]D}{a} = 8\text{ mm}.$$
Như vậy, khi có hai bản mặt song song, khi $S$ chuyển động tròn quanh $A$, vân trung tâm dao động điều hòa với phương trình $y_2 = 8 + 10\sin\!\left(\dfrac{\pi}{2}t\right)\text{ (mm)}$ (gốc tại $H$). *(Các em có lời giải đúng: Hồ Quốc Huy, Phạm Cung Sơn, Nguyễn Thanh Phúc, Hoàng Ngọc Tuấn).* — **Mai Anh**
