---
layout: thtt_article
title: "Giải bài kì trước (Các bài của Số 452)"
slug: "12-giai-bai-ky-truoc-452"
section: "Giải bài kì trước"
author: "Nhiều tác giả"
issue: 456
month: "06"
year: 2015
magazine_pages: "18–26"
pages: "18–26"
lang: vi
permalink: /thtt/456/12-giai-bai-ky-truoc-452/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/456/photos/header-giai-bai-ky-truoc.webp' | relative_url }}" alt="Giải bài kì trước">
</figure>

## Bài T1/452
*Cho $x, y \in \mathbb{N}^*$. Tìm giá trị nhỏ nhất của $A = |36^x - 5^y|$.*

**Lời giải.** $36^x$ tận cùng bằng $6$, $5^y$ tận cùng bằng $5$, nên $A$ chỉ có thể tận cùng bằng $1$ hoặc $9$. Với $x = 1, y = 2$ ta có $A = 36 - 25 = 11$. Ta loại $A = 1$ và $A = 9$:
- Nếu $36^x - 5^y = 1 \Rightarrow 36^x - 1 = 5^y$, vô lí vì vế trái chia hết cho $35$ (nên chia hết cho $7$) còn vế phải không chia hết cho $7$.
- Nếu $5^y - 36^x = 9 \Rightarrow 36^x + 9 = 5^y$, vô lí vì vế trái chia hết cho $3$ còn vế phải không chia hết cho $3$.

Vậy $\min A = 11$. $\blacksquare$ *(Việt Hải — các bạn giải đúng từ Vĩnh Phúc, Quảng Ngãi, Cần Thơ).*

## Bài T2/452
*Gọi $O$ là trung điểm $AB$. Trên một nửa mặt phẳng bờ $AB$, vẽ $Ox \perp Oy$. Lấy $M \in Ox, N \in Oy$ ($M, N \neq O$). Chứng minh $AM + BN \ge MN$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/456/figures/giai452-t2.svg' | relative_url }}" alt="Hình vẽ Bài T2/452">
  <figcaption>Hình vẽ Bài T2/452</figcaption>
</figure>

**Lời giải.** Lấy $P$ trên tia đối của $Ox$ sao cho $OP = OM$. Ta có $\triangle OAM = \triangle OBP$ (c.g.c) $\Rightarrow AM = BP$ và $AM \parallel BP$. Vì $ON$ là trung trực $MP$ nên $MN = PN$. Do đó $AM + BN = BP + BN \ge NP = MN$. Dấu bằng xảy ra khi $AM \parallel BN$. $\blacksquare$ *(Nguyễn Xuân Bình — các bạn giải tốt từ Nghệ An, Quảng Ngãi, Cần Thơ).*

## Bài T3/452
*Giải hệ bất phương trình:*
$$\begin{cases} 2\sqrt{x^2 - xy + y^2} \le (x + y)^2 & (1) \\ \sqrt{1 - (x + y)^2} = 1 - x & (2). \end{cases}$$

**Lời giải.** ĐK: $|x + y| \le 1, x \le 1$.
- Với $x + y = 0$: (2) cho $x = 0 \Rightarrow y = 0$, cặp $(0; 0)$ thỏa mãn (1).
- Với $x + y \neq 0$: $x^2 - xy + y^2 = \dfrac{1}{4}(x + y)^2 + \dfrac{3}{4}(x - y)^2 \ge \dfrac{1}{4}(x + y)^2 \Rightarrow (x + y)^2 \ge 2\sqrt{x^2 - xy + y^2} \ge |x + y| \Rightarrow |x + y| \ge 1$. Kết hợp ĐK được $|x + y| = 1$, thế vào (2) được $(1; 0)$ và $(1; -2)$ đều không thỏa mãn (1).

Vậy nghiệm duy nhất là $(0; 0)$. $\blacksquare$ *(Nguyễn Anh Quân — các bạn giải đúng từ Nghệ An, Vĩnh Phúc, Hải Dương, Hà Nội).*

## Bài T4/452
*Cho $\triangle ABC$ cân tại $A$ nội tiếp $(O)$, đường kính $AK$, $I$ thuộc cung nhỏ $AB$, $KI \cap BC = M$. Trung trực của $MI$ cắt $AB, AC$ tại $D, E$; $N$ là trung điểm $DE$. Chứng minh $A, M, N$ thẳng hàng.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/456/figures/giai452-t4.svg' | relative_url }}" alt="Hình vẽ Bài T4/452">
  <figcaption>Hình vẽ Bài T4/452</figcaption>
</figure>

**Lời giải.** Gọi $F = DE \cap BI$. Vì $DE \perp MI$ và $AI \perp MI$ nên $AI \parallel DE$. Ta có $\widehat{IFE} = 180^\circ - \widehat{FIA} = \widehat{ACB} = \widehat{ABC}$, lại có $\widehat{IFE} = \widehat{EFM}$ nên $\widehat{DFM} = \widehat{DBM} \Rightarrow DFBM$ nội tiếp $\Rightarrow \widehat{DMB} = \widehat{IFE} = \widehat{ACB} \Rightarrow MD \parallel AC$. Hơn nữa $\widehat{IDE} = \widehat{EDM} = \widehat{IBC} = 180^\circ - \widehat{IAC} = \widehat{AED}$, nên $AIDE$ là hình thang cân $\Rightarrow AE = ID = MD$. Vậy $ADME$ là hình bình hành, suy ra $A, N, M$ thẳng hàng. $\blacksquare$ *(Nguyễn Thanh Hồng — các bạn giải tốt từ Hà Nội, Bắc Ninh, Phú Thọ, Vĩnh Phúc, TP. Hồ Chí Minh).*

## Bài T5/452
*Tìm $m \in \mathbb{Z}$ để phương trình $x^3 + (m + 1)x^2 - (2m - 1)x - (2m^2 + m + 4) = 0$ (1) có nghiệm nguyên.*

**Lời giải.**
- *Cách 1:* Biến đổi (1) thành $(x + m + 1)(x^2 - 2m + 1) = 5$. Vì hai thừa số cùng lẻ nên $x, m$ cùng chẵn, suy ra $x^2 - 2m + 1 \equiv 1 \pmod 4 \Rightarrow x^2 - 2m + 1 \in \{1; 5\}$. Giải hai hệ thu được $x = 2 \Rightarrow m = 2$ và $x = -4 \Rightarrow m = 8$.
- *Cách 2:* Xem (1) là phương trình bậc hai ẩn $m$: $2m^2 - (x^2 - 2x - 1)m - (x^3 + x^2 + x - 4) = 0$, có $\Delta = (x^2 + 2x + 3)^2 - 40 = k^2$. Giải $(x^2 + 2x + 3 + k)(x^2 + 2x + 3 - k) = 40$ cũng được $m = 2$ và $m = 8$. $\blacksquare$ *(Phạm Thị Bạch Ngọc).*

## Bài T6/452
*Cho $a, b, c \ge 0$. Chứng minh $(a + bc)^2 + (b + ca)^2 + (c + ab)^2 \ge \sqrt{2}(a + b)(b + c)(c + a)$.*

**Lời giải.** Giả sử $(a - 1)(b - 1) \ge 0 \Rightarrow c(ab + 1) \ge c(a + b)$ (1). Ta có:

$$(a + bc)^2 + (b + ca)^2 + (c + ab)^2 \ge \frac{(a + bc + b + ca)^2}{2} + (c + ab)^2 \ge \sqrt{2}(a + b)(c + 1)(c + ab).$$

Mặt khác, $(c + 1)(c + ab) - (b + c)(c + a) = c(ab + 1 - a - b) \ge 0$ theo (1), suy ra đpcm. Đẳng thức xảy ra khi $a = b = c = 0$ hoặc $(a, b, c) = (\sqrt{2}, \sqrt{2}, 0)$ và các hoán vị. $\blacksquare$ *(Nguyễn Anh Dũng).*

## Bài T7/452
*Cho $\triangle ABC$ cân tại $A$ nội tiếp $(O)$, $D$ là trung điểm $AB$, $CD \cap (O) = E$. Kẻ $CF \parallel AE$ ($F \in (O)$), $EF \cap AC = G$. Chứng minh $BG$ là tiếp tuyến của $(O)$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/456/figures/giai452-t7.svg' | relative_url }}" alt="Hình vẽ Bài T7/452">
  <figcaption>Hình vẽ Bài T7/452</figcaption>
</figure>

**Lời giải.** Gọi $H = AF \cap CE$. Do $AEFC$ là hình thang cân nên $O, H, G$ thẳng hàng và $OG \perp AE$. Lại có $AB = AC = EF \Rightarrow BE \parallel AF \Rightarrow \triangle BDE = \triangle ADH \Rightarrow BEAH$ là hình bình hành $\Rightarrow AE \parallel BH \Rightarrow OH \perp BH$. Gọi $K = BH \cap (O)$ ($K \neq B$) thì $H$ là trung điểm $BK$, kết hợp $AE \parallel BK$ suy ra $A(EHBK) = -1 \Rightarrow EBFK$ là tứ giác điều hòa, nên tiếp tuyến tại $B, K$ của $(O)$ và $EF$ đồng quy (1). Hơn nữa $\dfrac{KA}{KC} = \dfrac{BE}{BF} = \dfrac{KE}{KF} = \dfrac{BA}{BC}$ nên $ABCK$ là tứ giác điều hòa $\Rightarrow$ tiếp tuyến tại $B, K$ và $AC$ đồng quy (2). Từ (1), (2) và $G = EF \cap AC$ suy ra $GB$ tiếp xúc $(O)$. $\blacksquare$ *(Hồ Quang Vinh).*

## Bài T8/452
*Tìm giá trị nhỏ nhất của $f(x) = \sqrt{\sin x + \tan x} + \sqrt{\cos x + \cot x}$.*

**Lời giải.** ĐK: $\sin x, \cos x$ khác $0$ và cùng dấu. Xét $x \in \left(\pi; \dfrac{3\pi}{2}\right)$, đặt $\sin x = -a, \cos x = -b$ ($a, b \in (0; 1)$) và $m = a + b \in (1; \sqrt{2}]$. Ta có:

$$f^2(x) = \frac{1}{ab} - (a + b) + \sqrt{2}(a + b - 1) = \frac{2}{m^2 - 1} + (\sqrt{2} - 1)m - \sqrt{2}$$

$$= \left[\frac{2}{m^2 - 1} + (2\sqrt{2} - 2)(m + 1) + (2\sqrt{2} + 2)(m - 1)\right] - (3\sqrt{2} + 1)m + 4 - \sqrt{2}.$$

Áp dụng AM–GM cho ba số trong ngoặc vuông (được $\ge 6$) và đánh giá $m \le \sqrt{2}$ suy ra $f^2(x) \ge 4 - 2\sqrt{2} \Rightarrow f(x) \ge \sqrt{4 - 2\sqrt{2}}$. Dấu bằng đạt khi $x = \dfrac{5\pi}{4} + k2\pi$ ($k \in \mathbb{Z}$). $\blacksquare$ *(Nguyễn Văn Mậu).*

## Bài T9/452
*Trên lưới $12 \times 12$ các điểm nguyên dương, mỗi điểm tô bởi $1$ trong $3$ màu. Chứng minh tồn tại hình chữ nhật có cạnh song song trục tọa độ mà $4$ đỉnh cùng màu.*

**Lời giải.** Có $144$ điểm tô $3$ màu nên có ít nhất $48$ điểm cùng màu (giả sử đỏ). Chọn đúng $48$ điểm đỏ và gọi $a_i$ là số điểm đỏ ở cột $i$ ($\sum_{i=1}^{12} a_i = 48$). Tổng số cặp điểm đỏ cùng cột là:

$$\sum_{i=1}^{12} C_{a_i}^2 = \frac{1}{2}\sum_{i=1}^{12} a_i^2 - 24 \ge \frac{1}{2}\cdot\frac{48^2}{12} - 24 = 72 > 66 = C_{12}^2.$$

Theo nguyên lí Dirichlet, tồn tại hai cặp ở hai cột khác nhau có cùng cặp tung độ, tạo nên hình chữ nhật $4$ đỉnh màu đỏ. $\blacksquare$ *(Đặng Hùng Thắng).*

## Bài T10/452
*Tìm số nguyên dương $t$ nhỏ nhất để tồn tại các số nguyên $x_1, \ldots, x_t$ thỏa mãn $x_1^3 - x_2^3 + x_3^3 - \dots + (-1)^{t-1}x_t^3 = 2065^{2014}$.*

**Lời giải.** Mọi lập phương chia $9$ dư $0, \pm 1$, còn $2065^{2014} \equiv 4^{2014} \equiv 4 \pmod 9$, nên $t \notin \{1, 2, 3\}$. Với $t = 4$, ta có $2065 = 10^3 + 10^3 + 4^3 + 1^3$, suy ra $2065^{2014} = x_1^3 - x_2^3 + x_3^3 - x_4^3$ với $x_1 = 10\cdot 2065^{671}, x_2 = -10\cdot 2065^{671}, x_3 = 4\cdot 2065^{671}, x_4 = -2065^{671}$. Vậy $t = 4$. $\blacksquare$ *(Trần Hữu Nam).*

## Bài T11/452
*Cho $a \in \mathbb{N}^*$ và dãy $(x_n)$ xác định bởi $x_1 = 1$, $x_{n+1} = \sqrt{x_n^2 + 2ax_n + 2a + 1} - \sqrt{x_n^2 - 2ax_n + 2a + 1}$. Xác định $a$ để $(x_n)$ có giới hạn hữu hạn.*

**Lời giải** *(theo Nguyễn Hồ Minh Phước, THPT chuyên Quốc Học Huế).* Ta có $x_2 = \sqrt{4a + 2} - \sqrt{2}$. Điều kiện $x_3$ xác định là $x_2^2 - 2ax_2 + 2a + 1 \ge 0 \Leftrightarrow F = 2a(\sqrt{4a + 2} - 3 - \sqrt{2}) + 4\sqrt{2a + 1} - 5 \le 0$. Kiểm tra trực tiếp thấy $F > 0$ với mọi $a \ge 3$ (nên $x_3$ không xác định).

Với $a \in \{1; 2\}$, hàm $f(x) = \sqrt{(x + a)^2 + 2a + 1 - a^2} - \sqrt{(x - a)^2 + 2a + 1 - a^2}$ xác định, đồng biến trên $\mathbb{R}^+$ và bị chặn trên bởi $4a$. Do $x_1 = 1 < x_2$ nên dãy tăng và bị chặn trên, suy ra hội tụ về $c = \dfrac{2}{\sqrt{3}}\sqrt{4a^2 - 2a - 1}$. Vậy $a \in \{1; 2\}$. $\blacksquare$ *(Nguyễn Minh Đức).*

## Bài T12/452
*Cho $\triangle ABC$, đường thẳng $\Delta$ không qua đỉnh cắt $BC, CA, AB$ tại $A_1, B_1, C_1$. Gọi $A_b, A_c$ là điểm đối xứng của $A_1$ qua $AB, AC$; $A_a$ là trung điểm $A_b A_c$. Xác định $B_b, C_c$ tương tự. Chứng minh $A_a, B_b, C_c$ thẳng hàng.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/456/figures/giai452-t12a.svg' | relative_url }}" alt="Hình 1 — Bài T12/452">
  <figcaption>Hình 1</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/456/figures/giai452-t12b.svg' | relative_url }}" alt="Hình 2 — Bài T12/452">
  <figcaption>Hình 2</figcaption>
</figure>

**Lời giải.** Dùng bổ đề: nếu hai bộ ba điểm thẳng hàng $(A_1, A_2, A_3)$ và $(B_1, B_2, B_3)$ có cùng tỉ số đơn $k$ thì trung điểm $C_1, C_2, C_3$ của $A_i B_i$ thẳng hàng và có cùng tỉ số đơn $k$. Gọi $A_0, B_0, C_0$ là chân đường cao từ $A, B, C$; $B', C'$ là điểm đối xứng của $B, C$ qua $AC, AB$. Do đối xứng trục bảo toàn tỉ số đơn: $\dfrac{\overline{A_b B}}{\overline{A_b C'}} = \dfrac{\overline{A_1 B}}{\overline{A_1 C}} = \dfrac{\overline{A_c B'}}{\overline{A_c C}}$. Áp dụng bổ đề cho $(A_b, B, C')$ và $(A_c, B', C)$ suy ra $A_a \in B_0 C_0$ và $\dfrac{\overline{A_a B_0}}{\overline{A_a C_0}} = \dfrac{\overline{A_1 B}}{\overline{A_1 C}}$. Tương tự cho $B_b, C_c$ rồi áp dụng định lí Menelaus hai lần suy ra $A_a, B_b, C_c$ thẳng hàng. $\blacksquare$ *(Nguyễn Minh Hà).*

## Bài L1/452
*Xylanh thẳng đứng đầu dưới chìm trong nước, đầu trên thông khí quyển. Kéo chậm pittông (tiết diện $S = 1\text{ dm}^2$, khối lượng không đáng kể) từ mặt nước lên độ cao $H = 15\text{ m}$, biết $p_0 = 10^5\text{ Pa}$. Tính công kéo pittông.*

**Lời giải.** Cột nước dâng tối đa tới độ cao $h = \dfrac{p_0}{d_n} = \dfrac{10^5}{10000} = 10\text{ m}$. Trong đoạn đầu $0 \to h$, lực kéo tăng đều từ $0$ đến $P = d_n S h$, nên công $A_1 = \dfrac{P}{2}h = \dfrac{1}{2}\cdot 10000 \cdot 0{,}01 \cdot 10^2 = 5000\text{ J}$. Khi pittông tách khỏi mặt nước (từ $10\text{ m}$ đến $15\text{ m}$), lực kéo không đổi bằng $p_0 S$, nên $A_2 = p_0 S(H - h) = 10^5 \cdot 0{,}01 \cdot 5 = 5000\text{ J}$. Tổng công $A = A_1 + A_2 = 10\text{ kJ}$. $\blacksquare$ *(Nguyễn Xuân Quang).*

## Bài L2/452
*Đoạn mạch xoay chiều $RLC$ nối tiếp ($R, C, \omega$ không đổi, $L$ thay đổi). Biết khi $L = L_1$ và $L = L_2$ thì $U_L$ như nhau. Xác định $L$ theo $L_1, L_2$ để $U_L$ đạt cực đại.*

**Lời giải.** Ta có $U_L = \dfrac{U}{\sqrt{(R^2 + Z_C^2)\dfrac{1}{Z_L^2} - \dfrac{2Z_C}{Z_L} + 1}}$, đạt cực đại khi $Z_L = \dfrac{R^2 + Z_C^2}{Z_C} \Rightarrow Z_L Z_C = R^2 + Z_C^2$ (1). Từ $U_{L1} = U_{L2}$ biến đổi và thế (1) thu được $Z_L(Z_{L1} + Z_{L2}) = 2Z_{L1} Z_{L2}$, hay $\dfrac{1}{Z_L} = \dfrac{1}{2}\left(\dfrac{1}{Z_{L1}} + \dfrac{1}{Z_{L2}}\right)$, suy ra $L = \dfrac{2L_1 L_2}{L_1 + L_2}$. $\blacksquare$ *(Đinh Thái Quỳnh).*
