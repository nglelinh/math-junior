---
layout: thtt_article
title: "Lời giải các bài toán thi chọn học sinh giỏi Quốc gia lớp 12 THPT năm 2009, môn Toán"
slug: "12-loi-giai-thi-chon-hsg-quoc-gia-lop-12-thpt-2009"
section: "Các kì thi Toán"
author: "Nguyễn Khắc Minh (Cục Khảo thí và Kiểm định CLGD – Bộ GD&ĐT)"
issue: 392
month: "02"
year: 2010
magazine_pages: "28–31"
pages: "28–31"
lang: vi
permalink: /thtt/392/12-loi-giai-thi-chon-hsg-quoc-gia-lop-12-thpt-2009/
---

### Câu 1

*Giải hệ phương trình sau:*

$$\begin{cases} \dfrac{1}{\sqrt{1 + 2x^2}} + \dfrac{1}{\sqrt{1 + 2y^2}} = \dfrac{2}{\sqrt{1 + 2xy}} \\[10pt] \sqrt{x(1 - 2x)} + \sqrt{y(1 - 2y)} = \dfrac{2}{9}. \end{cases}$$

**Lời giải.** Điều kiện xác định của hệ PT: $0 \le x \le \dfrac{1}{2}$, $0 \le y \le \dfrac{1}{2}$ $(*)$.

*Nhận xét:* Với điều kiện $(*)$, ta có $\dfrac{1}{\sqrt{1 + 2x^2}} + \dfrac{1}{\sqrt{1 + 2y^2}} \le \dfrac{2}{\sqrt{1 + 2xy}}$. Đẳng thức xảy ra khi và chỉ khi $x = y$.

*Chứng minh.* Theo BĐT Bunyakovsky ta có:

$$\left(\frac{1}{\sqrt{1 + 2x^2}} + \frac{1}{\sqrt{1 + 2y^2}}\right)^2 \le 2\left(\frac{1}{1 + 2x^2} + \frac{1}{1 + 2y^2}\right) \qquad (1)$$

Đẳng thức xảy ra $\Leftrightarrow x = y$. Lại có:

$$\frac{1}{1 + 2x^2} + \frac{1}{1 + 2y^2} - \frac{2}{1 + 2xy} = \frac{2(y - x)^2(2xy - 1)}{(1 + 2xy)(1 + 2x^2)(1 + 2y^2)} \le 0 \quad (\text{do } (*)).$$

Suy ra $\dfrac{1}{1 + 2x^2} + \dfrac{1}{1 + 2y^2} \le \dfrac{2}{1 + 2xy}$ $(2)$, đẳng thức xảy ra $\Leftrightarrow x = y$. Từ $(1)$ và $(2)$ ta được BĐT cần chứng minh.

Từ Nhận xét suy ra hệ PT đã cho tương đương với:

$$\begin{cases} x = y \\ \sqrt{x(1 - 2x)} + \sqrt{y(1 - 2y)} = \dfrac{2}{9} \end{cases} \Leftrightarrow \left[\begin{array}{l} x = y = \dfrac{9 - \sqrt{73}}{36} \\[8pt] x = y = \dfrac{9 + \sqrt{73}}{36}. \end{array}\right.$$

Vậy hệ PT đã cho có tất cả hai nghiệm là hai cặp số $(x; y)$ vừa nêu trên. $\blacksquare$

### Câu 2

*Cho dãy số thực $(x_n)$ xác định bởi $x_1 = \dfrac{1}{2}$ và $x_n = \dfrac{\sqrt{x_{n-1}^2 + 4x_{n-1}} + x_{n-1}}{2}$ với mọi $n \ge 2$. Với mỗi số nguyên dương $n$, đặt $y_n = \displaystyle\sum_{i=1}^{n} \dfrac{1}{x_i^2}$. Chứng minh rằng dãy số $(y_n)$ có giới hạn hữu hạn khi $n \to +\infty$. Hãy tìm giới hạn đó.*

**Lời giải.** Từ định nghĩa dãy $(x_n)$ dễ thấy $x_n > 0$, $\forall n \ge 1$ $(1)$. Viết lại hệ thức xác định dãy $(x_n)$ dưới dạng $2x_n - x_{n-1} = \sqrt{x_{n-1}^2 + 4x_{n-1}}$, $\forall n \ge 2$. Từ đó $x_{n-1} = x_n^2 - x_n x_{n-1}$, $\forall n \ge 2$. Dẫn tới:

$$\frac{1}{x_n^2} = \frac{1}{x_{n-1}} - \frac{1}{x_n}, \quad \forall n \ge 2 \qquad (2)$$

Vì thế, với mọi $n \ge 2$, ta có:

$$y_n = \sum_{i=1}^{n}\frac{1}{x_i^2} = \frac{1}{x_1^2} + \sum_{i=2}^{n}\left(\frac{1}{x_{i-1}} - \frac{1}{x_i}\right) = \frac{1}{x_1^2} + \frac{1}{x_1} - \frac{1}{x_n} = 6 - \frac{1}{x_n}.$$

Từ $(1)$ và $(2)$ suy ra $\left(\dfrac{1}{x_n}\right)$ là một dãy giảm, bị chặn dưới bởi $0$. Do đó $\left(\dfrac{1}{x_n}\right)$ hội tụ và từ $(2)$ ta được $\lim \dfrac{1}{x_n} = 0$. Suy ra $(y_n)$ hội tụ và $\lim y_n = 6$. $\blacksquare$

### Câu 3

*Trong mặt phẳng, cho hai điểm cố định $A, B$ ($A \ne B$). Xét một điểm $C$ di động trong mặt phẳng sao cho $\widehat{ACB} = \alpha$, trong đó $\alpha$ là một góc cho trước ($0^\circ < \alpha < 180^\circ$). Đường tròn tâm $I$ nội tiếp tam giác $ABC$ tiếp xúc với các cạnh $AB, BC$ và $CA$ tương ứng tại $D, E$ và $F$. Các đường thẳng $AI$ và $BI$ lần lượt cắt đường thẳng $EF$ tại $M$ và $N$. Chứng minh rằng:*

1. *Đoạn thẳng $MN$ có độ dài không đổi;*
2. *Đường tròn ngoại tiếp tam giác $DMN$ luôn đi qua một điểm cố định.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/392/figures/12-cau-3.svg' | relative_url }}" alt="Hình vẽ Câu 3 VMO 2009">
  <figcaption>Hình vẽ Câu 3</figcaption>
</figure>

**Lời giải.**

1. Xét tam giác $AFM$, ta có:

$$\widehat{AMF} = 180^\circ - (\widehat{MFA} + \widehat{FAM}) = 90^\circ - (\widehat{EFI} + \widehat{FAM}) = 90^\circ - \left(\frac{\widehat{C}}{2} + \frac{\widehat{A}}{2}\right) = \frac{\widehat{B}}{2} = \widehat{IBA}.$$

Lại có $\widehat{NIM} = \widehat{AIB}$ (đối đỉnh). Suy ra $\triangle IMN \sim \triangle IBA$ $(*)$. Vì thế, hạ $IH \perp MN$, ta được $\dfrac{MN}{BA} = \dfrac{IH}{ID} = \dfrac{IH}{IF} = \sin\widehat{EFI} = \sin\dfrac{\alpha}{2}$. Do đó $MN = BA\sin\dfrac{\alpha}{2}$ (không đổi).

2. Dễ thấy các điểm $F$ và $D$ đối xứng với nhau qua đường thẳng $AM$. Kết hợp điều này với $(*)$, ta được $\widehat{IMD} = \widehat{IBD}$. Do đó tứ giác $IMBD$ nội tiếp. Suy ra $\widehat{BMA} = 90^\circ$, hay tam giác $BMA$ vuông tại $M$. Vì thế, gọi $P$ là trung điểm của $AB$, ta có $\widehat{BPM} = 2\widehat{BAM} = \widehat{BAC}$.

Do các điểm $E$ và $D$ đối xứng với nhau qua đường thẳng $BN$ nên từ $(*)$ ta được $\widehat{MND} = 2\widehat{INM} = 2\widehat{IAB} = \widehat{BAC}$. Vì thế $\widehat{BPM} = \widehat{MND}$, suy ra bốn điểm $M, N, D, P$ cùng nằm trên một đường tròn. Chứng tỏ đường tròn ngoại tiếp $\triangle DMN$ luôn đi qua điểm cố định $P$ — trung điểm của đoạn thẳng $AB$. $\blacksquare$

### Câu 4

*Cho ba số thực $a, b, c$ thỏa mãn điều kiện: Với mỗi số nguyên dương $n$, $a^n + b^n + c^n$ là một số nguyên. Chứng minh rằng tồn tại các số nguyên $p, q, r$ sao cho $a, b, c$ là ba nghiệm của phương trình $x^3 + px^2 + qx + r = 0$.*

**Lời giải.** Với mỗi số nguyên dương $n$, đặt $T_n = a^n + b^n + c^n \in \mathbb{Z}$. Ta chứng minh $p = -(a + b + c)$, $q = ab + bc + ca$ và $r = -abc$ là các số nguyên.

Rõ ràng $p = -T_1 \in \mathbb{Z}$. Ta có các biểu diễn: $T_2 = p^2 - 2q$ $(1)$; $T_3 = -p^3 + 3pq - 3r$ $(2)$; $T_{n+3} = -pT_{n+2} - qT_{n+1} - rT_n$, $\forall n \ge 1$ $(3)$.

- Từ $(1)$ suy ra $2q \in \mathbb{Z}$ $(4)$. Từ $(2)$ suy ra $2pT_3 = -2p^4 + 6p^2 q - 6pr$, nên $6pr \in \mathbb{Z}$ $(5)$.
- Ở $(3)$ cho $n = 1$ được $T_4 = p^4 - 4p^2 q + 4pr + 2q^2$, suy ra $3T_4 = 3p^4 - 12p^2 q + 12pr + 6q^2$. Kết hợp $(4)$ và $(5)$ suy ra $6q^2 \in \mathbb{Z}$, kết hợp với $2q \in \mathbb{Z}$ ta được $q \in \mathbb{Z}$.
- Vì thế từ $(2)$ suy ra $3r \in \mathbb{Z}$, nên $r = \dfrac{m}{3}$ với $m \in \mathbb{Z}$ $(6)$. Mặt khác từ $(3)$ có $rT_n \in \mathbb{Z}$, $\forall n \ge 1$, nên $mT_n \equiv 0 \pmod{3}$, $\forall n \ge 1$ $(7)$.
  - Nếu tồn tại $n$ sao cho $(T_n, 3) = 1$ thì từ $(7)$ suy ra $m \equiv 0 \pmod{3}$, vì thế $r \in \mathbb{Z}$.
  - Nếu $T_n \equiv 0 \pmod{3}$ với mọi $n \ge 1$ thì $p = -T_1 \equiv 0 \pmod{3}$ và $T_3 \equiv 0 \pmod{3}$, nên từ $(2)$ suy ra $r \in \mathbb{Z}$.

Bài toán được chứng minh. $\blacksquare$

### Câu 5

*Cho số nguyên dương $n$. Kí hiệu $T$ là tập hợp gồm $2n$ số nguyên dương đầu tiên. Hỏi có tất cả bao nhiêu tập con $S$ của $T$ có tính chất: Trong $S$ không tồn tại các số $a, b$ mà $|a - b| \in \{1; n\}$? (Tập rỗng được coi là tập con có tính chất nêu trên).*

**Lời giải.** Kí hiệu $d_n$ là số tập con thỏa mãn. Xét bảng ô vuông kích thước $2 \times n$ điền các số từ $1$ đến $2n$ như Hình 1. Gọi ô thứ $n$ của hàng 1 (chứa $n$) và ô thứ 1 của hàng 2 (chứa $n + 1$) là *hai ô đặc biệt*. Khi đó hai số $a, b \in T$ có $|a - b| \in \{1; n\}$ khi và chỉ khi chúng nằm ở hai ô kề nhau hoặc ở hai ô đặc biệt.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/392/figures/12-cau-5-h1.svg' | relative_url }}" alt="Hình 1 Câu 5 — Bảng 2 x n điền số 1 đến 2n">
  <figcaption>Hình 1</figcaption>
</figure>

Kí hiệu $k_n$ là số cách chọn ô mà không có hai ô kề nhau được chọn $(*)$, và $s_n$ là số cách chọn thỏa $(*)$ đồng thời chọn cả hai ô đặc biệt. Ta có $d_n = k_n - s_n$.

- **Tính $k_n$:** Gọi $t_n$ là số cách chọn ô thỏa $(*)$ từ bảng khuyết đơn $2 \times n$ (Hình 2).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/392/figures/12-cau-5-h2.svg' | relative_url }}" alt="Hình 2 Câu 5 — Bảng khuyết đơn 2 x n">
  <figcaption>Hình 2</figcaption>
</figure>

Ta có $k_n = k_{n-1} + 2t_{n-1}$ $(1)$ và $t_n = k_{n-1} + t_{n-1}$. Từ đó $k_n = 2k_{n-1} + k_{n-2}$ ($\forall n \ge 3$) $(2)$ với $k_1 = 3, k_2 = 7$ $(3)$. Giải phương trình đặc trưng $x^2 - 2x - 1 = 0$ được:

$$k_n = \frac{(1 + \sqrt{2})^{n+1} + (1 - \sqrt{2})^{n+1}}{2} \qquad (5)$$

- **Tính $s_n$:** Dễ thấy $s_1 = 0, s_2 = s_3 = 1$, và với $n \ge 4$ ta có $s_n = h_{n-2}$, trong đó $h_n$ là số cách chọn ô thỏa $(*)$ từ bảng khuyết kép $2 \times n$ (Hình 3), đặt $h_1 = 1$, có $h_2 = 4$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/392/figures/12-cau-5-h3.svg' | relative_url }}" alt="Hình 3 Câu 5 — Bảng khuyết kép 2 x n">
  <figcaption>Hình 3</figcaption>
</figure>

Với $n \ge 3$, $h_n = k_{n-2} + 2t_{n-2} + h_{n-2} = k_{n-1} + h_{n-2}$ $(6)$. Từ $(2)$ và $(6)$ suy ra $2h_n - k_n = 2h_{n-2} - k_{n-2} \Rightarrow 2h_n - k_n = (-1)^n$ ($\forall n \ge 1$). Vì thế $s_n = h_{n-2} = \dfrac{k_{n-2} + (-1)^{n-2}}{2}$ ($\forall n \ge 3$).

Vậy $d_1 = 3$, $d_2 = 6$, và với mọi $n \ge 3$:

$$d_n = \frac{2k_n - k_{n-2} + (-1)^{n-3}}{2},$$

trong đó $k_n$ được xác định theo $(5)$. $\blacksquare$
