---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 297)"
slug: "09-giai-bai-ky-truoc-297"
section: "Giải bài kì trước"
author: "Nhiều tác giả"
issue: 301
month: "07"
year: 2002
magazine_pages: "14–21"
pages: "14–21"
lang: vi
permalink: /thtt/301/09-giai-bai-ky-truoc-297/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/301/photos/banner-giai-bai-ky-truoc.webp' | relative_url }}" alt="Giải bài kì trước">
</figure>

## Bài T1/297

*Tìm ba số nguyên $a$ sao cho biểu thức sau có cùng một giá trị: $a^3 - 12a^2 + 47a$.*

**Lời giải.** Đề bài yêu cầu tìm 3 giá trị nguyên phân biệt $a, b, c$ của biến $x$ sao cho biểu thức $x^3 - 12x^2 + 47x$ có cùng một giá trị $k$:
$$a^3 - 12a^2 + 47a = b^3 - 12b^2 + 47b = c^3 - 12c^2 + 47c = k. \qquad (1)$$

*Cách 1.* Từ đẳng thức bên trái của (1) có:
$$a^3 - b^3 - 12(a^2 - b^2) + 47(a - b) = 0 \implies (a - b)(a^2 + ab + b^2 - 12a - 12b + 47) = 0.$$
Vì $a \ne b$ nên:
$$a^2 + ab + b^2 - 12a - 12b + 47 = 0. \qquad (2)$$
Tương tự ta có:
$$a^2 + ac + c^2 - 12a - 12c + 47 = 0, \qquad (3)$$
$$b^2 + bc + c^2 - 12b - 12c + 47 = 0. \qquad (4)$$
Trừ từng vế của (2) và (3) và biến đổi được $(b - c)(a + b - c - 12) = 0$. Vì $b \ne c$ nên:
$$a + b + c = 12. \qquad (5)$$
Cộng theo từng vế của (2), (3), (4) được $2(a^2 + b^2 + c^2) + ab + ac + bc - 24(a + b + c) + 141 = 0$. Từ đó và (5) có $2(a^2 + b^2 + c^2) + ab + ac + bc = 147$. Kết hợp với $(a + b + c)^2 = 144$ có:
$$a^2 + b^2 + c^2 - (ab + ac + bc) = 3 \qquad (6)$$
$$\implies (a - b)^2 + (b - c)^2 + (c - a)^2 = 6 = 1^2 + 1^2 + 2^2. \qquad (7)$$
Giả sử $a < b < c$, từ (7) suy ra $a = 3,\; b = 4,\; c = 5$. Các số nguyên này thỏa mãn đề bài với $k = 60$.

*Cách 2.* Theo (1) thì $a, b, c$ là 3 nghiệm phân biệt của phương trình $x^3 - 12x^2 + 47x - k = 0$ (8) và $(x - a)(x - b)(x - c) = 0$ (9). Khai triển (9) và so sánh với (8) suy ra $a + b + c = 12$ (5) và $ab + ac + bc = 47$ (10). Từ (5) và (10) suy ra (6) rồi làm như ở cách 1.

*Nhận xét.* Hai cách giải trên chỉ dùng kiến thức lớp 8. Một số bạn dùng điều kiện $\Delta = (b - 12)^2 - 4(b^2 - 12b + 47) \ge 0 \implies 3(b - 4)^2 \le 8$ suy ra giá trị của $b$. Lưu ý cách viết $a^3 - 12a^2 + 47a = (a - 3)(a - 4)(a - 5) + 60$ chỉ mới chứng tỏ $3, 4, 5$ thỏa mãn chứ chưa khẳng định ngoài bộ đó không còn bộ khác. Bạn Nguyễn Trường Thọ (9A, THCS Giấy, Phong Châu, Phù Ninh, Phú Thọ) đã nêu bài toán tổng quát với $a^3 - 3ba + (3b^2 - 1)a$. *(Danh sách 26 bạn có lời giải gọn được biểu dương — Việt Hải).*

## Bài T2/297

*Tìm giá trị nhỏ nhất của biểu thức $\dfrac{a^2}{1 - a} + \dfrac{b^2}{1 - b} + \dfrac{1}{a + b} + a + b$, trong đó $a, b$ là hai số thực dương thỏa mãn điều kiện $a + b < 1$.*

**Lời giải.** Đặt
$$M = \frac{a^2}{1 - a} + \frac{b^2}{1 - b} + \frac{1}{a + b} + a + b = \frac{a^2}{1 - a} + 1 + a + \frac{b^2}{1 - b} + 1 + b + \frac{1}{a + b} - 2 = \frac{1}{1 - a} + \frac{1}{1 - b} + \frac{1}{a + b} - 2.$$
Áp dụng BĐT Bu-nhi-a-cốp-xki có:
$$\left(\frac{1}{1 - a} + \frac{1}{1 - b} + \frac{1}{a + b}\right)\left((1 - a) + (1 - b) + (a + b)\right) \ge (1 + 1 + 1)^2 \implies \frac{1}{1 - a} + \frac{1}{1 - b} + \frac{1}{a + b} \ge \frac{9}{2}$$
nên $M \ge \dfrac{9}{2} - 2 = \dfrac{5}{2}$. Vậy GTNN của biểu thức $M$ là $\dfrac{5}{2}$, đạt được khi $a = b = \dfrac{1}{3}$.

*Nhận xét.* Nhiều bạn đã phát biểu và giải bài toán tổng quát cho $a_1, a_2, \dots, a_n > 0$ với $a_1 + a_2 + \dots + a_n < 1$: tìm GTNN của $M = \sum_{i=1}^n \dfrac{a_i^2}{1 - a_i} + \dfrac{1}{a_1 + \dots + a_n} + a_1 + \dots + a_n$ (Đáp số: $\min M = \dfrac{2n + 1}{n}$). *(Nhiều bạn giải tốt được biểu dương — Tố Nguyên).*

## Bài T3/297

*Chứng minh bất đẳng thức*
$$\frac{a_1^2}{a_2 + a_3 + a_4} + \frac{a_2^2}{a_3 + a_4 + a_5} + \frac{a_3^2}{a_4 + a_5 + a_1} + \frac{a_4^2}{a_5 + a_1 + a_2} + \frac{a_5^2}{a_1 + a_2 + a_3} \ge \frac{\sqrt{5}}{3}$$
*trong đó $a_1, a_2, a_3, a_4, a_5$ là 5 số dương thỏa mãn điều kiện $a_1^2 + a_2^2 + a_3^2 + a_4^2 + a_5^2 \ge 1$.*

**Lời giải** *(của bạn Nguyễn Ngọc Tú, 9B, THCS Lê Đình Kiên, Yên Định, Thanh Hóa).* Đặt $A$ là vế trái của BĐT cần chứng minh, và đặt:
$$B = a_1^2(a_2 + a_3 + a_4) + a_2^2(a_3 + a_4 + a_5) + a_3^2(a_4 + a_5 + a_1) + a_4^2(a_5 + a_1 + a_2) + a_5^2(a_1 + a_2 + a_3),$$
$$C = a_1^2(a_2 + a_3 + a_4)^2 + a_2^2(a_3 + a_4 + a_5)^2 + a_3^2(a_4 + a_5 + a_1)^2 + a_4^2(a_5 + a_1 + a_2)^2 + a_5^2(a_1 + a_2 + a_3)^2,$$
$$D = 3\left[a_1^2(a_2^2 + a_3^2 + a_4^2) + a_2^2(a_3^2 + a_4^2 + a_5^2) + a_3^2(a_4^2 + a_5^2 + a_1^2) + a_4^2(a_5^2 + a_1^2 + a_2^2) + a_5^2(a_1^2 + a_2^2 + a_3^2)\right],$$
$$E = a_1^2 + a_2^2 + a_3^2 + a_4^2 + a_5^2.$$
Do $3(x^2 + y^2 + z^2) \ge (x + y + z)^2$ đúng cho mọi số thực $x, y, z$ cho nên $D \ge C$. $\qquad (1)$

Bằng biến đổi đơn giản ta có:
$$\begin{aligned}
\frac{9}{5}E^2 - D &= \frac{3}{10}\Big[(a_1^2 + a_2^2 - a_3^2 - a_4^2)^2 + (a_2^2 + a_3^2 - a_4^2 - a_5^2)^2 + (a_3^2 + a_4^2 - a_5^2 - a_1^2)^2 \\
&\quad + (a_4^2 + a_5^2 - a_1^2 - a_2^2)^2 + (a_5^2 + a_1^2 - a_2^2 - a_3^2)^2 + (a_1^2 - a_4^2)^2 + (a_1^2 - a_3^2)^2 \\
&\quad + (a_2^2 - a_4^2)^2 + (a_2^2 - a_5^2)^2 + (a_3^2 - a_4^2)^2\Big] \ge 0.
\end{aligned}$$
Cho nên $\dfrac{9}{5}E^2 \ge D$. $\qquad (2)$

Sử dụng bất đẳng thức Bu-nhi-a-cốp-xki ta dễ dàng chứng minh được $A \cdot B \ge E^2$. $\qquad (3)$

Vận dụng bất đẳng thức Bu-nhi-a-cốp-xki ta thu được $B^2 \le EC$. Từ (1) và (2) ta có:
$$B^2 \le EC \le ED \le E \cdot \frac{9}{5}E^2 = \frac{9}{5}E^3. \qquad (4)$$
Từ (3) và (4) ta thu được $A \ge \dfrac{\sqrt{5}}{3}\sqrt{E} \ge \dfrac{\sqrt{5}}{3}$, do $E \ge 1$. Đẳng thức chỉ xảy ra khi $a_1 = a_2 = a_3 = a_4 = a_5 = \dfrac{1}{\sqrt{5}}$.

*Nhận xét.* Đây là bài toán khó, có 12 bạn gửi lời giải, và phần lớn các lời giải thiếu chính xác do giả sử $a_1 \le a_2 \le a_3 \le a_4 \le a_5$ không hợp lệ. *(Vũ Đình Hòa).*

## Bài T4/297

*Đường tròn tâm $O$ bán kính $R$ và đường tròn tâm $O'$ bán kính $R'$ ($R > R'$) tiếp xúc ngoài tại điểm $A$. Góc vuông $xAy$ cắt hai đường tròn ở các điểm $B$ và $C$ (khác $A$). Gọi $H$ là hình chiếu của $A$ trên đường thẳng $BC$. Hãy xác định vị trí các điểm $B, C$ để độ dài $AH$ lớn nhất và tính giá trị đó theo $R, R'$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/301/figures/hinh-t4-297.svg' | relative_url }}" alt="Hình vẽ bài T4/297">
  <figcaption>Hình vẽ bài T4/297</figcaption>
</figure>

**Lời giải.** Kéo dài $AB$ cắt đường tròn $(O')$ ở $D$. Do $\widehat{BAC} = \widehat{CAD} = 90^\circ$ nên $C, O', D$ thẳng hàng. Từ $\widehat{BAC} = 90^\circ$ suy ra $\widehat{OAB} + \widehat{O'AC} = 90^\circ$. Nên $\widehat{OBA} + \widehat{O'CA} = 90^\circ$. Từ đó $\widehat{BOA} + \widehat{CO'A} = 180^\circ$. Chứng tỏ $OB \parallel O'C$.

Từ $A$ kẻ đường thẳng song song với $OB$ cắt $BC$ tại $K$. Theo định lí Ta-lét ta có:
$$\frac{AK}{CD} = \frac{BA}{BD} = \frac{OA}{OO'}.$$
Suy ra $\dfrac{AK}{2R'} = \dfrac{R}{R + R'}$ hay $AK = \dfrac{2RR'}{R + R'}$. Mà $AH \le AK$ nên
$$AH \le \frac{2RR'}{R + R'}.$$
Đẳng thức xảy ra khi $H \equiv K$ tức là khi $B, C$ là tiếp điểm của 2 đường tròn với tiếp tuyến chung của chúng. Điều này xảy ra vì khi $BC$ là tiếp tuyến, kẻ tiếp tuyến chung $Ax$ cắt $BC$ thì $\widehat{BAx} = \widehat{ABx},\; \widehat{CAx} = \widehat{ACx}$ suy ra góc $BAC$ vuông. *(Vũ Kim Thủy).*

## Bài T5/297

*Cho đường tròn tâm $O$ đường kính $EF$. Lấy hai điểm $N, P$ trên đường thẳng $EF$ sao cho $ON = OP$. Từ điểm $M$ nào đó nằm bên trong đường tròn mà không thuộc $EF$, kẻ đường thẳng $MN$ cắt đường tròn tại $A$ và $C$, đường thẳng $MP$ cắt đường tròn tại $B$ và $D$ sao cho $B$ và $O$ nằm khác phía đối với $AC$. Gọi $K$ là giao điểm của $OB$ và $AC$, $Q$ là giao điểm của $EF$ và $CD$. Chứng minh rằng các đường thẳng $KQ, BD$ và $AO$ đồng quy.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/301/figures/hinh-t5-297.svg' | relative_url }}" alt="Hình vẽ bài T5/297">
  <figcaption>Hình vẽ bài T5/297</figcaption>
</figure>

**Lời giải.** Từ $\triangle AMB \sim \triangle DMC$ (g-g) suy ra $\dfrac{AM}{BM} = \dfrac{DM}{CM} \implies AM \cdot CM = BM \cdot DM$. $\qquad (1)$

Từ $\triangle ANE \sim \triangle FNC$ suy ra $\dfrac{AN}{EN} = \dfrac{FN}{CN} \implies AN \cdot CN = EN \cdot FN$. $\qquad (2)$

Tương tự từ $\triangle DPF \sim \triangle EPB$ suy ra $PF \cdot PE = DP \cdot BP$. Mà $EN = PF,\; FN = PE$ nên từ (2), (3) có $AN \cdot CN = DP \cdot BP$. $\qquad (4)$

Từ (1), (4) có:
$$\frac{AM}{AN} \cdot \frac{CM}{CN} = \frac{BM}{BP} \cdot \frac{DM}{DP}. \qquad (5)$$

Đường thẳng qua $M$ song song với $EF$, cắt $OB$ ở $T$, cắt $CD$ ở $R$, cắt $AO$ ở $G$. Đường thẳng $AO$ cắt $BD$ ở $S$. Áp dụng định lí Ta-lét có:
$$\frac{AM}{AN} = \frac{MG}{NO};\quad \frac{CM}{CN} = \frac{MR}{NQ};\quad \frac{BM}{BP} = \frac{MT}{PO};\quad \frac{DM}{DP} = \frac{MR}{PQ}.$$
Thay vào (5) và chú ý $NO = PO$ ta có:
$$\frac{MG}{NQ} = \frac{MT}{PQ} \iff \frac{MG}{MT} = \frac{NQ}{PQ}. \qquad (6)$$
Thay thế $\dfrac{MT}{NO} = \dfrac{KM}{KN}$ và $\dfrac{MG}{PO} = \dfrac{SM}{SP}$ vào (6) được:
$$\frac{KN}{KM} \cdot \frac{SM}{SP} = \frac{NQ}{PQ}. \qquad (7)$$

Giả sử đường thẳng $KS$ và $EF$ cắt nhau tại $X$. Gọi $I, J, H$ lần lượt là chân đường vuông góc hạ từ $N, M, P$ đến đường thẳng $KS$, ta có:
$$\frac{KN}{KM} \cdot \frac{SM}{SP} = \frac{NI}{MJ} \cdot \frac{MJ}{PH} = \frac{NI}{PH} = \frac{NX}{PX}. \qquad (8)$$
So sánh (7) và (8) suy ra $\dfrac{NQ}{PQ} = \dfrac{NX}{PX} \implies \dfrac{NP}{PQ} = \dfrac{NP}{PX} \implies PQ = PX \implies X$ trùng với $Q$, nghĩa là ba điểm $K, S, Q$ thẳng hàng, hay là ba đường thẳng $AO, BD, KQ$ đồng quy tại điểm $S$.

*Nhận xét.* 1) Bài toán đúng khi $N$ nằm trong, nằm trên, nằm ngoài đường tròn ($N$ thuộc đường thẳng $EF$ khác điểm $O$). 2) Dạng tổng quát: Cho đường tròn $(O)$ và dây cung $EF$, $H$ là trung điểm $EF$, $N, P \in EF$ sao cho $HN = HP$, các điểm $A, B, C, D \in (O)$ khác $E, F$. Giả sử $AC$ cắt $BH$ tại $K$, $BD$ cắt $AH$ tại $S$, $CD$ cắt $EF$ tại $Q$, thì $K, S, Q$ thẳng hàng. *(Nguyễn Minh Hà).*

## Bài T6/297

*Cho $a, b$ là các số nguyên dương nguyên tố cùng nhau, chứng minh rằng có đúng $\dfrac{1}{2}(ab - a - b + 1)$ số tự nhiên không biểu diễn được thành dạng $ax + by$ với $x, y$ là các số nguyên không âm.*

**Lời giải** *(của bạn Phan Tuấn Thành, Nguyễn Tiến Thành, 10 Toán, THPT Nguyễn Trãi, Hải Dương).* Bài toán được giải theo ba bước sau:

- **Bước 1.** Với mỗi $n \in \mathbb{N}$ tồn tại $x, y \in \mathbb{Z}$ thỏa mãn $0 \le x \le b - 1$ sao cho $n = ax + by$. Thật vậy vì $(a, b) = 1$ nên tập $\{ax \mid x = 0, 1, \dots, b - 1\}$ lập thành một hệ thặng dư đầy đủ $(\bmod\; b)$. Vậy $\exists x$ với $0 \le x \le b - 1$ sao cho $ax \equiv n \pmod{b} \iff n = ax + by$ với $y \in \mathbb{Z}$.
- **Bước 2.** Mọi số $n > ab - a - b$ đều biểu diễn được dưới dạng $ax + by$ với $x, y \in \mathbb{N}$ (khi đó ta gọi $n$ là *số đẹp*). Thật vậy, theo bước 1 tồn tại $0 \le x \le b - 1$ sao cho $n = ax + by$. Ta có $by = n - ax > ab - a - b - a(b - 1) = -b \implies y > -1 \implies y \ge 0$.
- **Bước 3.** Với mỗi số $n \le m = ab - a - b$ thì $n$ là số đẹp $\iff m - n$ là số không đẹp.
  - *Chứng minh:* Giả sử $n$ là số đẹp $\iff n = ax_0 + by_0$ với $x_0, y_0 \in \mathbb{N}$. Khi đó $m - n = ab - a - b - ax_0 - by_0$. Nếu $m - n$ là số đẹp thì $m - n = ax_1 + by_1$ ($x_1, y_1 \in \mathbb{N}$). Suy ra $ab = a(x_0 + x_1 + 1) + b(y_0 + y_1 + 1)$ (*), nên $(x_0 + x_1 + 1) \;\vdots\; b \implies x_0 + x_1 + 1 \ge b$. Tương tự $y_0 + y_1 + 1 \ge a$. Từ (*) có $ab \ge 2ab$, vô lí. Vậy $m - n$ là số không đẹp.
  - *Đảo lại:* Giả sử $m - n$ là số không đẹp. Theo bước 1 có $m - n = ax + by$ với $0 \le x \le b - 1$ và $y \in \mathbb{Z}$. Vì $m - n$ là số không đẹp nên $y < 0$ hay $y \le -1$. Vậy $n = m - ax - by = ab - a - b - ax - by = a(b - 1 - x) + b(-1 - y)$. Ta có $b - 1 \ge x$ và $-1 \ge y$. Suy ra $n$ là số đẹp.

Từ ba bước trên ta suy ra số các số không đẹp bằng một nửa số các số nguyên trong đoạn $[0, ab - a - b]$ và là
$$\frac{ab - a - b + 1}{2} = \frac{(a - 1)(b - 1)}{2}.$$

*Nhận xét.* Có thể tính trực tiếp số các số đẹp trong đoạn $[0, ab - a - b]$ là $\sum_{k=1}^{b-1} \left[\dfrac{ka}{b}\right] = \dfrac{(a - 1)(b - 1)}{2}$. *(Đặng Hùng Thắng).*

## Bài T7/297

*Tìm giá trị lớn nhất của biểu thức $a_1^2 + a_2^2 + \dots + a_n^2$ ($n > 1$), trong đó các số thực $a_1, a_2, \dots, a_n$ thuộc $[0; 2]$ và thỏa mãn $a_1 + a_2 + \dots + a_n = n$.*

**Lời giải.** Đặt $x_i = a_i - 1,\; i = 1, 2, \dots, n$. Ta có $|x_i| \le 1$ và $x_1 + \dots + x_n = 0$. Khi đó:
$$a_1^2 + a_2^2 + \dots + a_n^2 = (x_1 + 1)^2 + (x_2 + 1)^2 + \dots + (x_n + 1)^2 = n + x_1^2 + x_2^2 + \dots + x_n^2 \le 2n.$$

- *Trường hợp 1:* $n$ chẵn, $n = 2m$. Bất đẳng thức trên trở thành đẳng thức khi và chỉ khi $m$ số $x_i$ bằng $1$ và $m$ số $x_i$ bằng $-1$, tức là $m$ số $a_i$ bằng $0$ và $m$ số $a_i$ bằng $2$.
- *Trường hợp 2:* $n$ lẻ, $n = 2m + 1$ ($m \in \mathbb{N}^*$). Không mất tính tổng quát giả sử $x_1, \dots, x_k \le 0$ và $x_{k+1}, \dots, x_n > 0$. Ta có:
$$x_1^2 + x_2^2 + \dots + x_n^2 \le |x_1| + |x_2| + \dots + |x_n| = -x_1 - \dots - x_k + x_{k+1} + \dots + x_n = 2(x_{k+1} + \dots + x_n) = -2(x_1 + \dots + x_k).$$
Từ đó suy ra $x_1^2 + \dots + x_n^2 \le 2(n - k)$ và $x_1^2 + \dots + x_n^2 \le 2k$. Do đó:
$$x_1^2 + x_2^2 + \dots + x_n^2 \le 2\min\{k, n - k\} \le 2m.$$
Đẳng thức xảy ra khi và chỉ khi có $m$ số $a_i$ bằng $0$, $m$ số $a_i$ bằng $2$, một số $a_i$ bằng $1$.

Trong cả hai trường hợp trên giá trị lớn nhất của biểu thức $a_1^2 + a_2^2 + \dots + a_n^2$ bằng $n + 2\left[\dfrac{n}{2}\right]$. *(Tòa soạn nhận được 250 lời giải, hầu hết đúng — Nguyễn Minh Đức).*

## Bài T8/297

*Tìm mọi giá trị của tham số $a$ để phương trình $ax^2 + 2\cos x = 2$ có đúng 2 nghiệm (phân biệt) trong $\left[0;\; \dfrac{\pi}{2}\right]$.*

**Lời giải.** Nhận xét rằng $x = 0$ luôn luôn là một nghiệm của phương trình. Vậy ta cần xác định các giá trị của $a$ sao cho phương trình $ax^2 + 2\cos x = 2$ (1) có đúng một nghiệm thuộc $\left(0, \dfrac{\pi}{2}\right]$. Viết (1) dưới dạng:
$$\left(\frac{\sin t}{t}\right)^2 = a, \quad t = \frac{x}{2} \in \left(0, \frac{\pi}{4}\right]. \qquad (2)$$
Xét $f(t) = \left(\dfrac{\sin t}{t}\right)^2,\; t \in \left(0, \dfrac{\pi}{4}\right]$. Ta có:
$$f'(t) = 2\frac{\sin t}{t} \cdot \frac{t\cos t - \sin t}{t^2} = 2\frac{\sin t}{t^3}(t - \tan t)\cos t = \frac{\sin 2t}{t^3}(t - \tan t) < 0, \quad t \in \left(0, \frac{\pi}{4}\right].$$
Vậy $f(t)$ là hàm nghịch biến trong $\left(0, \dfrac{\pi}{4}\right)$. Do $\lim_{t \to 0} f(t) = 1$ và $f(t)$ nghịch biến nên để phương trình (2) có một nghiệm trong $\left(0, \dfrac{\pi}{4}\right]$ thì điều kiện cần và đủ là:
$$\frac{8}{\pi^2} = f\left(\frac{\pi}{4}\right) \le a < 1.$$
*Kết luận:* $\dfrac{8}{\pi^2} \le a < 1$. *(Trên 100 bài gửi đến, hầu hết đúng — Nguyễn Văn Mậu).*

## Bài T9/297

*Đường tròn tâm $I$ bán kính $r$ tiếp xúc với ba cạnh $BC = a,\; CA = b,\; AB = c$ của tam giác $ABC$ lần lượt ở các điểm $M, N, P$. Gọi $S$ là diện tích $\triangle ABC$ và $h_a, h_b, h_c$ là độ dài đường cao của $\triangle ABC$ tương ứng với các đỉnh $A, B, C$. Chứng minh rằng:*
1. $4S^2 = ab \cdot MN^2 + bc \cdot NP^2 + ca \cdot PM^2$.
2. $\dfrac{MN^2}{h_a h_b} + \dfrac{NP^2}{h_b h_c} + \dfrac{PM^2}{h_c h_a} = 1$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/301/figures/hinh-t9-297.svg' | relative_url }}" alt="Hình vẽ bài T9/297">
  <figcaption>Hình vẽ bài T9/297</figcaption>
</figure>

**Lời giải.** a) Gọi $K$ là giao điểm của $IC$ với $MN$. Khi đó $MN^2 = 4MK^2 = 4MC^2 \sin^2 \dfrac{C}{2}$, hay:
$$MN^2 = 2(p - c)^2(1 - \cos C) = 2(p - c)^2\left[1 - \frac{a^2 + b^2 - c^2}{2ab}\right] = \frac{4(p - c)^2(p - a)(p - b)}{ab}.$$
Vậy $ab \cdot MN^2 = 4(p - c)^2(p - a)(p - b)$. Tương tự:
$$bc \cdot NP^2 = 4(p - a)^2(p - b)(p - c); \qquad ac \cdot MP^2 = 4(p - b)^2(p - a)(p - c).$$
Từ đó:
$$ab \cdot MN^2 + bc \cdot NP^2 + ac \cdot MP^2 = 4(p - a)(p - b)(p - c)\left[(p - a) + (p - b) + (p - c)\right] = 4S^2.$$

b) Áp dụng kết quả câu a) ta có ngay:
$$\frac{MN^2}{h_a h_b} + \frac{NP^2}{h_b h_c} + \frac{PM^2}{h_c h_a} = \frac{ab \cdot MN^2}{4S^2} + \frac{bc \cdot NP^2}{4S^2} + \frac{ac \cdot MP^2}{4S^2} = 1.$$
*(Rất nhiều bạn giải đúng — Hồ Quang Vinh).*

## Bài T10/297

*Cho tứ diện $OABC$ vuông ở $O$ ($OA, OB, OC$ vuông góc từng đôi một). Gọi $\alpha, \beta, \gamma$ lần lượt là góc hợp bởi các mặt $OBC, OCA, OAB$ với mặt $ABC$. Tìm giá trị lớn nhất của biểu thức*
$$f = \left(\frac{1}{\tan\alpha\tan\beta} + \frac{1}{\tan\beta\tan\gamma} + \frac{1}{\tan\gamma\tan\alpha}\right)^2 + \frac{6}{\tan^2\alpha \cdot \tan^2\beta \cdot \tan^2\gamma}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/301/figures/hinh-t10-297.svg' | relative_url }}" alt="Hình vẽ bài T10/297">
  <figcaption>Hình vẽ bài T10/297</figcaption>
</figure>

**Lời giải 1** *(Hoàng Ngọc Minh, 11A1, THPT chuyên Hùng Vương, Phú Thọ; Phan Thành Nam, 11T2, THPT Lương Văn Chánh, Phú Yên).*
Do $AO \perp (OBC)$, kẻ $OD \perp BC$ thì $AD \perp BC \implies BC \perp (OAD)$. Kẻ $OH \perp AD$, ta có $OH \perp BC$ nên $OH \perp (ABC)$. Từ $AO \perp OD$ và $OH \perp AD$ có $\widehat{AOH} = \widehat{ODH} = \alpha$. Cũng vậy, $\widehat{BOH} = \beta$ và $\widehat{COH} = \gamma$. Do đó $\cos^2\alpha + \cos^2\beta + \cos^2\gamma = 1$ (*), hay là:
$$\frac{1}{1 + \tan^2\alpha} + \frac{1}{1 + \tan^2\beta} + \frac{1}{1 + \tan^2\gamma} = 1. \qquad (1)$$
Từ (1), khai triển rồi rút gọn ta được:
$$\tan^2\alpha + \tan^2\beta + \tan^2\gamma + 2 = \tan^2\alpha \cdot \tan^2\beta \cdot \tan^2\gamma. \qquad (2)$$
Mặt khác, theo BĐT Bu-nhi-a-cốp-xki, ta có:
$$(\tan\alpha + \tan\beta + \tan\gamma)^2 \le 3(\tan^2\alpha + \tan^2\beta + \tan^2\gamma). \qquad (3)$$
Từ (2) và (3) suy ra:
$$\frac{1}{3}(\tan\alpha + \tan\beta + \tan\gamma)^2 + 2 \le \tan^2\alpha \cdot \tan^2\beta \cdot \tan^2\gamma \implies \frac{(\tan\alpha + \tan\beta + \tan\gamma)^2 + 6}{\tan^2\alpha \cdot \tan^2\beta \cdot \tan^2\gamma} \le 3. \qquad (4)$$
Vậy ta được $f \le 3$. Đẳng thức xảy ra khi và chỉ khi $\tan\alpha = \tan\beta = \tan\gamma \iff \alpha = \beta = \gamma \iff HA = HB = HC \iff OA = OB = OC \iff \triangle ABC$ đều. Vậy $f_{\max} = 3$ khi và chỉ khi tứ diện $OABC$ vuông cân ở $O$.

**Lời giải 2** *(của Huỳnh Thị Thùy Lam, 8C1, THCS Phú Lâm, Tuy Hòa, Phú Yên).*
Xác định $OH \perp (ABC)$ và $\alpha, \beta, \gamma$ như lời giải 1, $H$ là trực tâm $\triangle ABC$. Từ đó ta được:
$$\cot\alpha \cdot \cot\beta = \frac{OH^2}{AH \cdot BH} = \frac{AH \cdot HD}{AH \cdot BH} = \frac{HD}{BH} = \sin\widehat{HBC} = \cos\widehat{ACB} = \cos C.$$
Tương tự, $\cot\beta \cdot \cot\gamma = \cos A$ và $\cot\gamma \cdot \cot\alpha = \cos B$. Do đó:
$$f = (\cos A + \cos B + \cos C)^2 + 6\cos A \cos B \cos C.$$
Mặt khác, trong một tam giác $ABC$ bất kì ta có $\cos A + \cos B + \cos C \le \dfrac{3}{2}$ và $\cos A \cos B \cos C \le \dfrac{1}{8}$. Từ đó suy ra $f \le \left(\dfrac{3}{2}\right)^2 + \dfrac{6}{8} = 3$, đẳng thức xảy ra khi và chỉ khi $\triangle ABC$ đều $\iff$ tứ diện $OABC$ vuông cân ở $O$. *(Nguyễn Đăng Phất).*

## Bài L1/297

*Một đoạn mạch điện có sơ đồ như hình dưới. Cho biết $u_{MN} = 127\sqrt{2}\sin 100\pi t\text{ (V)}$; số chỉ của vôn kế $V_1$ lớn gấp đôi số chỉ của vôn kế $V_2$; $R = 50\,\Omega$; $C = 10^{-3}/\pi\text{ (F)}$. Hãy viết biểu thức của cường độ dòng điện tức thời $i$ đi qua đoạn mạch điện trên, biết rằng $u_{MD}$ vuông pha với $u_{DN}$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/301/figures/hinh-l1-297-mach.svg' | relative_url }}" alt="Sơ đồ mạch điện bài L1/297">
  <figcaption>Sơ đồ mạch điện bài L1/297</figcaption>
</figure>

**Lời giải.** Vì $u_{MD}$ vuông pha với $u_{DN}$ nên cuộn dây có điện trở $r$. Vẽ giản đồ véctơ như hình dưới.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/301/figures/hinh-l1-297-vecto.svg' | relative_url }}" alt="Giản đồ véctơ bài L1/297">
  <figcaption>Giản đồ véctơ bài L1/297</figcaption>
</figure>

Ta có $U_{DN}^2 + U_{MD}^2 = U_{MN}^2 = 16129$. Mặt khác, theo đề bài $U_{MD} = 2U_{DN}$, suy ra $U_{DN} = \dfrac{127}{\sqrt{5}}\text{ (V)}$.
Biết $Z_{DN} = \sqrt{R^2 + Z_C^2} = \sqrt{2600}$, suy ra $I = \dfrac{U_{DN}}{Z_{DN}} \approx 1{,}114\text{ (A)} \implies I_0 = I\sqrt{2} \approx 1{,}58\text{ A}$. $u_{DN}$ trễ pha hơn $i$ góc $\varphi_2$ mà $\tan\varphi_2 = \dfrac{Z_C}{R} = \dfrac{1}{5}$. Theo giản đồ véctơ:
$$\tan\alpha = \frac{U_{MD}}{U_{DN}} = 2 = \tan(\varphi_1 + \varphi_2) \implies \tan\varphi_1 = \frac{\tan\alpha - \tan\varphi_2}{1 + \tan\varphi_2 \tan\alpha} = \frac{9}{7} \implies \varphi_1 \approx 0{,}91\text{ rad}.$$
Biểu thức của $i$ là $i = 1{,}58\sin(100\pi t - 0{,}91)\text{ (A)}$. *(Mai Anh).*

## Bài L2/297

*Cho mạch dao động điện từ như hình vẽ: $L = \dfrac{\pi}{4}\text{ H},\; C = \dfrac{10^{-4}}{\pi}\text{ F},\; R = 5\,\Omega$. Do mạch có điện trở thuần $R$ nên dao động tắt dần. Để duy trì dao động người ta làm như sau: Vào thời điểm tụ tích điện cực đại người ta thay đổi khoảng cách 2 bản tụ một lượng $\Delta d$, và khi điện tích của tụ bằng không thì đưa các bản tụ về vị trí ban đầu (cách nhau $d$). Cho rằng thời gian để thay đổi khoảng cách giữa 2 bản tụ là rất nhỏ so với chu kì dao động. Hãy xác định độ biến thiên tương đối $\dfrac{\Delta d}{d}$ để dao động được duy trì.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/301/figures/hinh-l2-297.svg' | relative_url }}" alt="Mạch dao động bài L2/297">
  <figcaption>Mạch dao động điện từ bài L2/297</figcaption>
</figure>

**Lời giải.** Điện tích tức thời của tụ điện có biểu thức $q = A e^{-at}\sin(\omega t + \varphi)$, với $a = \dfrac{R}{2L},\; \omega = \sqrt{\omega_0^2 - a^2},\; \omega_0 = \dfrac{1}{\sqrt{LC}}$. Ở đây ta có $\omega \approx \omega_0 = 200\text{ rad/s}$. Trong mỗi chu kì $T = \dfrac{2\pi}{\omega} \approx \dfrac{\pi}{100}\text{ (s)}$, điện tích của tụ đạt trị số cực đại hai lần.

Giả sử điện tích của tụ đạt trị số cực đại $Q_0$ ở thời điểm $t_0$, khi đó năng lượng dao động là $W_0 = \dfrac{Q_0^2}{2C_0}$, với $C_0 = \dfrac{\varepsilon \varepsilon_0 S}{d}$. Đến thời điểm $t = t_0 + \dfrac{T}{2}$, điện tích của tụ lại có trị số cực đại $Q$ và năng lượng dao động là $W = \dfrac{Q^2}{2C_0}$. Từ đó:
$$\frac{W_0}{W} = \left(\frac{Q_0}{Q}\right)^2 = e^{aT} \implies \frac{\Delta W}{W} = \frac{W - W_0}{W} = 1 - e^{aT} < 0.$$
Để bù vào phần năng lượng hao hụt $\Delta W$ thì ta phải thực hiện công $A = -\Delta W$ để tách xa hai bản tụ điện một lượng $\Delta d$, sao cho năng lượng dao động vẫn bằng $W_0$, khi đó $W_0 = \dfrac{Q^2}{2C}$ với $C = \dfrac{\varepsilon \varepsilon_0 S}{d + \Delta d} \implies \dfrac{A}{W} = \dfrac{W_0 - W}{W} = \dfrac{\Delta d}{d}$.

Từ đó ta có $\dfrac{\Delta d}{d} = e^{aT} - 1 \approx 0{,}1$. *(Mai Anh).*
