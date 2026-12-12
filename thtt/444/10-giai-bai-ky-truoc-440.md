---
layout: thtt_article
title: "Giải bài kì trước (Các bài của Số 440)"
slug: "10-giai-bai-ky-truoc-440"
section: "Giải bài kì trước"
author: "THTT"
issue: 444
month: "06"
year: 2014
magazine_pages: "18–24"
pages: "18–24"
lang: vi
permalink: /thtt/444/10-giai-bai-ky-truoc-440/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/444/photos/header-giaibai.webp' | relative_url }}" alt="Giải bài kì trước">
</figure>

## Bài T1/440 (Lớp 6)

*Hãy so sánh $P$ và $Q$, biết*

$$P = \frac{20}{30} + \frac{20}{70} + \frac{20}{126} + \dots + \frac{20}{798}; \qquad Q = \left(\frac{31}{2} \cdot \frac{32}{2} \cdot \frac{33}{2} \cdots \frac{60}{2}\right) : (1 \cdot 3 \cdot 5 \cdots 59).$$

**Lời giải.** Ta có

$$P = \frac{10}{15} + \frac{10}{35} + \frac{10}{63} + \dots + \frac{10}{399} = 5\left(\frac{2}{3 \cdot 5} + \frac{2}{5 \cdot 7} + \dots + \frac{2}{19 \cdot 21}\right) = 5\left(\frac{1}{3} - \frac{1}{21}\right) = \frac{10}{7};$$

$$Q = \frac{1 \cdot 2 \cdot 3 \cdots 30}{1 \cdot 2 \cdot 3 \cdots 30} \cdot \frac{31 \cdot 32 \cdots 60}{2^{30}} \cdot \frac{1}{1 \cdot 3 \cdot 5 \cdots 59} = \frac{1 \cdot 2 \cdot 3 \cdots 60}{(2 \cdot 4 \cdot 6 \cdots 60)(1 \cdot 3 \cdot 5 \cdots 59)} = 1.$$

Do $1 < \dfrac{10}{7}$ nên $Q < P$. $\blacksquare$

*Nhận xét (Nguyễn Anh Quân):* Có thể đánh giá nhanh $P > \dfrac{20}{30} + \dfrac{20}{70} + \dfrac{20}{210} = \dfrac{220}{210} > 1 = Q$. Tuyên dương 5 bạn ở Nghệ An, Quảng Ngãi, Vĩnh Phúc.

## Bài T2/440 (Lớp 7)

*Cho $2014$ điểm $A_1, A_2, \dots, A_{2014}$ và một đường tròn bán kính $1$. Chứng minh rằng luôn tồn tại điểm $M$ trên đường tròn sao cho $MA_1 + MA_2 + \dots + MA_{2014} \ge 2014$.*

**Lời giải.** Lấy điểm $M$ bất kì trên đường tròn đã cho, kẻ đường kính $MN$, ta có $MN = 2$. Theo bất đẳng thức tam giác ta có $MA_k + NA_k \ge MN = 2$ ($k = 1, 2, \dots, 2014$).

Cộng từng vế $2014$ bất đẳng thức trên ta được

$$(MA_1 + MA_2 + \dots + MA_{2014}) + (NA_1 + NA_2 + \dots + NA_{2014}) \ge 2 \cdot 2014 \tag{*}$$

Suy ra tồn tại ít nhất một tổng ở vế trái $(*)$ không nhỏ hơn $2014$. Vậy trong hai điểm $M, N$ tồn tại ít nhất một điểm thỏa mãn đề bài. $\blacksquare$

*Nhận xét (Nguyễn Xuân Bình):* Tuyên dương hai bạn ở Phú Thọ và Nghệ An có lời giải tốt.

## Bài T3/440

*Chứng minh rằng $n^4 - 5n^3 - 2n^2 - 10n + 4$ không chia hết cho $49$ với mỗi số tự nhiên $n$ không có dư $3$ trong phép chia cho $7$ và chia hết cho $49$ trong trường hợp còn lại.*

**Lời giải.** Chia biểu thức $A = n^4 - 5n^3 - 2n^2 - 10n + 4$ cho $n - 3$ ta được:

$$A = (n - 3)(n^3 - 2n^2 - 8n - 34) - 98 = (n - 3)^2(n^2 + n - 5) - 49(n - 1).$$

- Khi $n = 7t + 3$ ($t \in \mathbb{Z}$), $n - 3 = 7t$ nên $A$ chia hết cho $49$.
- Khi $n = 7t + r$ ($r \in \{0, 1, 2, 4, 5, 6\}$), cả $n - 3$ và $n^2 + n - 5 = n(n + 1) + 2 - 7$ đều không chia hết cho $7$, do đó $A$ không chia hết cho $49$. $\blacksquare$

*Nhận xét (Việt Hải):* Cũng có thể phân tích $A = (n^2 + n + 2)[(n - 3)^2 - 7]$. Tuyên dương 4 bạn ở Vĩnh Phúc, Thanh Hóa, Nghệ An, Quảng Nam.

## Bài T4/440

*Giả sử $R$ là bán kính của đường tròn ngoại tiếp tam giác $ABC$. Tia phân giác trong và tia phân giác ngoài của $\widehat{ACB}$ lần lượt cắt đường thẳng $AB$ ở $E$ và ở $F$. Chứng minh rằng nếu $CE = CF$ thì $4R^2 = AC^2 + BC^2$.*

**Lời giải.** Do $CE, CF$ là các tia phân giác trong và ngoài của $\triangle ABC$ nên $CE \perp CF$. Vậy $\triangle ECF$ vuông cân tại $C$, suy ra $\widehat{CEA} = 45^\circ = \widehat{ABC} + \widehat{BCE}$ (1).

Mặt khác, $135^\circ = \widehat{CEB} = \widehat{BAC} + \widehat{ECA}$ (2). Từ (1) và (2) suy ra $\widehat{BAC} - \widehat{ABC} = 90^\circ$, nên $\widehat{BAC}$ tù.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/444/figures/fig-10-t4-440.svg' | relative_url }}" alt="Hình vẽ giải Bài T4/440">
  <figcaption>Hình vẽ giải Bài T4/440</figcaption>
</figure>

Kẻ đường kính $BD$ thì $A$ khác phía với $D$ so với $BC$ và $\widehat{BCD} = 90^\circ$. Do tứ giác $ABCD$ nội tiếp nên $\widehat{ABD} + \widehat{ACD} = 180^\circ \Rightarrow \widehat{ABC} + \widehat{CBD} + 2\widehat{BCE} = 90^\circ$.

Kết hợp với (1) ta có $\widehat{CBD} + \widehat{ACE} = 45^\circ$ (3). Lại có $CE$ là tia phân giác $\widehat{ACB}$, từ (1) và (3) suy ra $\widehat{ABC} = \widehat{CBD} \Rightarrow CA = CD$.

Áp dụng định lí Pythagore ta có $AC^2 + BC^2 = CD^2 + BC^2 = BD^2 = 4R^2$. $\blacksquare$

*Nhận xét (Nguyễn Thanh Hồng):* Tuyên dương 6 bạn ở Hà Nội, Phú Thọ, Quảng Nam, Phú Yên, Nghệ An, Quảng Trị.

## Bài T5/440

*Giải hệ phương trình*

$$\begin{cases} 2x\left(1 + \dfrac{1}{x^2 - y^2}\right) = 5 \\[8pt] 2(x^2 + y^2)\left(1 + \dfrac{1}{(x^2 - y^2)^2}\right) = \dfrac{17}{2}. \end{cases}$$

**Lời giải.** ĐK: $x \neq \pm y$ (1). Đặt $a = x + y$, $b = x - y$, ta có $a + b = 2x$, $a^2 + b^2 = 2(x^2 + y^2)$, $ab = x^2 - y^2$. Hệ trở thành:

$$(\text{I}) \begin{cases} a + \dfrac{1}{a} + b + \dfrac{1}{b} = 5 \\[8pt] a^2 + \dfrac{1}{a^2} + b^2 + \dfrac{1}{b^2} = \dfrac{17}{2}. \end{cases}$$

Đặt $u = a + \dfrac{1}{a}$, $v = b + \dfrac{1}{b}$ ($|u| \ge 2, |v| \ge 2$). Hệ $(\text{I}) \Leftrightarrow \begin{cases} u + v = 5 \\ u^2 + v^2 = \dfrac{25}{2} \end{cases} \Leftrightarrow \begin{cases} u + v = 5 \\ uv = \dfrac{25}{4} \end{cases} \Leftrightarrow u = v = \dfrac{5}{2}$.

Do đó $a \in \left\{2; \dfrac{1}{2}\right\}$ và $b \in \left\{2; \dfrac{1}{2}\right\}$. Giải $4$ trường hợp tương ứng, ta thu được $4$ nghiệm $(x; y)$:

$$(2; 0), \quad \left(\frac{5}{4}; \frac{3}{4}\right), \quad \left(\frac{5}{4}; -\frac{3}{4}\right), \quad \left(\frac{1}{2}; 0\right). \;\blacksquare$$

*Nhận xét (Trần Hữu Nam):* Tuyên dương 4 bạn ở Hà Nội, Bình Định, Quảng Nam, Phú Yên.

## Bài T6/440

*Xác định hàm số $f(x) = ax^2 + bx + c$ với $a, b, c$ là các số nguyên thỏa mãn $f(0) = 2014$, $f(2014) = 0$ và $f(2^n)$ chia hết cho $3$ với mọi số tự nhiên $n$.*

**Lời giải.** Ta có $f(0) = 2014 \Rightarrow c = 2014$. Từ $f(2014) = 0 \Rightarrow b = -1 - 2014a$ (1). Do đó $f(x) = ax^2 - (2014a + 1)x + 2014$.

- **Cách 1.** Vì $f(2^{n+1}) \;\vdots\; 3$ và $f(2^n) \;\vdots\; 3$ nên $f(2^{n+1}) - f(2^n) = 3 \cdot 2^{2n}a + 2^n b \;\vdots\; 3 \Rightarrow b \;\vdots\; 3$ (2). Từ (1) và (2) suy ra $1 + 2014a = 2013a + (a + 1) \;\vdots\; 3 \Rightarrow a = 3k + 2$ ($k \in \mathbb{Z}$).
- **Cách 2.** Thay $n = 0, 1$ được $\begin{cases} f(1) = a + b + 2014 \;\vdots\; 3 \\ f(2) = 4a + 2b + 2014 \;\vdots\; 3 \end{cases} \Leftrightarrow \begin{cases} b \;\vdots\; 3 \\ a + 1 \;\vdots\; 3 \end{cases} \Rightarrow a = 3k + 2$ ($k \in \mathbb{Z}$).

Thử lại thấy thỏa mãn. Vậy $f(x) = (3k + 2)x^2 - (6042k + 4029)x + 2014$ với $k \in \mathbb{Z}$. $\blacksquare$

*Nhận xét (Phạm Thị Bạch Ngọc):* Tuyên dương 9 bạn ở Hoà Bình, Yên Bái, Bắc Giang, Hà Tĩnh, Vĩnh Long, Đồng Nai, TP. Hồ Chí Minh.

## Bài T7/440

*Cho ba số thực dương $x, y, z$ thay đổi thỏa mãn $xy = 1 + z(x + y)$. Tìm giá trị lớn nhất của*

$$P = \frac{2xy(xy + 1)}{(1 + x^2)(1 + y^2)} + \frac{z}{1 + z^2}.$$

**Lời giải.** Ta có $xy = 1 + z(x + y) \Leftrightarrow \dfrac{1}{xy} + \dfrac{z}{x} + \dfrac{z}{y} = 1$ (1).

Đặt $\dfrac{1}{x} = \tan\dfrac{A}{2};\; \dfrac{1}{y} = \tan\dfrac{B}{2};\; z = \tan\dfrac{C}{2}$ với $A, B, C \in (0; \pi)$, (1) trở thành $\tan\dfrac{A}{2}\tan\dfrac{B}{2} + \tan\dfrac{B}{2}\tan\dfrac{C}{2} + \tan\dfrac{C}{2}\tan\dfrac{A}{2} = 1$, suy ra $A + B + C = \pi$ ($A, B, C$ là ba góc một tam giác).

Ta có $2xy(xy + 1) \le 2x^2y^2 + x^2 + y^2 \Rightarrow \dfrac{2xy(xy + 1)}{(1 + x^2)(1 + y^2)} \le \dfrac{1}{1 + \frac{1}{x^2}} + \dfrac{1}{1 + \frac{1}{y^2}}$.

Do đó

$$P \le \cos^2\frac{A}{2} + \cos^2\frac{B}{2} + \frac{1}{2}\sin C = 1 + \frac{1}{2}(\cos A + \cos B + \sin C) \tag{2}$$

Lại có $\cos A + \cos B \le 2\sin\dfrac{C}{2}$ (3) và $\sin C + \sin\dfrac{2\pi}{3} \le 2\sin\left(\dfrac{C}{2} + \dfrac{\pi}{3}\right)$. Suy ra

$$\cos A + \cos B + \sin C + \frac{\sqrt{3}}{2} \le 2\left(\sin\frac{C}{2} + \sin\left(\frac{C}{2} + \frac{\pi}{3}\right)\right) = 2\sqrt{3}\sin\left(\frac{C}{2} + \frac{\pi}{6}\right) \le 2\sqrt{3},$$

nên $\cos A + \cos B + \sin C \le \dfrac{3\sqrt{3}}{2}$ (4). Từ (2) và (4) có $P \le 1 + \dfrac{3\sqrt{3}}{4}$.

Vậy $\max P = 1 + \dfrac{3\sqrt{3}}{4}$ khi $C = \dfrac{2\pi}{3}, A = B = \dfrac{\pi}{6}$, tức $x = y = 2 + \sqrt{3};\; z = \sqrt{3}$. $\blacksquare$

*Nhận xét (Nguyễn Anh Dũng):* Tuyên dương 6 bạn ở Gia Lai, Hà Tĩnh, TP Hồ Chí Minh, Long An.

## Bài T8/440

*Cho tam giác nhọn $ABC$, ba đường cao $AA_1, BB_1, CC_1$ của tam giác đồng quy tại $H$. Chứng minh rằng điều kiện cần và đủ để tam giác $ABC$ đều là*

$$HA^2 + HB^2 + HC^2 = 4(HA_1^2 + HB_1^2 + HC_1^2).$$

**Lời giải.** Qua $A, B, C$ kẻ các đường thẳng song song với $BC, CA, AB$ tạo thành $\triangle DEF$ (hình vẽ). Khi đó $H$ là tâm đường tròn ngoại tiếp $\triangle DEF$ và $HF = 2R$ ($R$ là bán kính đường tròn ngoại tiếp $(O)$ của $\triangle ABC$).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/444/figures/fig-10-t8-440.svg' | relative_url }}" alt="Hình vẽ giải Bài T8/440">
  <figcaption>Hình vẽ giải Bài T8/440</figcaption>
</figure>

Theo Pythagore trong $\triangle HAF$ vuông tại $A$: $HA^2 = 4R^2 - BC^2$. Đặt $S_{HBC} = S_1$, $S_{HAC} = S_2$, $S_{HAB} = S_3$, ta có $HA = HA_1 \cdot \dfrac{S_2 + S_3}{S_1}$ và tương tự cho $HB, HC$.

Giả sử $BC \le CA \le AB \Rightarrow HA^2 \ge HB^2 \ge HC^2$. Kéo dài $AA_1$ cắt $(O)$ tại $A_2$, do $A_1H = A_1A_2$ nên $\mathcal{P}_{H/(O)} = HA \cdot 2HA_1 \Rightarrow HA^2 = \dfrac{\mathcal{P}_{H/(O)}^2}{4HA_1^2}$, suy ra $HA_1^2 \le HB_1^2 \le HC_1^2$ và $S_1 \le S_2 \le S_3 \Rightarrow \left(\dfrac{S_2 + S_3}{S_1}\right)^2 \ge \left(\dfrac{S_1 + S_3}{S_2}\right)^2 \ge \left(\dfrac{S_1 + S_2}{S_3}\right)^2$.

Áp dụng bất đẳng thức Chebyshev cho hai dãy đơn điệu ngược chiều:

$$HA^2 + HB^2 + HC^2 \ge \frac{1}{3}(HA_1^2 + HB_1^2 + HC_1^2)\left[\left(\frac{S_2 + S_3}{S_1}\right)^2 + \left(\frac{S_1 + S_3}{S_2}\right)^2 + \left(\frac{S_1 + S_2}{S_3}\right)^2\right]$$

Theo Bunyakovsky và Cauchy, biểu thức trong ngoặc vuông $\ge \dfrac{1}{3}\left(\dfrac{S_2 + S_3}{S_1} + \dfrac{S_1 + S_3}{S_2} + \dfrac{S_1 + S_2}{S_3}\right)^2 \ge \dfrac{1}{3} \cdot 6^2 = 12$.

Suy ra $HA^2 + HB^2 + HC^2 \ge 4(HA_1^2 + HB_1^2 + HC_1^2)$. Đẳng thức xảy ra khi và chỉ khi $\triangle ABC$ đều. $\blacksquare$

*Nhận xét (Hồ Quang Vinh):* Tuyên dương 3 bạn ở Hà Nam, Hà Tĩnh, TP Hồ Chí Minh.

## Bài L1/440

*Một ống nghiệm thủy tinh mỏng có đáy là một nửa mặt cầu $C$ có bán kính $R = 15\text{ cm}$, chứa đầy chất lỏng trong suốt chiết suất $n' = 1{,}6$. Ống được nút kín và đặt nằm ngang. Một điểm sáng $S$ đặt trên trục đối xứng $AO$ và cách $A$ là $240\text{ cm}$. Hãy xác định vị trí ảnh $S'$ của $S$ được tạo bởi các tia sáng xuất phát từ $S$ không nghiêng quá so với trục $AO$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/444/figures/fig-10-l1-440.svg' | relative_url }}" alt="Hình vẽ giải Bài L1/440">
  <figcaption>Sơ đồ khúc xạ qua chỏm cầu — Bài L1/440</figcaption>
</figure>

Theo định luật khúc xạ ánh sáng: $n\sin i = n'\sin r$ (1). Với góc $i, r$ nhỏ ta có $ni = n'r$ (2). Từ hình vẽ: $i = a + b$ (3), $r = b - c$ (4), suy ra $n(a + b) = n'(b - c)$ (5).

Với các góc nhỏ: $a \approx \dfrac{IH}{d}$, $b \approx \dfrac{IH}{R}$, $c \approx \dfrac{IH}{d'}$. Thay vào (5):

$$n\left(\frac{1}{R} + \frac{1}{d}\right) = n'\left(\frac{1}{R} - \frac{1}{d'}\right) \Rightarrow d' = \frac{n'Rd}{(n' - n)d - nR}.$$

Thay số ($n = 1$, $n' = 1{,}6$, $R = 15\text{ cm}$, $d = 240\text{ cm}$) thu được $d' = 44{,}65\text{ cm}$. $\blacksquare$

*Nhận xét (Đặng Thanh Hải):* Tuyên dương 2 bạn ở Bình Phước và Quảng Ngãi.

## Bài L2/440

*Một quả bóng được thả rơi từ độ cao $h = 2\text{ m}$ so với sàn nằm ngang. Sau mỗi va chạm, bóng bảo toàn $k = 81\%$ cơ năng. Hỏi sau thời gian bao lâu thì bóng dừng lại? Trong thời gian đó bóng đi được quãng đường bằng bao nhiêu?*

**Lời giải.** Ban đầu cơ năng $W = mgh$. Sau lần chạm đất thứ $n$, cơ năng còn $W_n = k^n mgh$, bóng nảy lên độ cao $h_n = k^n h$.

Tổng quãng đường vật đi được khi $n \to \infty$:

$$S = h + 2h(k + k^2 + \dots) = h + 2h\frac{k}{1 - k} \approx 19{,}05\text{ m}.$$

Tổng thời gian chuyển động với $t_i = \sqrt{\dfrac{2h_i}{g}}$:

$$T = \sqrt{\frac{2h}{g}}\left(1 + 2\sum_{i=1}^{\infty} (\sqrt{k})^i\right) = \sqrt{\frac{2h}{g}}\left(1 + \frac{2\sqrt{k}}{1 - \sqrt{k}}\right) \approx 12\text{ s}. \;\blacksquare$$

*Nhận xét (Nguyễn Xuân Quang):* Tuyên dương 2 bạn ở Quảng Ngãi và Bình Phước.
