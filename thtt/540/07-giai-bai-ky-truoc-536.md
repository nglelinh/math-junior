---
layout: thtt_article
title: "Giải bài kỳ trước (Số 536)"
slug: "07-giai-bai-ky-truoc-536"
section: "Giải bài kỳ trước"
author: "Nhiều tác giả"
issue: 540
month: 6
year: 2022
magazine_pages: "24–33"
pages: "24–33"
lang: vi
permalink: /thtt/540/07-giai-bai-ky-truoc-536/
---

<figure class="thtt-fig thtt-sec-banner">
  <img src="{{ '/public/thtt/540/photos/sec-giai-bai-ky-truoc.webp' | relative_url }}" alt="Giải bài kỳ trước">
</figure>

## Bài T1/536

**Đề bài.** Tìm số nguyên dương $k$ sao cho $k$ là ước của tổng các chữ số của $9^{2022}$ và nhận giá trị lớn nhất có thể, hoặc tìm giá trị lặp của tổng chữ số của $9^{2022}$ (đưa về số có một chữ số $k$).

**Lời giải.** *(Nguyễn Việt Hải)*

Vì $9^{2022} \vdots 9$ nên tổng các chữ số của $9^{2022}$ chia hết cho $9$. Khi thực hiện liên tiếp phép lấy tổng các chữ số cho tới khi nhận được số có một chữ số $k$ ($1 \le k \le 9$), tính chia hết cho $9$ được bảo toàn. Do đó $k \vdots 9$, suy ra $k = 9$.

## Bài T2/536

**Đề bài.** Cho tam giác $ABC$ có $\widehat{B} = 40^\circ$, $\widehat{C} = 10^\circ$. Gọi $d$ là đường trung trực của đoạn thẳng $AB$, $d'$ là đường thẳng qua $C$ và vuông góc với $d$. Gọi $D$ là giao điểm của $d$ và $d'$. Tính $\widehat{BDA}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/540/figures/fig-07-t2.svg' | relative_url }}" alt="Hình vẽ bài T2/536">
</figure>

**Lời giải.** *(Vũ Đình Hòa)*

Do $d$ là trung trực của $AB$ và $d' \perp d$ nên $d' \parallel AB$, tức $CD \parallel AB$. Suy ra $\widehat{BCD} = 180^\circ - \widehat{B} = 140^\circ$ (hoặc xét góc so le trong/đồng vị theo vị trí điểm $D$), kết hợp dựng tam giác đều phụ trên cạnh $AB$ và tính đối xứng qua trung trực $d$, ta chứng minh được tam giác $DAB$ cân tại $D$ với $\widehat{DAB} = \widehat{DBA} = 80^\circ$. Từ đó:

$$\widehat{BDA} = 180^\circ - 2 \cdot 80^\circ = 20^\circ.$$

## Bài T3/536

**Đề bài.** Giải phương trình:

$$\sqrt[4]{2x - 1} + \sqrt{1 - x} = -x^2 + 3x - 1.$$

**Lời giải.** *(Nguyễn Anh Dũng)*

Điều kiện xác định: $\frac{1}{2} \le x \le 1$.

Với $\frac{1}{2} \le x \le 1$, ta có $0 \le 2x - 1 \le 1$ và $0 \le 1 - x \le \frac{1}{2} < 1$. Áp dụng bất đẳng thức $\sqrt[n]{a} \ge a$ với mọi $0 \le a \le 1$, $n \ge 2$:

$$\sqrt[4]{2x - 1} \ge 2x - 1, \qquad \sqrt{1 - x} \ge 1 - x.$$

Cộng vế theo vế hai bất đẳng thức trên ta thu được:

$$\sqrt[4]{2x - 1} + \sqrt{1 - x} \ge (2x - 1) + (1 - x) = x.$$

Mặt khác, $x - (-x^2 + 3x - 1) = x^2 - 2x + 1 = (x - 1)^2 \ge 0$, nên $x \ge -x^2 + 3x - 1$.

Suy ra $\sqrt[4]{2x - 1} + \sqrt{1 - x} \ge x \ge -x^2 + 3x - 1$.

Dấu đẳng thức xảy ra đồng thời khi và chỉ khi $x = 1$ (thỏa mãn điều kiện). Vậy phương trình có nghiệm duy nhất $x = 1$.

## Bài T4/536

**Đề bài.** Cho tứ giác $ABCD$ có $\widehat{CAD} = 40^\circ$, $\widehat{BAC} = 50^\circ$, $\widehat{CBD} = 20^\circ$ và $\widehat{CDB} = 25^\circ$. Tính góc nhọn tạo bởi hai đường chéo của tứ giác.

**Lời giải.** *(Nguyễn Thanh Hồng)*

*Cách 1.* Kẻ đường cao $BH$ của tam giác $BCD$. Gọi $K = BD \cap AH$ và $O = AC \cap BD$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/540/figures/fig-07-t4-c1.svg' | relative_url }}" alt="Hình vẽ bài T4/536 - Cách 1">
</figure>

Ta có $\widehat{HBD} = 90^\circ - 25^\circ = 65^\circ \Rightarrow \widehat{CBH} = 65^\circ - 20^\circ = 45^\circ$, suy ra $\triangle HBC$ vuông cân tại $H$.

Tứ giác $ABHD$ có $\widehat{BAD} = \widehat{BHD} = 90^\circ$ nên $ABHD$ nội tiếp, suy ra $\widehat{HAB} = \widehat{HDB} = 25^\circ$.

Do đó $\widehat{KAC} = 50^\circ - 25^\circ = 25^\circ = \widehat{KDC}$, dẫn tới tứ giác $ADCK$ nội tiếp. Suy ra $\widehat{CKD} = \widehat{CAD} = 40^\circ$.

Vậy $\widehat{KCB} = \widehat{CKD} - \widehat{KBC} = 40^\circ - 20^\circ = 20^\circ$, nên $\triangle BKC$ cân tại $K$. Từ $HC = HB$ và $KC = KB$ suy ra $\triangle HBK = \triangle HCK$, do đó $HK$ là phân giác $\widehat{BHC}$, suy ra $\widehat{BHK} = 45^\circ$. Vì $ABHD$ nội tiếp nên $\widehat{ABD} = \widehat{AHD} = 45^\circ$.

Trong $\triangle AOB$: $\widehat{AOB} = 180^\circ - \widehat{ABO} - \widehat{BAC} = 180^\circ - 45^\circ - 50^\circ = 85^\circ$. Vậy góc nhọn tạo bởi hai đường chéo bằng $85^\circ$.

*Cách 2.* *(Theo bạn Trần Minh Hoàng, 9E, THCS Nguyễn Trãi, Nghi Xuân, Hà Tĩnh)*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/540/figures/fig-07-t4-c2.svg' | relative_url }}" alt="Hình vẽ bài T4/536 - Cách 2">
</figure>

Kẻ các đường phân giác trong $AE, AF$ của $\triangle ABC, \triangle ACD$ tương ứng. Ta có $\widehat{BAD} = 90^\circ \Rightarrow \widehat{EAF} = 45^\circ$ và $\widehat{BCD} = 180^\circ - 20^\circ - 25^\circ = 135^\circ$.

Do đó $\widehat{EAF} + \widehat{ECF} = 180^\circ$, suy ra tứ giác $AECF$ nội tiếp, kéo theo $\widehat{EFC} = \widehat{EAC} = 25^\circ = \widehat{CDB}$, nên $EF \parallel BD$.

Theo định lý Thales và tính chất đường phân giác:

$$\frac{AC}{AB} = \frac{EC}{EB} = \frac{FC}{FD} = \frac{AC}{AD} \Rightarrow AB = AD.$$

Do $\triangle ABD$ vuông cân tại $A$ nên $\widehat{ABD} = 45^\circ$, suy ra $\widehat{AOB} = 85^\circ$.

## Bài T5/536

**Đề bài.** Cho các số thực $a, b$ thỏa mãn $a + b = 2$. Tìm giá trị lớn nhất của biểu thức:

$$P = ab + \frac{1}{a^2 + b^2 + 1} - \frac{1}{a^3 + b^3 + 1} + \frac{1}{a^4 + b^4 + 1}.$$

**Lời giải.** *(Nguyễn Minh Đức)*

Với mọi số thực $a, b$, ta có:

$$2(a^4 + b^4) - (a^3 + b^3)(a + b) = (a - b)(a^3 - b^3) = \frac{1}{2}(a - b)^2\left[a^2 + b^2 + (a + b)^2\right] \ge 0.$$

Vì $a + b = 2$ nên $2(a^4 + b^4) \ge 2(a^3 + b^3) \Rightarrow a^4 + b^4 \ge a^3 + b^3$.

Hơn nữa, $a^3 + b^3 + 1 = 2(a^2 - ab + b^2) + 1 = a^2 + b^2 + (a - b)^2 + 1 > 0$, nên $a^4 + b^4 + 1 \ge a^3 + b^3 + 1 > 0$, suy ra:

$$-\frac{1}{a^3 + b^3 + 1} + \frac{1}{a^4 + b^4 + 1} \le 0.$$

Mặt khác, từ $a + b = 2$ ta có $ab \le \frac{(a + b)^2}{4} = 1$ và $a^2 + b^2 \ge \frac{(a + b)^2}{2} = 2$. Do đó:

$$P \le ab + \frac{1}{a^2 + b^2 + 1} \le 1 + \frac{1}{2 + 1} = \frac{4}{3}.$$

Đẳng thức xảy ra khi và chỉ khi $a = b = 1$. Vậy $\max P = \frac{4}{3}$.

## Bài T6/536

**Đề bài.** Cho $n$ số dương $a_1, a_2, \dots, a_n$ ($n \in \mathbb{N}^*$, $n \ge 2$). Đặt $S = a_1 + a_2 + \dots + a_n$. Chứng minh rằng:

$$(S - a_1)^{a_1}(S - a_2)^{a_2}\dots(S - a_n)^{a_n} \le \left(\frac{n - 1}{n}S\right)^S.$$

**Lời giải.** *(Phạm Thị Bạch Ngọc)*

*Cách 1.* Do $\sum_{i=1}^n \frac{a_i}{S} = 1$, áp dụng bất đẳng thức AM–GM có trọng số và bất đẳng thức Cauchy–Schwarz:

$$\prod_{i=1}^n (S - a_i)^{\frac{a_i}{S}} \le \sum_{i=1}^n \frac{a_i}{S}(S - a_i) = S - \frac{\sum_{i=1}^n a_i^2}{S} \le S - \frac{S^2/n}{S} = \frac{n - 1}{n}S.$$

Lũy thừa bậc $S$ hai vế ta được điều phải chứng minh. Dấu bằng xảy ra khi và chỉ khi $a_1 = a_2 = \dots = a_n = \frac{S}{n}$.

*Cách 2.* Lấy logarit tự nhiên hai vế, bất đẳng thức tương đương với:

$$\sum_{i=1}^n a_i \ln(S - a_i) \le S \ln\left(\frac{n - 1}{n}S\right).$$

Giả sử $a_1 \le a_2 \le \dots \le a_n$, suy ra $\ln(S - a_1) \ge \dots \ge \ln(S - a_n)$. Theo bất đẳng thức Chebyshev và AM–GM:

$$\sum_{i=1}^n a_i \ln(S - a_i) \le \frac{S}{n}\ln\prod_{i=1}^n (S - a_i) \le \frac{S}{n}\ln\left(\frac{nS - S}{n}\right)^n = S\ln\left(\frac{n - 1}{n}S\right).$$

## Bài T7/536

**Đề bài.** Cho tam giác $ABC$ không tù. Chứng minh rằng:

$$\left(\sin\frac{A}{2}\right)^{\sin\frac{A}{2}} + \left(\sin\frac{B}{2}\right)^{\sin\frac{B}{2}} + \left(\sin\frac{C}{2}\right)^{\sin\frac{C}{2}} \ge \frac{3\sqrt{2}}{2}.$$

**Lời giải.** *(Trần Hữu Nam)*

Do tam giác $ABC$ không tù nên $0 < \frac{A}{2}, \frac{B}{2}, \frac{C}{2} \le \frac{\pi}{4}$. Xét hàm số $y = f(x) = (\sin x)^{\sin x}$ trên $\left(0; \frac{\pi}{4}\right]$.

Ta có $\ln y = \sin x \ln \sin x$, lấy đạo hàm hai lần:

$$y' = y(\cos x \ln\sin x + \cos x),$$

$$y'' = y(\cos x \ln\sin x + \cos x)^2 + y\left(-\sin x \ln\sin x + \frac{\cos 2x}{\sin x}\right).$$

Với $x \in \left(0; \frac{\pi}{4}\right]$ ta có $0 < \sin x \le \frac{\sqrt{2}}{2} < 1$ nên $\ln\sin x < 0$, và $\cos 2x \ge 0$, suy ra $y'' > 0$.

Vậy $f(x)$ là hàm lồi trên $\left(0; \frac{\pi}{4}\right]$. Theo bất đẳng thức Jensen:

$$f\left(\frac{A}{2}\right) + f\left(\frac{B}{2}\right) + f\left(\frac{C}{2}\right) \ge 3f\left(\frac{A + B + C}{6}\right) = 3f\left(\frac{\pi}{6}\right) = 3\left(\frac{1}{2}\right)^{1/2} = \frac{3\sqrt{2}}{2}.$$

Dấu bằng xảy ra khi và chỉ khi $\triangle ABC$ đều.

## Bài T8/536

**Đề bài.** Cho tam giác đều $ABC$ cạnh $a$ nội tiếp đường tròn $(O)$. Một điểm $M$ di động trên đường tròn $(O)$. Gọi $I, J, K$ lần lượt là hình chiếu vuông góc của $M$ trên $BC, CA, AB$. Tìm giá trị nhỏ nhất của biểu thức $P = 4MI^4 + MJ^4 + MK^4$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/540/figures/fig-07-t8.svg' | relative_url }}" alt="Hình vẽ bài T8/536">
</figure>

**Lời giải.** *(Hồ Quang Vinh, dựa theo bạn Trần Việt Anh, 8C1, THCS & THPT Archimedes Đông Anh, Hà Nội)*

**Bổ đề.** Với mọi $M \in (O; R)$ ngoại tiếp tam giác đều $ABC$, ta có $MI^2 + MJ^2 + MK^2 = \frac{9}{4}R^2$.

*Chứng minh.* Chọn hệ trục tọa độ gốc $O$ sao cho $A(0; R)$, $B\left(-\frac{R\sqrt{3}}{2}; -\frac{R}{2}\right)$, $C\left(\frac{R\sqrt{3}}{2}; -\frac{R}{2}\right)$. Phương trình các cạnh:

$$AB: x\sqrt{3} - y + R = 0, \qquad AC: x\sqrt{3} + y - R = 0, \qquad BC: y + \frac{R}{2} = 0.$$

Với $M(x; y) \in (O)$ ta có $x^2 + y^2 = R^2$, do đó:

$$MI^2 + MJ^2 + MK^2 = \left(y + \frac{R}{2}\right)^2 + \frac{[x\sqrt{3} - (y - R)]^2 + [x\sqrt{3} + (y - R)]^2}{4} = \frac{6x^2 + 6y^2 + 3R^2}{4} = \frac{9}{4}R^2.$$

Trở lại bài toán, đặt $MI = x, MJ = y, MK = z$ với $x^2 + y^2 + z^2 = \frac{9}{4}R^2$ và $a = R\sqrt{3}$. Theo bất đẳng thức Cauchy–Schwarz:

$$P = 4x^4 + y^4 + z^4 \ge \frac{(x^2 + y^2 + z^2)^2}{\frac{1}{4} + 1 + 1} = \frac{\frac{81}{16}R^4}{\frac{9}{4}} = \frac{9}{4}R^4 = \frac{a^4}{4}.$$

Vậy $\min P = \frac{a^4}{4}$, đạt được khi $2x = y = z$, tức $M$ là điểm chính giữa cung nhỏ $BC$ (hay $AM$ là đường kính của $(O)$).

## Bài T9/536

**Đề bài.** Cho tam giác nhọn $ABC$ nội tiếp đường tròn $(O; R)$, các đường trung tuyến $AA_1, BB_1, CC_1$ lần lượt cắt $(O)$ tại $A_2, B_2, C_2$. Chứng minh rằng:

$$A_1A_2 + B_1B_2 + C_1C_2 \ge \frac{3R}{2}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/540/figures/fig-07-t9.svg' | relative_url }}" alt="Hình vẽ bài T9/536">
</figure>

**Lời giải.** *(Tạ Duy Phượng, theo lời giải của bạn Trần Việt Anh)*

**Bổ đề 1.** Trong mọi tam giác $ABC$, ta có $\cos A + \cos B + \cos C \le \frac{3}{2}$.

*Chứng minh.* Biến đổi:

$$\cos A + \cos B + \cos C - \frac{3}{2} = -2\left(\sin\frac{C}{2} - \frac{1}{2}\cos\frac{A - B}{2}\right)^2 - \frac{1}{2}\left(1 - \cos^2\frac{A - B}{2}\right) \le 0.$$

**Bổ đề 2.** Với tam giác nhọn $ABC$, $OA_1 + OB_1 + OC_1 \le \frac{3R}{2}$.

*Chứng minh.* Vì $OA_1 \perp BC$ và $\widehat{BOA_1} = \widehat{A}$ nên $OA_1 = R\cos A$. Tương tự $OB_1 = R\cos B$, $OC_1 = R\cos C$. Theo Bổ đề 1, $OA_1 + OB_1 + OC_1 = R(\cos A + \cos B + \cos C) \le \frac{3R}{2}$.

Theo bất đẳng thức tam giác, $A_1A_2 \ge OA_2 - OA_1 = R - OA_1$. Cộng ba bất đẳng thức tương tự:

$$A_1A_2 + B_1B_2 + C_1C_2 \ge 3R - (OA_1 + OB_1 + OC_1) \ge 3R - \frac{3R}{2} = \frac{3R}{2}.$$

Dấu bằng xảy ra khi và chỉ khi $\triangle ABC$ đều.

## Bài T10/536

**Đề bài.** Cho $p$ là số nguyên tố và $n$ là số nguyên lớn hơn $4$. Chứng minh rằng đa thức $f(x) = x^n - px^2 + px + p^2$ không thể phân tích được thành tích của hai đa thức với hệ số nguyên có bậc lớn hơn hay bằng $1$.

**Lời giải.** *(Đặng Hùng Thắng, dựa theo bạn Trần Thị Thanh Thư, THPT chuyên Quốc học Huế và bạn Trần Việt Anh)*

Giả sử $f(x) = g(x)h(x)$ với $g(x) = \sum_{i=0}^m a_i x^i$, $h(x) = \sum_{j=0}^t b_j x^j \in \mathbb{Z}[x]$, $m, t \ge 1$ và $a_m = b_t = 1$. Khi đó $a_0 b_0 = p^2$.

- **Trường hợp 1:** Đúng một trong hai số $a_0, b_0$ chia hết cho $p$, giả sử $p \mid a_0$, $p \nmid b_0$. Gọi $k \le m \le n - 1$ là chỉ số nhỏ nhất sao cho $p \nmid a_k$. Hệ số $c_k$ của $x^k$ trong $f(x)$ chia hết cho $p$ (vì $k \le n - 1$), nhưng $c_k = a_k b_0 + a_{k-1} b_1 + \dots + a_0 b_k \equiv a_k b_0 \pmod p$, dẫn đến $p \mid a_k b_0$, mâu thuẫn.
- **Trường hợp 2:** Cả $a_0, b_0$ đều chia hết cho $p$. Gọi $r, s$ là các chỉ số nhỏ nhất sao cho $p \nmid a_r$ và $p \nmid b_s$. Đặt $v = r + s$. Hệ số $c_v = a_r b_s + \sum_{i+j=v, (i,j)\ne(r,s)} a_i b_j \not\equiv 0 \pmod p$, do đó $v = n$, suy ra $r = m$ và $s = t$. Vậy $a_0, \dots, a_{m-1}$ và $b_0, \dots, b_{t-1}$ đều chia hết cho $p$.

Nếu $m, t \ge 2$ thì $p = c_1 = a_0 b_1 + a_1 b_0 \vdots p^2$, vô lý. Do đó $m = 1$ hoặc $t = 1$, tức $f(x)$ có nghiệm nguyên $h \in \mathbb{Z}$.

Từ $h^n = ph^2 - ph - p^2$ suy ra $h \ne 0$ và $p \mid h \Rightarrow |h| \ge p$. Vì $n > 4$:

$$p^2 h^2 \le |h|^4 < |h|^n = |ph^2 - ph - p^2| \le ph^2 + p|h| + p^2 \Rightarrow p < 1 + \frac{1}{|h|} + \frac{p}{h^2} \le 1 + \frac{1}{p} + \frac{1}{p} \le 2,$$

mâu thuẫn vì $p \ge 2$. Vậy $f(x)$ bất khả quy trên $\mathbb{Z}[x]$.

## Bài T11/536

**Đề bài.** Tìm tất cả các hàm số $f : \mathbb{Q} \to \mathbb{Q}$ thỏa mãn $f(1) = 0$ và:

$$f(xy - y) = f(x)f(y) + f(x) - 1, \qquad \forall x, y \in \mathbb{Q}. \quad (1)$$

**Lời giải.** *(Nguyễn Văn Mậu)*

Thay $y = 1$ vào $(1)$ với $f(1) = 0$, ta được $f(x - 1) = f(x) - 1 \Leftrightarrow f(x + 1) = f(x) + 1$, $\forall x \in \mathbb{Q}$.

Bằng quy nạp theo cả hai chiều nguyên dương và nguyên âm, ta có $f(x + n) = f(x) + n$ với mọi $x \in \mathbb{Q}$, $n \in \mathbb{Z}$. Đặc biệt với $x \in \mathbb{Z}$: $f(x) = f(1) + (x - 1) = x - 1$.

Thay $x = n + 1$ và $y = \frac{1}{n}$ ($n \in \mathbb{Z} \setminus \{0\}$) vào $(1)$ và dùng $f(n + 1) = n$:

$$0 = f(1) = n f\left(\frac{1}{n}\right) + n - 1 \Rightarrow f\left(\frac{1}{n}\right) = \frac{1}{n} - 1.$$

Tiếp theo, thay $x = m + 1$ ($m \in \mathbb{Z}$) và $y = \frac{1}{n}$ ($n \in \mathbb{Z}^+$) vào $(1)$:

$$f\left(\frac{m}{n}\right) = f(m + 1)f\left(\frac{1}{n}\right) + f(m + 1) - 1 = m\left(\frac{1}{n} - 1\right) + m - 1 = \frac{m}{n} - 1.$$

Vậy $f(x) = x - 1$ với mọi $x \in \mathbb{Q}$. Thử lại thấy thỏa mãn.

## Bài T12/536

**Đề bài.** Cho tam giác $ABC$ nội tiếp đường tròn $(O)$, đường phân giác góc $\widehat{BAC}$ cắt $BC$ tại $E$ và cắt lại $(O)$ tại $P$. $P'$ là điểm đối xứng với $P$ qua $BC$. $AP'$ cắt $BC$ tại $K$; $L$ là trực tâm tam giác $AEK$. Chứng minh đường tròn đường kính $AL$ tiếp xúc với đường tròn Euler của tam giác $ABC$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/540/figures/fig-07-t12.svg' | relative_url }}" alt="Hình vẽ bài T12/536">
</figure>

**Lời giải.** *(Nguyễn Minh Hà, theo bạn Lê Hồ Trọng Tín, THPT Kế Sách, Sóc Trăng)*

Gọi $(O_e)$ là đường tròn Euler của $\triangle ABC$, $H$ là trực tâm $\triangle ABC$, $M, N$ lần lượt là trung điểm của $BC, AP'$; $T = EL \cap AK$ và $Q$ là điểm đối xứng của $N$ qua $O_e$.

Dễ thấy $NO_e$ là đường trung bình của hình thang $AHOP'$ (vì $AH \parallel P'O$). Lại có $O, M$ thuộc $PP'$ và $\overrightarrow{AH} = 2\overrightarrow{OM}$, nên:

$$\overrightarrow{NO_e} = \frac{1}{2}\left(\overrightarrow{AH} + \overrightarrow{P'O}\right) = \frac{1}{2}\left(2\overrightarrow{OM} + \overrightarrow{P'M} + \overrightarrow{MO}\right) = \frac{1}{2}\left(\overrightarrow{OM} + \overrightarrow{MP}\right) = \frac{1}{2}\overrightarrow{OP}.$$

Suy ra $NO_e = \frac{1}{2}R$, tức là $N \in (O_e)$. Do đó $TN \perp TQ$. Kết hợp với $TN \equiv AK \perp TL$, ta suy ra $Q \in TL$.

Chú ý rằng $N \in TA$ và $NQ \equiv NO_e \parallel AH \equiv AL$, từ đó phép vị tự tâm $T$ biến $(O_e)$ thành đường tròn đường kính $AL$. Vậy $(O_e)$ tiếp xúc với đường tròn đường kính $AL$ tại $T$.

## Bài L1/536

**Đề bài.** Cho ba điểm $A, B, C$ thẳng hàng, theo thứ tự xa dần nguồn âm. Mức cường độ âm tại $A, B, C$ lần lượt là $40\text{ dB}$; $35{,}9\text{ dB}$ và $30\text{ dB}$. Biết khoảng cách giữa $A$ và $B$ là $30\text{ m}$, tính khoảng cách giữa $B$ và $C$.

**Lời giải.** *(Đinh Thị Thái Quỳnh)*

Ta có cường độ âm tại $A, B, C$:

$$I_A = 10^{-12}\cdot 10^4 = 10^{-8}\text{ W/m}^2, \quad I_B = 10^{-12}\cdot 10^{3,59} \approx 3{,}89\cdot 10^{-9}\text{ W/m}^2, \quad I_C = 10^{-9}\text{ W/m}^2.$$

Vì $I = \frac{\mathcal{P}}{4\pi R^2}$, từ tỉ số $\frac{I_B}{I_A} = \frac{R_A^2}{R_B^2} = 0{,}389$ và $R_B - R_A = 30\text{ m}$ suy ra $R_A = 0{,}6237 R_B$, tìm được $R_A \approx 49{,}72\text{ m}$, $R_B \approx 79{,}72\text{ m}$.

Tương tự, $\frac{I_C}{I_A} = \frac{R_A^2}{R_C^2} = 0{,}1 \Rightarrow R_C = \frac{R_A}{\sqrt{0{,}1}} \approx 157{,}24\text{ m}$.

Vậy khoảng cách giữa $B$ và $C$ là $BC = R_C - R_B \approx 78\text{ m}$.

## Bài L2/536

**Đề bài.** Đoạn mạch điện $AB$ gồm đoạn $AM$ (biến trở $R$ nối tiếp cuộn cảm thuần $L$) mắc nối tiếp với đoạn $MB$ (tụ điện $C$). Điện áp xoay chiều có tần số góc $\omega$ thỏa mãn $2\omega^2 LC = 3$. Khi $R = R_0$ công suất tiêu thụ trên mạch đạt cực đại và $u_{AM} = 240\sqrt{2}\cos\omega t\text{ (V)}$. Viết biểu thức điện áp $u_{AB}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/540/figures/fig-07-l2.svg' | relative_url }}" alt="Sơ đồ mạch điện và giản đồ vectơ bài L2/536">
</figure>

**Lời giải.** *(Nguyễn Xuân Quang)*

Từ $2\omega^2 LC = 3 \Rightarrow Z_L = 1{,}5 Z_C$. Khi công suất cực đại: $R_0 = |Z_L - Z_C| = 0{,}5 Z_C$, suy ra $Z_L = 3R_0$ và $Z_L - Z_C = R_0$.

Theo giản đồ vectơ:

$$\tan\varphi_{AM} = \frac{Z_L}{R_0} = 3 \Rightarrow \varphi_{AM} \approx 72^\circ, \qquad \tan\varphi_{AB} = \frac{Z_L - Z_C}{R_0} = 1 \Rightarrow \varphi_{AB} = 45^\circ.$$

Vậy $u_{AB}$ trễ pha hơn $u_{AM}$ một góc $72^\circ - 45^\circ = 27^\circ = \frac{3\pi}{20}\text{ rad}$.

Về biên độ:

$$\frac{U_{AB}}{U_{AM}} = \frac{\sqrt{R_0^2 + (Z_L - Z_C)^2}}{\sqrt{R_0^2 + Z_L^2}} = \frac{\sqrt{2}}{\sqrt{10}} = \frac{1}{\sqrt{5}} \Rightarrow U_{0AB} = \frac{240\sqrt{2}}{\sqrt{5}} = 48\sqrt{10}\text{ V}.$$

Vậy phương trình điện áp hai đầu đoạn mạch $AB$ là:

$$u_{AB} = 48\sqrt{10}\cos\left(\omega t - \frac{3\pi}{20}\right)\text{ (V)}.$$

*Chú thích:* Tòa soạn ghi nhận nhiều học sinh từ Hà Nội, Hà Tĩnh, Hưng Yên, Bình Định, Thừa Thiên Huế, TP. Hồ Chí Minh, Lâm Đồng, Đà Nẵng, Đồng Tháp, Sóc Trăng, Phú Thọ, Nghệ An, Bắc Ninh có lời giải tốt cho các bài kỳ trước.
