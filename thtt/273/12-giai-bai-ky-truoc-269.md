---
layout: thtt_article
title: "Giải bài kì trước (Giải các bài của số 269)"
slug: "12-giai-bai-ky-truoc-269"
section: "Giải bài kì trước"
author: "Tòa soạn THTT"
issue: 273
month: "03"
year: 2000
magazine_pages: "14–21"
pages: "14–21"
lang: vi
permalink: /thtt/273/12-giai-bai-ky-truoc-269/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/273/photos/banner-giai-bai-ky-truoc.webp' | relative_url }}" alt="Giải bài kì trước">
</figure>

## Bài T1/269

Xét số tự nhiên $A_n = 19981998\dots 1998$ được viết trong hệ thập phân bởi $n$ số $1998$ liên tiếp nhau.

a) Chứng tỏ rằng tồn tại số nguyên dương $n < 1998$ sao cho $A_n$ chia hết cho $1999$.

b) Gọi $k$ là số nguyên dương nhỏ nhất thỏa mãn $A_n$ chia hết cho $1999$. Chứng minh rằng $1998$ chia hết cho $2k$.

**Lời giải.**

a) Theo bài ra ta có:
$$A_{999} = 1998(1 + 10^4 + \dots + 10^{4 \cdot 998}) = 1998 \cdot \frac{(10^4)^{999} - 1}{10^4 - 1}.$$

Để ý rằng $1999$ là số nguyên tố và vì vậy theo định lí nhỏ Fecma thì $(10^4)^{999} - 1 = (10^2)^{1998} - 1$ chia hết cho $1999$. Suy ra $A_{999}$ chia hết cho $1999$ do $(10^4 - 1, 1999) = (9999, 1999) = 1$.

b) Nhận xét rằng $A_{mk} \vdots A_k$ và $A_k \vdots 1999 \Rightarrow A_{mk} \vdots 1999 \; \forall m \in \mathbb{N}^*$. Ta viết $999 = kq + r$ với $q, r \in \mathbb{N}$, $r < k$. Nếu $r \ne 0$ thì do $k$ là số dương bé nhất để $A_k \vdots 1999$ nên $A_r \not\vdots 1999$. Mặt khác $A_{999} = A_{kq} \cdot 10^{4r} + A_r$, nên $A_r \vdots 1999$, trái với giả thiết. Vậy $r = 0$ và $999 \vdots k$ hay $1998 \vdots 2k$.

*Nhận xét:* Nhiều bạn đọc tại Hà Nội, Nam Định, Ninh Thuận, TP Hồ Chí Minh, Phú Thọ, Hải Dương, Hưng Yên, Vĩnh Phúc, Khánh Hòa, Bắc Ninh, Hải Phòng, Quảng Ngãi, Ninh Bình có lời giải tốt. — **Nguyễn Văn Mậu**

## Bài T2/269

Giải phương trình
$$\frac{11}{x^2} - \frac{25}{(x + 5)^2} = 1.$$

**Lời giải.** Điều kiện cho phương trình có nghĩa là $x \ne -5$ và $x \ne 0$.

**Cách 1.** Đặt $x + 5 = y \ne 0$. Ta có $x^2 = y^2 - 10y + 25$. Thay vào phương trình ta có phương trình tương đương là $y^4 - 10y^3 + 39y^2 - 250y + 625 = 0$. Do $y \ne 0$, nên ta có:
$$\left(y^2 + \frac{25^2}{y^2}\right) - 10\left(y + \frac{25}{y}\right) + 39 = 0 \quad (1)$$
*(Bản in gốc ghi $y^2 + \frac{25}{y^2}$, chính xác là $y^2 + \frac{625}{y^2}$.)*

Đặt $z = y + \dfrac{25}{y}$, áp dụng bất đẳng thức Côsi ta dễ dàng có $|z| \ge 10$ $(2)$.

Phương trình $(1)$ trở thành:
$$z^2 - 10z - 11 = 0 \Rightarrow z = 11 \quad (\text{do } (2)).$$

Thay $z = 11$ vào $z = y + \dfrac{25}{y}$ ta có $y^2 - 11y + 25 = 0$ và suy ra $y_1 = \dfrac{11 + \sqrt{21}}{2}$, $y_2 = \dfrac{11 - \sqrt{21}}{2}$.

Từ đó ta có $x_1 = \dfrac{1 + \sqrt{21}}{2}$, $x_2 = \dfrac{1 - \sqrt{21}}{2}$ là hai nghiệm của phương trình đã cho.

**Cách 2.** Biến đổi tương đương phương trình ban đầu ta có:
$$\begin{aligned}
11x^2 + 110x + 275 - 25x^2 &= x^4 + 10x^3 + 25x^2 \\
\iff x^4 + 10x^3 + 39x^2 - 110x - 275 &= 0 \\
\iff (x^2 - x - 5)(x^2 + 11x + 55) &= 0.
\end{aligned}$$

Giải ra ta có $x_1 = \dfrac{1 + \sqrt{21}}{2}$, $x_2 = \dfrac{1 - \sqrt{21}}{2}$ là hai nghiệm của phương trình đã cho.

*Nhận xét:* Một số bạn giải sai bài toán này, hoặc kết luận là bài toán vô nghiệm hoặc giải ra vô số nghiệm; có bạn giải thiếu nghiệm. Nhiều bạn ở Đồng Nai, Đồng Tháp, Bà Rịa - Vũng Tàu, Phú Thọ, Bắc Ninh, Hà Tĩnh, Ninh Bình, Hà Tây, Hà Nội, Hải Phòng, TP Hồ Chí Minh, Vĩnh Phúc, Quảng Trị, Bến Tre giải thật ngắn gọn và đầy đủ. — **Vũ Đình Hòa**

## Bài T3/269

Tìm giá trị nhỏ nhất của biểu thức
$$B = (1 + x)\left(1 + \frac{1}{y}\right) + (1 + y)\left(1 + \frac{1}{x}\right)$$
trong đó các số dương $x, y$ thỏa mãn $x^2 + y^2 = 1$.

**Lời giải.** Ta có:
$$B = \left(x + \frac{1}{2x}\right) + \left(y + \frac{1}{2y}\right) + \left(\frac{x}{y} + \frac{y}{x}\right) + \frac{1}{2}\left(\frac{1}{x} + \frac{1}{y}\right) + 2.$$

Áp dụng bất đẳng thức Côsi cho $2$ số dương lần lượt có:
$$x + \frac{1}{2x} \ge \sqrt{2}; \qquad y + \frac{1}{2y} \ge \sqrt{2};$$
$$\frac{1}{2}\left(\frac{1}{x} + \frac{1}{y}\right) \ge \frac{1}{\sqrt{xy}} \ge \frac{1}{\sqrt[4]{x^2 y^2}} \ge \sqrt{\frac{2}{x^2 + y^2}} = \sqrt{2}; \qquad \frac{x}{y} + \frac{y}{x} \ge 2$$
$$\Rightarrow B \ge 4 + 3\sqrt{2} \quad (*)$$

Bất đẳng thức $(*)$ trở thành đẳng thức $\iff$ tất cả các bất đẳng thức trên trở thành đẳng thức $\iff x = y = \dfrac{\sqrt{2}}{2}$.

Do đó $B$ nhỏ nhất là $4 + 3\sqrt{2} \iff x = y = \dfrac{\sqrt{2}}{2}$.

*Nhận xét:*
1. Nếu chưa có giả thiết $x, y > 0$ và $x^2 + y^2 = 1$ thì nhiều bạn đã chứng minh $B$ không có giá trị nhỏ nhất.
2. Nhiều bạn tự cho thêm giả thiết $x, y > 0$ và đã tìm ra $B$ nhỏ nhất là $8$ khi và chỉ khi $x = y = 1$.
3. Các bạn có lời giải tốt ở TP Hồ Chí Minh, Phú Yên, Khánh Hòa, Hà Nội, Hải Dương, Hải Phòng, Hà Tĩnh, Đồng Tháp, Bắc Ninh, Đắk Lắk, Ninh Bình, Thanh Hóa, Nghệ An, Ninh Thuận. — **Lê Thống Nhất**

## Bài T4/269

Cho tứ giác lồi $ABCD$. Lấy điểm $M$ bất kì trên đường chéo $AC$. Đường thẳng qua $M$ song song với $AB$ cắt $BC$ tại $P$. Đường thẳng qua $M$ song song với $CD$ cắt $AD$ tại $Q$. Chứng minh rằng
$$\frac{1}{MP^2 + MQ^2} \le \frac{1}{AB^2} + \frac{1}{CD^2}.$$
Đẳng thức xảy ra khi nào?

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/273/figures/fig-12-t4-269.svg' | relative_url }}" alt="Hình vẽ Bài T4/269">
  <figcaption>Hình vẽ Bài T4/269</figcaption>
</figure>

**Lời giải.** Theo định lí Talét ta có:
$$\frac{MQ}{CD} = \frac{AM}{AC}; \qquad \frac{MP}{AB} = \frac{CM}{AC}.$$

Suy ra
$$\frac{MQ}{CD} + \frac{MP}{AB} = \frac{AM + CM}{AC} = 1. \quad (1)$$

Áp dụng bất đẳng thức Côsi–Bunhiacôpxki ta được:
$$\left(\frac{MP}{AB} + \frac{MQ}{CD}\right)^2 \le (MP^2 + MQ^2)\left(\frac{1}{AB^2} + \frac{1}{CD^2}\right). \quad (2)$$

Từ $(1)$ và $(2)$ suy ra
$$\frac{1}{MP^2 + MQ^2} \le \frac{1}{AB^2} + \frac{1}{CD^2}.$$

Dấu đẳng thức xảy ra khi
$$MP \cdot AB = MQ \cdot CD. \quad (3)$$

Từ $(1)$ suy ra $\dfrac{MP \cdot AB}{AB^2} + \dfrac{MQ \cdot CD}{CD^2} = 1$, kết hợp với $(3)$ ta có:
$$MP \cdot AB \left(\frac{1}{AB^2} + \frac{1}{CD^2}\right) = 1 \Rightarrow MP = \frac{1}{AB\left(\dfrac{1}{AB^2} + \dfrac{1}{CD^2}\right)}$$
nên
$$\frac{CM}{CA} = \frac{MP}{AB} = \frac{1}{1 + \dfrac{AB^2}{CD^2}}, \quad \text{do đó } CM = \frac{CD^2 \cdot CA}{AB^2 + CD^2}.$$

Tức là dấu đẳng thức xảy ra khi $CM = \dfrac{CD^2 \cdot CA}{AB^2 + CD^2}$.

*Nhận xét:* Giải tốt bài này có các bạn ở Phú Thọ, Vĩnh Phúc, Nam Định, Đà Nẵng. — **Vũ Kim Thủy**

## Bài T5/269

Cho đường tròn $(O, R)$ với hai đường kính vuông góc $AB$ và $CD$. Lấy điểm $P$ trên đường tròn đó. Trên tia $OP$ lấy điểm $M$ sao cho $OM$ bằng tổng các khoảng cách từ $P$ đến các đường thẳng $AB$ và $CD$. Tìm quỹ tích các điểm $M$ khi $P$ chuyển động trên đường tròn.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/273/figures/fig-12-t5-269.svg' | relative_url }}" alt="Hình vẽ Bài T5/269">
  <figcaption>h.1 — Quỹ tích các điểm $M$ trong Bài T5/269</figcaption>
</figure>

**Lời giải.** Giả sử điểm $P$ thuộc cung nhỏ $AC$ của đường tròn $(O)$ (h.1). Gọi $H, K$ là hình chiếu của $P$ lần lượt trên $AB, CD$ *(bản in gốc ghi $AB, AC$)* và $N$ là hình chiếu của $C$ trên tia $OP$.

Dễ thấy $ON = PH$; $CN = PK$.

**Thuận:** Nếu điểm $M$ trên tia $OP$ thỏa mãn $OM = PH + PK = PH + HO > OP \Rightarrow M$ nằm ngoài đường tròn $(O)$.
$$MN = OM - ON = PH + PK - ON = ON + CN - ON = CN$$
$$\Rightarrow \triangle NCM \text{ vuông cân tại } N \Rightarrow \angle OMC = 45^\circ \Rightarrow \angle OMC = \angle OAC$$
$$\Rightarrow \text{Tứ giác } AOCM \text{ nội tiếp} \Rightarrow \angle AMC + \angle AOC = 180^\circ \Rightarrow \angle AMC = 90^\circ$$
$\Rightarrow M$ thuộc nửa đường tròn đường kính $AC$ nằm ngoài đường tròn $(O, R)$. Lập luận tương tự kết luận được: khi $P$ chạy trên đường tròn $(O, R)$ thì $M$ chạy trên các nửa đường tròn đường kính $AC, CB, BD, DA$ nằm ngoài đường tròn $(O, R)$.

**Đảo:** Nếu $M$ thuộc các nửa đường tròn nói trong kết luận của phần thuận. Không mất tính tổng quát, coi $M$ thuộc nửa đường tròn đường kính $AC$ nằm ngoài đường tròn $(O, R)$. Tia $OM$ cắt cung nhỏ $AC$ của đường tròn $(O)$ tại $P$. Xác định các điểm $H, K, N$ như trên.
$$\angle OMC = \angle OAC = 45^\circ \Rightarrow \triangle NCM \text{ vuông cân tại } N \Rightarrow MN = CN.$$
Vậy $OM = ON + MN = PH + CN = PH + PK$.

**Kết luận:** Quỹ tích các điểm $M$ thỏa mãn điều kiện đề bài là các nửa đường tròn đường kính $AC, CB, BD, DA$ nằm ngoài đường tròn $(O, R)$.

*Nhận xét:* Bài này có $95$ bạn tham gia giải, tất cả đều giải đúng. Tuy nhiên có bạn phải dùng các kiến thức của hình học giải tích (vượt quá chương trình THCS) mà lời giải lại quá dài. Các bạn có lời giải tốt ở Nghệ An, Đồng Nai, Phú Thọ, Đà Nẵng, Hải Dương. — **Nguyễn Minh Hà**

## Bài T6/269

Cho hai số nguyên dương $m$ và $n$ sao cho $n + 2$ chia hết cho $m$. Hãy tính số các bộ ba số nguyên dương $(x, y, z)$ thỏa mãn điều kiện: tổng $x + y + z$ chia hết cho $m$, trong đó mỗi số $x, y, z$ đều không lớn hơn $n$.

**Lời giải** *(Dựa theo bài giải của Phạm Tuấn Anh, 11 Toán, ĐHKHTN, TP Hồ Chí Minh và Nguyễn Trung Lập, 12A1 chuyên Vĩnh Phúc)*.

Đặt $k = \dfrac{n + 2}{m} \in \mathbb{N}^*$, ta có $n = km - 2$. Xét các tập hợp:
- $D = \{km - 1, km\}$, $E = \{1, 2, \dots, km\}$,
- $A = \{(x, y, z) \mid x, y, z \in E \setminus D \text{ và } x + y + z \vdots m\}$,
- $B = \{(x, y, z) \mid x, y, z \in E \text{ và } x + y + z \vdots m\}$,
- $C = \{(x, y, z) \mid x, y, z \in E,\; x \in D \text{ hoặc } y \in D \text{ hoặc } z \in D \text{ và } x + y + z \vdots m\}$.

Kí hiệu số phần tử của tập hợp $X$ là $|X|$, rõ ràng ta cần tính $|A|$. Dễ thấy $|A| = |B| - |C|$.

- **Tính $|B|$:** Có $km$ cách chọn $x \in E$. Với mỗi cách chọn $x \in E$ ta có $km$ cách chọn $y \in E$. Với mỗi cách chọn $x$ và $y$ như trên, ta có $k$ cách chọn $z \in E$ sao cho $x + y + z \vdots m$. Do đó $|B| = km \cdot km \cdot k = k^3 m^2$.

- **Tính $|C|$:** Muốn vậy, ta đặt:
  - $X = \{(x, y, z) \mid x \in D,\; y, z \in E \text{ và } x + y + z \vdots m\}$,
  - $Y = \{(x, y, z) \mid y \in D,\; x, z \in E \text{ và } x + y + z \vdots m\}$,
  - $Z = \{(x, y, z) \mid z \in D,\; x, y \in E \text{ và } x + y + z \vdots m\}$.

  Khi đó ta có $C = X \cup Y \cup Z$, do đó
  $$|C| = |X| + |Y| + |Z| - |X \cap Y| - |Y \cap Z| - |Z \cap X| + |X \cap Y \cap Z|.$$
  Bằng cách tính tương tự, ta được:
  $$|X| = |Y| = |Z| = 2k^2 m, \qquad |X \cap Y| = |Y \cap Z| = |Z \cap X| = 4k,$$
  $$|X \cap Y \cap Z| = \tau(m) = \begin{cases}2^{4 - m}, & \text{nếu } m = 1, 2, 3 \\ 1, & \text{nếu } m > 3.\end{cases} \quad (*)$$
  Từ đó $|C| = 6k^2 m - 12k + \tau(m)$.

- **Cuối cùng**, sau khi thay $k = \dfrac{n + 2}{m}$, ta được đáp số là:
  $$|A| = |B| - |C| = k^3 m^2 - 6k^2 m + 12k - \tau(m) = \frac{n^3 + 8}{m} - \tau(m),$$
  trong đó $\tau(m)$ xác định bởi $(*)$.

*Nhận xét:*
1. Đa số các bài gửi đến Tòa soạn đều dựa vào cách tính số $S(p)$ các nghiệm nguyên dương của phương trình $x + y + z = p$ rồi cho $p$ chạy qua các bội của $m$, nhưng hầu hết mắc sai lầm khi cho rằng $p \le 3n$ đảm bảo $x, y, z \le n$.
2. Một số bạn nhận xét rất đúng rằng giả thiết $n + 2 \vdots m$ là không cần thiết; giả thiết ấy chỉ nhằm làm bớt tính phức tạp của bài toán.
3. Các bạn có lời giải tốt ở Thanh Hóa, Nghệ An, Quảng Trị, TP Hồ Chí Minh, Trà Vinh. — **Nguyễn Huy Đoan**

## Bài T7/269

Cho số tự nhiên $n \ge 2$ và hai số thực dương $a, b$ sao cho $n - 1 < \dfrac{a}{b} \le n$. Xét các dãy số thực $x_1, x_2, \dots, x_n$ thỏa mãn điều kiện:
$$x_1 + x_2 + \dots + x_n = a, \quad \text{trong đó } 0 < x_i \le b \;\; \forall i = 1, 2, \dots, n.$$
Tính giá trị lớn nhất, giá trị nhỏ nhất của tích $P = x_1 x_2 \dots x_n$ và xác định tất cả các dãy $x_1, x_2, \dots, x_n$ ứng với giá trị lớn nhất, giá trị nhỏ nhất đó.

**Lời giải.**

### 1. Tính giá trị lớn nhất

Áp dụng bất đẳng thức Côsi cho các số dương $x_1, \dots, x_n$, ta có:
$$P = x_1 x_2 \dots x_n \le \left(\frac{x_1 + x_2 + \dots + x_n}{n}\right)^n = \left(\frac{a}{n}\right)^n. \quad (1)$$

Dấu bằng trong $(1)$ xảy ra $\iff x_1 = x_2 = \dots = x_n = \dfrac{a}{n}$ (rõ ràng $0 < \dfrac{a}{n} \le b$).

Vậy $\max P = \left(\dfrac{a}{n}\right)^n$ và giá trị này đạt được ứng với một dãy duy nhất, đó là dãy $x_1 = x_2 = \dots = x_n = \dfrac{a}{n}$.

### 2. Tính giá trị nhỏ nhất

**Cách 1** *(của các bạn Ngô Xuân Bách, 10 Toán, PTTH chuyên Nguyễn Trãi, Hải Dương; Vũ Thái Sơn, 11 Toán, ĐHKHTN–ĐHQG Hà Nội; Trần Chí Bình Sơn, 12 Toán, PTTH năng khiếu Quảng Bình và một số bạn khác)*.

Không giảm tổng quát ta giả sử $x_1 \le x_2 \le \dots \le x_n$. Ta sẽ chứng minh tích $P = x_1 x_2 \dots x_n$ nhỏ nhất $\iff x_2 = \dots = x_n = b$.

Thật vậy, nếu $x_2 < b$. Vì $\sum_{i=3}^n x_i \le (n - 2)b \Rightarrow x_1 + x_2 = a - \sum_{i=3}^n x_i > b(n - 1) - (n - 2)b = b \Rightarrow x_1 + x_2 - b > 0$.

Xét dãy số mới gồm $x_3, x_4, \dots, x_n, b, (x_1 + x_2 - b)$. Dãy này thỏa mãn điều kiện đầu bài và do $b(x_1 + x_2 - b) < x_1 x_2$ (vì $(b - x_1)(b - x_2) > 0$) nên $x_1 x_2 \dots x_n > x_3 x_4 \dots x_n b(x_1 + x_2 - b)$.

Như vậy để tích $P$ đạt giá trị nhỏ nhất ta phải có $x_2 = x_3 = \dots = x_n = b$; $x_1 = a - b(n - 1)$.

Như thế $\min P = b^{n-1}[a - (n - 1)b]$ và giá trị này đạt được khi trong $n$ số $x_1, x_2, \dots, x_n$ có $n - 1$ số bằng $b$, và số còn lại bằng $a - (n - 1)b$.

**Cách 2** *(của bạn Trần Tuấn Anh, lớp 12 Toán, trường Lê Quý Đôn, Nha Trang, Khánh Hòa)*.

Đặt $y_i = \dfrac{x_i}{b}$, $i = 1, 2, \dots, n \Rightarrow 0 < y_i \le 1$ và $\sum_{i=1}^n y_i = \dfrac{a}{b}$.

Có thể giả sử mà không làm mất tính tổng quát là $y_n = \min(y_1, \dots, y_n)$. Rõ ràng ta có:
$$\begin{cases}(1 - y_1)(1 - y_2) \ge 0 \\ (1 - y_1 y_2)(1 - y_3) \ge 0 \\ \cdots \\ (1 - y_1 y_2 \dots y_{n-2})(1 - y_{n-1}) \ge 0.\end{cases}$$

Cộng từng vế các bất đẳng thức trên rồi rút gọn, ta có:
$$(n - 2) \ge y_1 + y_2 + \dots + y_{n-1} - y_1 y_2 \dots y_{n-1} = \left(\frac{a}{b} - y_n\right) - y_1 y_2 \dots y_{n-1}.$$

Từ đó suy ra:
$$\frac{P}{b^n} = (y_1 y_2 \dots y_{n-1})y_n \ge \left[\frac{a}{b} - y_n - (n - 2)\right]y_n. \quad (1)$$

Do $y_n = \dfrac{a}{b} - (y_1 + \dots + y_{n-1}) \ge \dfrac{a}{b} - (n - 1)$ và $y_n \le 1$, suy ra:
$$(y_n - 1)\left[y_n - \frac{a}{b} + (n - 1)\right] \le 0, \quad \text{hay} \quad \left[\frac{a}{b} - y_n - (n - 2)\right]y_n \ge \frac{a}{b} - (n - 1). \quad (2)$$

Từ $(1)$ và $(2)$ suy ra $\dfrac{P}{b^n} \ge \dfrac{a}{b} - (n - 1)$ hay $P \ge [a - (n - 1)b]b^{n-1}$ $(3)$.

Dấu bằng trong $(3)$ xảy ra $\iff y_1 = y_2 = \dots = y_{n-1} = 1$ và $y_n = \dfrac{a}{b} - (n - 1) \iff x_1 = x_2 = \dots = x_{n-1} = b$ và $x_n = a - (n - 1)b$.

Do vai trò bình đẳng giữa các $x_i$, nên suy ra $\min P = [a - (n - 1)b]b^{n-1}$ đạt được khi trong $n$ số $x_1, x_2, \dots, x_n$ có $n - 1$ số bằng $b$ và số còn lại bằng $a - (n - 1)b$.

*Nhận xét:* Có $73$ bạn tham gia gửi bài, cả $73$ bạn đều giải đúng phần tìm giá trị lớn nhất; hoan nghênh bạn Hoàng Ngọc Minh (lớp 9C, THCS Việt Trì, Phú Thọ) là học sinh THCS duy nhất gửi bài giải và cho lời giải đúng. Nhiều bạn ở Hà Nội, TP Hồ Chí Minh, Hải Dương, Hải Phòng, Vĩnh Phúc, Nam Định, Thanh Hóa, Nghệ An, Quảng Trị, Đồng Tháp, Sơn La, Hà Giang có lời giải tốt. — **Phan Huy Khải**

## Bài T8/269

Tìm tất cả các hàm số $f : \mathbb{R} \to \mathbb{R}$ thỏa mãn điều kiện
$$f\left(\frac{1}{2 - x}\right) = 2f(x) - 3 \quad \text{với mọi } x \in \mathbb{R} \setminus \{2\}. \quad (1)$$

**Lời giải** *(của đa số các bạn trong $180$ bạn gửi lời giải tới Tòa soạn)*.

Giả sử $f(x)$ là hàm số thỏa mãn các yêu cầu của bài toán.

Thay $x = 1$ vào $(1)$, ta được $f(1) = 3$.

Xét $x \ne 1$. Đặt $\dfrac{1}{x - 1} = t$ thì $t \ne 0, t \ne 1$, $x = 1 + \dfrac{1}{t}$, $\dfrac{1}{2 - x} = 1 + \dfrac{1}{t - 1}$. Khi đó $(1)$ có dạng:
$$f\left(1 + \frac{1}{t - 1}\right) = 2f\left(1 + \frac{1}{t}\right) - 3 \quad \forall t \in \mathbb{R} \setminus \{0; 1\}. \quad (2)$$

Kí hiệu $g(t) = f\left(1 + \dfrac{1}{t}\right) - 3$, $t \in \mathbb{R} \setminus \{0; 1\}$. Phương trình $(2)$ tương đương với phương trình:
$$g(t - 1) = 2g(t) \quad \forall t \in \mathbb{R} \setminus \{0; 1\},$$
tương đương $h(t - 1) = h(t)$ $\forall t \in \mathbb{R} \setminus \{0; 1\}$ $(3)$, trong đó $h(t) = 2^t g(t)$.

Như vậy ta có:
$$f(x) = \begin{cases}3, & \text{khi } x = 1 \\ g\left(\dfrac{1}{x - 1}\right) + 3, & \text{khi } x \ne 1\end{cases} \quad (4)$$
với $h(t)$ là hàm số tùy ý xác định với $t \in \mathbb{R} \setminus \{0; 1\}$ thỏa mãn $(3)$ và $g(t) = 2^{-t} \cdot h(t)$.

Chú ý: do ta viết các phương trình hàm tương đương nên các hàm số xác định như $(4)$ sẽ thỏa mãn phương trình $(1)$. — **Nguyễn Minh Đức**

## Bài T9/269

Có tồn tại hay không một đa giác đều $600$ cạnh trong mặt phẳng tọa độ Đềcác $Oxy$ mà tọa độ các đỉnh của nó đều là số hữu tỉ?

**Lời giải 1.** Giả sử tồn tại một đa giác đều $A_1 A_2 \dots A_{600}$ mà các tọa độ $(x_i, y_i)$ của các đỉnh $A_i$ ($i = 1, 2, \dots, 600$) đều là các số hữu tỉ. Gọi $\omega(x_0, y_0)$ là tâm của đa giác đều, thế thì:
$$\sum_{i=1}^{600} \overrightarrow{\omega A_i} = \vec{0}, \quad \text{và do đó ta được } x_0 = \frac{1}{600}\sum_{i=1}^{600} x_i \text{ và } y_0 = \frac{1}{600}\sum_{i=1}^{600} y_i.$$

Như vậy, các tọa độ $(x_0, y_0)$ của tâm $\omega$ cũng là số hữu tỉ.

Gọi $R$ là bán kính đường tròn ngoại tiếp đa giác, ta được:
$$\omega A_i^2 = R^2 = (x_i - x_0)^2 + (y_i - y_0)^2.$$
Vì $x_0, y_0, x_i, y_i$ ($\forall i$) đều thuộc $\mathbb{Q}$ nên $R^2 \in \mathbb{Q}$.

Bây giờ ta tính độ dài đường chéo $A_1 A_{50}$ bằng hai cách khác nhau. Một mặt,
$$A_1 A_{50}^2 = (x_{50} - x_1)^2 + (y_{50} - y_1)^2; \quad \text{vì } x_1, y_1, x_{50}, y_{50} \in \mathbb{Q} \text{ nên } A_1 A_{50}^2 \in \mathbb{Q}. \quad (1)$$
Mặt khác, $A_1 A_{50}$ là đáy của tam giác $\omega A_1 A_{50}$ cân ở $\omega$, có góc $\angle A_1 \omega A_{50} = 30^\circ$ *(chú ý: nếu tính theo đỉnh thứ $51$ là $A_1 A_{51}$ thì góc ở tâm đúng bằng $50 \cdot \frac{360^\circ}{600} = 30^\circ$)* và cạnh bên bằng $R$ nên ta được:
$$A_1 A_{50}^2 = 2R^2 - 2R^2 \cos 30^\circ = R^2(2 - \sqrt{3}).$$
Do đó $\dfrac{A_1 A_{50}^2}{R^2} = 2 - \sqrt{3}$ là một số vô tỉ, mâu thuẫn với $(1) \Rightarrow$ không tồn tại đa giác thỏa mãn đề bài.

**Lời giải 2** *(của nhiều bạn)*.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/273/figures/fig-12-t9-269.svg' | relative_url }}" alt="Tam giác đều ABC ngoại tiếp bởi hình chữ nhật CDEF trong hệ trục Oxy">
  <figcaption>Hình chữ nhật $CDEF$ ngoại tiếp tam giác đều $ABC$ trong hệ trục $Oxy$</figcaption>
</figure>

Giả sử tồn tại một đa giác đều $600$ cạnh $A_1 A_2 \dots A_{600}$ thỏa mãn bài toán. Gọi $A$ là đỉnh $A_1$, $B$ là $A_{201}$, $C$ là $A_{401}$ thì $ABC$ là một tam giác đều mà tọa độ các đỉnh là số hữu tỉ.

Bây giờ ta hãy tính diện tích tam giác đều $ABC$ bằng hai cách khác nhau. Một mặt, dựng hình chữ nhật $CDEF$ ngoại tiếp tam giác đều $ABC$ sao cho hình chữ nhật đó có cặp cạnh đối song song với trục tung và cặp cạnh đối kia song song với trục hoành, có một đỉnh trùng với một đỉnh của tam giác, chẳng hạn như hình vẽ (trường hợp khác xét tương tự).

Vì $A, B$ và $C$ có các tọa độ là những số hữu tỉ nên dễ thấy diện tích hình chữ nhật $CDEF$ và diện tích ba tam giác vuông $ABE, BCF$ và $CAD$ đều là những số hữu tỉ nên:
$$S(ABC) = S(CDEF) - S(ABE) - S(BCF) - S(CDA)$$
là một số hữu tỉ.

Mặt khác, $S(ABC) = AB^2 \cdot \dfrac{\sqrt{3}}{4}$ là một số vô tỉ. Hai kết quả mâu thuẫn nhau. Ta đi đến kết luận như lời giải 1 đã nêu ở trên.

*Nhận xét:* Một số bạn nêu lên nhận xét đúng là có thể tổng quát hóa bài toán với $n$ là bội của $3$ hoặc bội của $5$. Nhiều bạn ở Hà Giang, Yên Bái, Vĩnh Phúc, Hà Nội, Hải Dương, Hải Phòng, Thanh Hóa, Nghệ An, Quảng Ngãi, Khánh Hòa, TP Hồ Chí Minh có lời giải tốt. — **Nguyễn Đăng Phát**

## Bài T10/269

Cho tứ diện $ABCD$. Lấy một điểm $Q$ nằm trong tứ diện. Gọi $Q'$ là điểm đối xứng với $Q$ qua $\text{mp}(BCD)$. Qua $Q'$ dựng mặt phẳng song song với $\text{mp}(BCD)$, mặt phẳng này cắt các đường thẳng $AB, AC, AD$ lần lượt ở $B_1, C_1, D_1$ ta được hình chóp cụt $BCDB_1C_1D_1$. Bằng cách lấy điểm đối xứng với $Q$ qua mỗi mặt còn lại của tứ diện rồi dựng các mặt phẳng song song tương tự như trên, ta được $3$ hình chóp cụt nữa. Hãy xác định vị trí điểm $Q$ để tổng các thể tích của $4$ hình chóp cụt tạo thành là nhỏ nhất.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/273/figures/fig-12-t10-269.svg' | relative_url }}" alt="Tứ diện ABCD và hình chóp cụt BCDB1C1D1">
  <figcaption>Hình vẽ Bài T10/269</figcaption>
</figure>

**Lời giải** *(Dựa theo Hoàng Tuấn Anh, 11H, THPT công nghiệp Việt Trì, Phú Thọ và Trần Quang Khải, 11B3, THPT Nhị Chiểu, Kinh Môn, Hải Dương)*.

Gọi thể tích tứ diện $ABCD$ là $V$; thể tích các hình chóp cụt tương ứng với các đáy $BCD, CDA, DAB, ABC$ tương ứng là $V_1, V_2, V_3, V_4$; thể tích các hình chóp $QBCD, QCDA, QDAB, QABC$ tương ứng là $v_1, v_2, v_3, v_4$. Với kí hiệu như hình vẽ, theo giả thiết có $AH = h$, $IQ = IQ' = HK = k$.

Theo công thức tính tỉ số thể tích hình chóp có:
$$\frac{V + V_1}{V} = \frac{V(AB_1C_1D_1)}{V} = \left(\frac{AK}{AH}\right)^3 = \left(\frac{h + k}{h}\right)^3 = \left(1 + \frac{k}{h}\right)^3 = \left(1 + \frac{v_1}{V}\right)^3 = \left(\frac{V + v_1}{V}\right)^3$$
$$\Rightarrow V_1 = \frac{(V + v_1)^3}{V^2} - V.$$
Tương tự với $V_2, V_3, V_4$.

Gọi tổng các thể tích của $4$ hình chóp cụt là $T$ thì:
$$T = \sum_{i=1}^4 V_i = \frac{1}{V^2}\sum_{i=1}^4 (V + v_i)^3 - 4V. \quad (1)$$

Dễ dàng chứng minh được BĐT $x^3 + y^3 \ge \dfrac{(x + y)^3}{4}$, từ đó có BĐT:
$$x^3 + y^3 + z^3 + t^3 \ge \frac{(x + y + z + t)^3}{16} \quad (*)$$
trong đó $x, y, z, t$ là các số dương.

Áp dụng $(*)$ vào $(1)$ với chú ý rằng $v_1 + v_2 + v_3 + v_4 = V$ ta được:
$$T = \frac{1}{V^2}\sum_{i=1}^4 (V + v_i)^3 - 4V \ge \frac{1}{16V^2}(4V + v_1 + v_2 + v_3 + v_4)^3 - 4V = \frac{61}{16}V.$$

Đẳng thức xảy ra khi và chỉ khi $x = y = z = t \iff v_1 = v_2 = v_3 = v_4$ $(2) \iff Q$ là trọng tâm tứ diện $ABCD$ *(xét $(2) \iff (3)$ như lời giải bài T7/265 THTT 11/1999)*.

*Nhận xét:* Các bạn gửi bài đều cho lời giải đúng; một số bạn nêu bài toán tổng quát khi lấy điểm $Q'$ trên tia $QI \perp \text{mp}(BCD)$ sao cho $QQ' = k \cdot QI$. Nhiều bạn ở Vĩnh Phúc, Bắc Giang, Hải Dương, Hải Phòng, Hà Nội, Hòa Bình, Hà Tĩnh, Quảng Trị, Đà Nẵng, Bình Thuận có lời giải ngắn gọn. — **Phi Phi**

## Bài L1/269

Trên mặt phẳng nằm ngang có một vành đai đứng yên, bán kính $R$. Một vành đai khác giống thế, chuyển động với vận tốc $\vec{v}_0$ cạnh vành đai đầu. Tìm mối liên hệ phụ thuộc của vận tốc của giao điểm trên của hai vành đai (điểm $M$ trên hình vẽ) vào khoảng cách $d$ giữa $2$ tâm. Biết rằng hai vành đai đều mỏng và cái thứ hai chuyển động sát cái thứ nhất.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/273/figures/fig-12-l1-269.svg' | relative_url }}" alt="Hai vành đai tròn chuyển động Bài L1/269">
  <figcaption>Hình vẽ Bài L1/269</figcaption>
</figure>

**Hướng dẫn giải.** Gắn hệ trục tọa độ phẳng, thẳng đứng vào tâm $O_1$ của vành đai đứng yên. Giao điểm $M$ dịch chuyển trên vành đai đứng yên, do đó véctơ vận tốc $\vec{v}_M$ tiếp tuyến với vành đai đứng yên, tức là vuông góc với bán kính $O_1 M$. Gọi $H$ là hình chiếu của $M$ trên trục $O_1 x$, ta có $v_{Mx} = v_H$ $(1)$.

Mặt khác tam giác $MO_1O_2$ luôn luôn cân ta có:
$$O_1 H = \frac{1}{2}O_1 O_2. \quad \text{Suy ra } v_H = \frac{1}{2}v_0. \quad (2)$$

Từ $(1)$ và $(2)$ ta được:
$$v_{Mx} = \frac{v_0}{2}; \qquad v_M \sin\alpha = \frac{v_0}{2}. \quad (3)$$

Thay $\sin\alpha = \dfrac{MH}{O_1 M} = \dfrac{\sqrt{R^2 - (d^2 / 4)}}{R}$ vào $(3)$ được:
$$v_M = \frac{v_0 R}{\sqrt{4R^2 - d^2}} \quad (\text{với } d < 2R).$$

*Nhận xét:* Các em ở Hà Nội, Quảng Nam, Bình Định, Tiền Giang, Nghệ An, Đà Nẵng, Phú Yên, Yên Bái, Vĩnh Phúc, Hà Tĩnh có lời giải đầy đủ (chú ý nêu điều kiện) và gọn. — **Mai Anh**

## Bài L2/269

Cho mạch điện xoay chiều như trên hình vẽ. Hiệu điện thế xoay chiều giữa hai đầu $A, B$ là $u_{AB} = 80\sqrt{2}\sin 100\pi t\,(\text{V})$, $R$ là biến trở.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/273/figures/fig-12-l2-269.svg' | relative_url }}" alt="Mạch điện xoay chiều Bài L2/269">
  <figcaption>Sơ đồ mạch điện Bài L2/269</figcaption>
</figure>

1. Khi $R = R_1$ thì
   $$u_{MB} = 60\sqrt{2}\sin\left(100\pi t + \frac{\pi}{2}\right)\,(\text{V}); \qquad i = \sqrt{2}\sin\left(100\pi t + \frac{\pi}{6}\right)\,(\text{A}).$$
   Viết biểu thức $u_{AM}$ và tính các giá trị $R_1, L, r, C$.

2. Khi $R = R_2$ thì công suất trên biến trở $R$ có giá trị cực đại. Tìm $R_2$ và giá trị cực đại của công suất.

**Hướng dẫn giải.** Áp dụng phương pháp giản đồ, từ hình vẽ lập luận và tính toán tìm được:
$$u_{AM} \approx 100\sqrt{2}\sin(100\pi t - 0{,}643)\,(\text{V});$$
$$R_1 \approx 39{,}3\,\Omega; \quad L \approx 0{,}165\,\text{H}; \quad r = 30\,\Omega; \quad C \approx 34{,}6\,\mu\text{F};$$
$$P = \max P = 40\,\text{W} \quad \text{khi } R_2 = 50\,\Omega$$
*(xem lời giải chi tiết ở số 270 THTT (12/1999))*.

*Nhận xét:* Các em ở Nghệ An, Hà Tĩnh, Bắc Giang, Đồng Tháp, Tiền Giang, Đắk Lắk, Yên Bái, TP Hồ Chí Minh có lời giải đúng và gọn. — **Mai Anh**
