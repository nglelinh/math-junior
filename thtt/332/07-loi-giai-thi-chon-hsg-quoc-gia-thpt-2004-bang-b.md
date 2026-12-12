---
layout: thtt_article
title: "Lời giải các bài toán thi chọn học sinh giỏi quốc gia THPT môn Toán năm 2004 — Bảng B"
slug: "07-loi-giai-thi-chon-hsg-quoc-gia-thpt-2004-bang-b"
section: "Thi học sinh giỏi Quốc gia"
author: "Nguyễn Khắc Minh (Cục Khảo thí và Kiểm định CLGD – Bộ GD&ĐT)"
issue: 332
month: "02"
year: 2005
magazine_pages: "9–11"
pages: "9–11"
lang: vi
permalink: /thtt/332/07-loi-giai-thi-chon-hsg-quoc-gia-thpt-2004-bang-b/
---

## Bài 1

**Đề bài.** Giải hệ phương trình:

$$\begin{cases} x^3 + 3xy^2 = -49 \\ x^2 - 8xy + y^2 = 8y - 17x \end{cases}$$

**Lời giải.**

- **Cách 1:** Đặt $u = x + y$, $v = x - y$, suy ra $x = \dfrac{u + v}{2}$, $y = \dfrac{u - v}{2}$. Hệ trở thành:

$$\begin{cases} u^3 - 27 = -v^3 - 125 & (1) \\ -3u^2 + 9u = -5v^2 - 25v & (2) \end{cases}$$

Lấy $(1) + 3 \cdot (2)$ ta thu được $(u - 3)^3 = -(v + 5)^3 \Leftrightarrow u = -(v + 2)$ (3). Thay (3) vào (1) dẫn đến $v^2 + 2v - 15 = 0 \Leftrightarrow v \in \{3; -5\}$.
  - Với $v = 3 \Rightarrow u = -5 \Rightarrow (x, y) = (-1, -4)$.
  - Với $v = -5 \Rightarrow u = 3 \Rightarrow (x, y) = (-1, 4)$.

- **Cách 2:** Nhân phương trình thứ hai với $3$ rồi cộng vào phương trình thứ nhất:

$$(x + 1)\left[(x + 1)^2 + 3(y - 4)^2\right] = 0 \Leftrightarrow x = -1$$

Thế $x = -1$ vào phương trình đầu được $y^2 = 16 \Leftrightarrow y = \pm 4$. Kiểm tra trực tiếp thấy cả hai nghiệm đều thỏa mãn.

Vậy hệ có hai nghiệm là $(-1, 4)$ và $(-1, -4)$.

## Bài 2

**Đề bài.** Cho tam giác nhọn $ABC$ nội tiếp $(O)$, trực tâm $H$. Lấy $P \in \overset{\frown}{BC}$ (không chứa $A$, $P \ne B, C$). Dựng $D$ sao cho $\overrightarrow{AD} = \overrightarrow{PC}$, gọi $K$ là trực tâm $\triangle ACD$. Hình chiếu vuông góc của $K$ lên $BC, AB$ lần lượt là $E, F$. Chứng minh $EF$ đi qua trung điểm của $HK$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/332/figures/hsgqg-2004-bang-b-bai2.svg' | relative_url }}" alt="Hình vẽ Bài 2 Bảng B — Đường thẳng EF đi qua trung điểm HK">
  <figcaption>Hình vẽ Bài 2 (Bảng B)</figcaption>
</figure>

**Lời giải.** Kí hiệu $(XYZ)$ là đường tròn ngoại tiếp $\triangle XYZ$. Ta dùng tính chất quen thuộc: điểm đối xứng của trực tâm một tam giác qua mỗi cạnh nằm trên đường tròn ngoại tiếp tam giác đó.

1. Do $\overrightarrow{AD} = \overrightarrow{PC}$ nên $ADCP$ là hình bình hành, suy ra $\widehat{APC} = \widehat{ADC}$, nên $(ABC)$ đối xứng với $(ADC)$ qua $AC$.
2. Vì $K$ là trực tâm $\triangle ADC$ nên điểm đối xứng của $K$ qua $AC$ thuộc $(ADC)$, do đó $(AKC)$ cũng đối xứng với $(ADC)$ qua $AC$. Suy ra $(AKC) \equiv (ABC)$, hay $K \in (ABC)$ (trên cung $BC$ chứa $A$).
3. Gọi $N = EF \cap AH$ và $M$ là giao điểm thứ hai của $AH$ với $(ABC)$. Ta có $NM \perp BC \Rightarrow NM \parallel KE$ (1).
4. Do $\widehat{KEB} = \widehat{KFB} = 90^\circ$ nên $K, E, F, B$ đồng viên, suy ra $\widehat{NEK} = \widehat{ABK} = \widehat{NMK}$ (vì $ABMK$ nội tiếp). Từ đó $NMEK$ nội tiếp (2).
5. Kết hợp (1) và (2), $NMEK$ là hình thang cân nên $\widehat{NME} = \widehat{KNM}$ (3). Mặt khác $H$ và $M$ đối xứng nhau qua $BC$ nên $\widehat{NME} = \widehat{EHM}$ (4). Từ (3) và (4) suy ra $\widehat{KNM} = \widehat{EHM} \Rightarrow KN \parallel EH$.
6. Do đó $KNHE$ là hình bình hành, suy ra $EF$ (chứa đường chéo $NE$) đi qua trung điểm của $HK$.

*Chú ý:* Kết quả vẫn đúng với mọi $P \in (ABC) \setminus \{A, B, C\}$.

## Bài 3

**Đề bài.** Với mọi số nguyên $n \ge 2$ và mọi số nguyên $k$ thỏa mãn $2n - 3 \le k \le \dfrac{n(n - 1)}{2}$, chứng minh tồn tại $n$ số thực phân biệt $a_1, a_2, \dots, a_n$ sao cho tập các tổng $\{a_i + a_j \mid 1 \le i < j \le n\}$ có đúng $k$ phần tử phân biệt.

**Lời giải.** Chứng minh bằng quy nạp theo $n \ge 2$. Với $n = 2$, $k = 1$, hiển nhiên đúng. Giả sử mệnh đề đúng đến $n = m \ge 2$; ta xét $n = m + 1$ với $2m - 1 \le k \le \dfrac{m(m + 1)}{2}$:

- **Trường hợp 1:** $3m - 3 \le k \le \dfrac{m(m + 1)}{2}$. Khi đó $2m - 3 \le k - m \le \dfrac{m(m - 1)}{2}$. Theo giả thiết quy nạp, chọn được $m$ số thực phân biệt $a_1, \dots, a_m$ tạo ra đúng $k - m$ tổng đôi một khác nhau. Đặt $a_{m+1} = \max_{1 \le i < j \le m}(a_i + a_j) + 1$. Khi đó $m$ tổng mới $a_i + a_{m+1}$ ($1 \le i \le m$) đôi một khác nhau và lớn hơn mọi tổng cũ, tạo thành đúng $(k - m) + m = k$ tổng phân biệt.
- **Trường hợp 2:** $2m - 1 \le k \le 3m - 3$. Chọn tập $T = \{1, 2, \dots, m, k - m + 2\}$. Vì $k \ge 2m - 1 \Rightarrow k - m + 2 > m$, nên $T$ gồm $m + 1$ số phân biệt. Mọi tổng $a + b$ ($a, b \in T, a \ne b$) đều nguyên và nằm trong đoạn $[3; k + 2]$; ngược lại mọi số nguyên trong $[3; k + 2]$ đều biểu diễn được dưới dạng $a + b$. Vậy có đúng $(k + 2) - 3 + 1 = k$ tổng phân biệt.

Theo nguyên lí quy nạp, bài toán được chứng minh.

## Bài 4

**Đề bài.** Cho dãy số thực $(x_n)$ xác định bởi $x_1 = 1$ và

$$x_{n+1} = \frac{(2 + \cos 2\alpha)x_n + \cos^2\alpha}{(2 - 2\cos 2\alpha)x_n + 2 - \cos 2\alpha} \qquad (n \ge 1)$$

Tìm mọi tham số thực $\alpha$ để dãy $y_n = \sum_{k=1}^{n} \dfrac{1}{2x_k + 1}$ hội tụ và tính giới hạn đó.

**Lời giải.** Xem Lời giải Bài 4 Bảng A *(THTT số 330, tháng 12/2004)*.

## Bài 5

**Đề bài.** Cho $x, y, z > 0$ thỏa mãn $x + y + z = 4$ và $xyz = 2$. Tìm giá trị lớn nhất và nhỏ nhất của $P = x^4 + y^4 + z^4$.

**Lời giải.** Xem Lời giải Bài 5 Bảng A, phần tìm $\min Q, \max Q$ *(THTT số 331, tháng 1/2005)*.

- $\min P = 383 - 165\sqrt{5}$ (chẳng hạn tại $x = 3 - \sqrt{5}$, $y = z = \dfrac{1 + \sqrt{5}}{2}$).
- $\max P = 18$ (chẳng hạn tại $x = 2, y = z = 1$).

## Bài 6

**Đề bài.** Tìm tất cả các bộ ba số nguyên dương $(x, y, z)$ thỏa mãn:

$$(x + y)(1 + xy) = 2^z \qquad (1)$$

**Lời giải.** Do tính đối xứng giữa $x$ và $y$, trước hết ta giải với điều kiện $x \le y$.

Từ (1) suy ra $x, y$ đều lẻ, $z \ge 2$, và tồn tại số nguyên dương $m < z$ sao cho

$$x + y = 2^m \quad (2), \qquad 1 + xy = 2^{z - m} \quad (3)$$

Vì $(1 + xy) - (x + y) = (x - 1)(y - 1) \ge 0$ nên $2^{z - m} \ge 2^m \Rightarrow m \le \dfrac{z}{2}$.

- **Trường hợp $x = 1$:** Từ (2), (3) suy ra $y = 2^m - 1$ và $z = 2m$ ($m \in \mathbb{N}^*$). Thử lại thỏa mãn.
- **Trường hợp $x > 1$:** Vì $x$ lẻ nên $x \ge 3 \Rightarrow 2^m = x + y \ge 6 \Rightarrow m \ge 3$. Ta có

$$x^2 - 1 = x(x + y) - (1 + xy) = 2^m x - 2^{z - m} = 2^m(x - 2^{z - 2m})$$

Suy ra $x^2 - 1 \;\vdots\; 2^m$. Do $\gcd(x - 1, x + 1) = 2$, một trong hai số $x - 1$ hoặc $x + 1$ chia hết cho $2^{m - 1}$. Tuy nhiên $0 < x - 1 \le \dfrac{x + y}{2} - 1 = 2^{m - 1} - 1 < 2^{m - 1}$, nên $x - 1$ không chia hết cho $2^{m - 1}$. Do đó $x + 1 \;\vdots\; 2^{m - 1}$.

Mặt khác $x + 1 < x + y = 2^m$, suy ra $x + 1 = 2^{m - 1}$, tức là $x = 2^{m - 1} - 1$ và $y = 2^{m - 1} + 1$. Thay vào (3): $1 + (2^{m-1} - 1)(2^{m-1} + 1) = 2^{2(m-1)} = 2^{z - m} \Rightarrow z = 3m - 2$ ($m \ge 3$). Thử lại thỏa mãn.

Kết luận, tất cả các nghiệm nguyên dương $(x, y, z)$ là:
- $(1, 2^m - 1, 2m)$ và $(2^m - 1, 1, 2m)$ với $m \in \mathbb{N}^*$;
- $(2^{m - 1} - 1, 2^{m - 1} + 1, 3m - 2)$ và $(2^{m - 1} + 1, 2^{m - 1} - 1, 3m - 2)$ với $m \in \mathbb{N}^*, m \ge 3$.
