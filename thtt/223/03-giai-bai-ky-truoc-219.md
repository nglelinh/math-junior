---
layout: thtt_article
title: "Giải bài kì trước (Bài T1/219 – Bài T10/219 và L1/219 – L2/219)"
slug: "03-giai-bai-ky-truoc-219"
section: "Giải bài kì trước"
author: "Đặng Hùng Thắng, Vũ Kim Thủy, Tố Nguyên, Đặng Viễn, Nguyễn Khắc Minh, Nguyễn Văn Mậu, Nguyễn Đăng Phát, M.A."
issue: 223
month: "01"
year: 1996
magazine_pages: "4–9"
pages: "4–9"
lang: vi
permalink: /thtt/223/03-giai-bai-ky-truoc-219/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/223/photos/giai-bai-ky-truoc.webp' | relative_url }}" alt="Giải bài kì trước — THTT Số 223">
</figure>

## Bài T1/219

*Chứng minh rằng nếu $n$ là số tự nhiên thỏa mãn $\dfrac{n^2 - 1}{3}$ là tích của hai số tự nhiên liên tiếp thì $n$ là tổng bình phương của hai số nguyên liên tiếp.*

**Lời giải.** Giả sử $\dfrac{n^2 - 1}{3} = a(a + 1) \Rightarrow n^2 = 3a^2 + 3a + 1 \Rightarrow 4n^2 = 12a^2 + 12a + 4 \Rightarrow 4n^2 - 1 = 3(2a + 1)^2 \Rightarrow (2n - 1)(2n + 1) = 3(2a + 1)^2$.

Vì $2n - 1$ và $2n + 1$ là hai số lẻ liên tiếp nên chúng nguyên tố cùng nhau. Vậy ta có hai khả năng:
$$\begin{cases} 2n - 1 = 3m^2 \\ 2n + 1 = p^2 \end{cases} \quad (1) \qquad \text{hoặc} \qquad \begin{cases} 2n - 1 = m^2 \\ 2n + 1 = 3p^2 \end{cases} \quad (2)$$

Nếu xảy ra $(1)$ thì $p^2 = 3m^2 + 2$, điều này vô lí vì một số chính phương chia $3$ dư $0$ hoặc $1$. Do đó chỉ có thể xảy ra $(2)$. Từ $(2)$ ta có $m$ là số lẻ. Giả sử $m = 2k + 1 \Rightarrow 2n = 4k^2 + 4k + 2 \Rightarrow n = 2k^2 + 2k + 1 = k^2 + (k + 1)^2$.

**Nhận xét.**
a) Các bạn có lời giải tốt: Vũ Trung Bằng (Quỳnh Phụ, Thái Bình), Nguyễn Thu Hà (TP Hồ Chí Minh), Ngô Anh Quân (8A Bế Văn Đàn), Vũ Thanh Hùng (9T Đông Anh, Hà Nội), Bùi Đăng Quang (9A Tam Đảo), Dương Ngọc Sơn (8 Toán Ninh Bình), Lê Ngọc Anh (8T Năng khiếu Thanh Hóa), Nguyễn Anh Tú (9T Nghĩa Tân, Hà Nội), Đinh Thế Trường (9T Kiến Xương, Thái Bình), Trần Anh Kiên (8T Bỉm Sơn, Thanh Hóa).
b) Có ba bạn có lời giải sai khi chứng minh rằng $n$ chỉ có thể là $13$.
c) Các bạn có thể chứng minh được rằng: Có vô số số nguyên dương $n$ mà $\dfrac{n^2 - 1}{3}$ là tích của hai số liên tiếp. Cụ thể đó là các số hạng của dãy $(a_n)$ cho bởi quy luật sau:
$$a_0 = 1,\quad a_1 = 13,\quad a_{n+2} = 14a_{n+1} - a_n.$$
Chẳng hạn $a_2 = 181 = 9^2 + 10^2$, $\dfrac{a_2^2 - 1}{3} = 10920 = 104 \cdot 105$.

*Đặng Hùng Thắng*

---

## Bài T2/219

*Có tồn tại hay không các số nguyên $x, y$ sao cho $2x^2 + y^2 = 1999$? Tại sao?*

**Lời giải.** Ta có $2x^2$ là chẵn còn $1999$ lẻ nên nếu $2x^2 + y^2 = 1999$ thì $y^2$ lẻ. Suy ra $y = 2k + 1$ ($k \in \mathbb{Z}$). Do đó $2x^2 + 4k^2 + 4k = 1998$. Vì $1998$ chia cho $4$ dư $2$ nên $2x^2$ không chia hết cho $4$. Suy ra $x$ lẻ. Đặt $x = 2l + 1$. Từ đó:
$$2(2l + 1)^2 + 4k^2 + 4k = 1998 \Leftrightarrow 8l^2 + 8l + 4k^2 + 4k = 1996 \Leftrightarrow 8l(l + 1) + 4k(k + 1) = 1996.$$

Dễ thấy vế trái chia hết cho $8$ mà $1996$ không chia hết cho $8$. Vô lí. Vậy không tồn tại $x, y$ nguyên sao cho $2x^2 + y^2 = 1999$.

**Nhận xét.** Rất nhiều bạn học sinh THCS trên cả nước giải tốt bài này (tiêu biểu: Nguyễn Việt Cường – Thái Nguyên, Nguyễn Thu Hằng – Bắc Ninh, Nguyễn Mạnh Thắng – Phú Thọ, Nguyễn Hà Duy – Phú Xuyên, Nguyễn Hà Minh – Hải Phòng, Ngô Anh Quân – Bế Văn Đàn Hà Nội, Mai Ngọc Khương – Nam Định, Trịnh Anh Minh – Thanh Hóa, Trần Tuấn Anh – Nha Trang, Võ Quang Tấn Thọ và Phạm Minh Hùng – TP Hồ Chí Minh, cùng nhiều bạn khác).

*Vũ Kim Thủy*

---

## Bài T3/219

*Giải hệ phương trình:*
$$\begin{cases} x^4 + y^2 = \dfrac{698}{81} & (1) \\ x^2 + y^2 + xy - 3x - 4y + 4 = 0 & (2) \end{cases}$$

**Lời giải** *(theo Trần Đức Sơn – 8 Chuyên Ba Đồn, Quảng Bình; Trần Tuấn Anh – 8T Lê Quý Đôn, Nha Trang).*

Giả sử hệ phương trình có nghiệm. Ta thấy $(2)$ tương đương với:
$$x^2 + (y - 3)x + (y - 2)^2 = 0.$$
Để phương trình này có nghiệm đối với $x$ ta phải có:
$$\Delta = (y - 3)^2 - 4(y - 2)^2 \ge 0 \quad \text{hay} \quad (y - 1)(3y - 7) \le 0,$$
từ đó suy ra:
$$1 \le y \le \frac{7}{3}. \tag{3}$$

Mặt khác phương trình $(2)$ cũng tương đương với:
$$y^2 + (x - 4)y + x^2 - 3x + 4 = 0.$$
Để phương trình này có nghiệm đối với $y$ ta phải có:
$$\Delta = (x - 4)^2 - 4(x^2 - 3x + 4) \ge 0 \quad \text{hay} \quad x(3x - 4) \le 0,$$
từ đó suy ra:
$$0 \le x \le \frac{4}{3}. \tag{4}$$

Từ $(3)$ và $(4)$ ta có:
$$x^4 + y^2 \le \frac{256}{81} + \frac{49}{9} = \frac{697}{81} < \frac{698}{81},$$
không thỏa mãn $(1)$. Vậy hệ phương trình đã cho vô nghiệm.

**Nhận xét.** Tất cả các bạn gửi lời giải đều giải đúng. Nhiều bạn trình bày lời giải tốt (tiêu biểu: Nguyễn Thu Thủy, Nguyễn Thu Hằng – Bắc Ninh; Phạm Hoàng Anh – Thường Tín, Hà Tây; Bùi Đăng Quang – Tam Đảo, Vĩnh Phú; Lê Hoàng Anh – Giảng Võ, Hà Nội; Đoàn Mạnh Hà – Tiên Lãng, Hải Phòng; Vũ Trung Bằng – Thái Bình; Nguyễn Huy Vũ – Ninh Bình; Phạm Tuấn Khanh – Thanh Hóa; Võ Sĩ Nam – Hà Tĩnh, cùng nhiều bạn khác).

*Tố Nguyên*

---

## Bài T4/219

*Cho tam giác cân $ABC$ ($AB = AC$). Gọi $M, N$ lần lượt là trung điểm của $AB, AC$. Lấy điểm $I$ trên $MN$ sao cho $IM : IN = 1 : 2$. Gọi $O$ là tâm đường tròn ngoại tiếp tam giác. Chứng minh $IO$ vuông góc với $BN$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/223/figures/fig-07-t4-219.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T4/219 — Tam giác cân ABC với M, N, I, G, O">
  <figcaption>Hình vẽ Bài T4/219</figcaption>
</figure>

**Lời giải** *(dựa theo Cao Xuân Sinh – 9 Toán, Nga Liên, Nga Sơn, Thanh Hóa).*

Gọi $G$ là trọng tâm $\triangle ABC$, trong $\triangle MNC$ ta có:
$$\frac{IM}{IN} = \frac{1}{2} \quad (\text{gt}), \qquad \frac{GM}{GC} = \frac{1}{2} \quad (\text{tính chất trọng tâm trong tam giác}).$$

Vậy $\dfrac{IM}{IN} = \dfrac{GM}{GC}$, và do đó $IG \parallel NC$. Hơn nữa $OA = OC$; $NA = NC$ nên $\triangle OAC$ cân và trung tuyến $ON$ cũng là đường cao, hay $ON \perp AC$, do đó:
$$ON \perp IG. \tag{1}$$

Mặt khác $\triangle ABC$ cân đỉnh $A$ nên $O, G$ nằm trên đường cao qua $A$, nên $OG \perp BC$, mà $MN \parallel BC$ (vì $MN$ là đường trung bình trong $\triangle ABC$) nên:
$$OG \perp IN. \tag{2}$$

Kết hợp $(2)$ với $(1)$, ta có $O$ là trực tâm $\triangle IGN$, suy ra $IO \perp BN$.

**Nhận xét.** Có $136$ bài giải, đều giải đúng. Có bài dùng diện tích, có bài dùng vectơ để giải, thường chưa ngắn gọn. Lời giải tốt gồm có: Cao Xuân Sinh (Nga Sơn, Thanh Hóa), Tiêu Công Thắng (Thanh Hóa), Đoàn Mạnh Hà (Tiên Lãng, Hải Phòng), Bùi Đăng Quang (Tam Đảo, Vĩnh Phú), Đỗ Minh Châu (Đông Anh, Hà Nội), Trần Thanh Tâm (Quảng Bình), Đỗ Quốc Bảo (Nam Định), Nguyễn Thanh Nhỏ (Buôn Mê Thuột, Đăk Lăk), Phan Thị Thu Hằng (Biên Hòa, Đồng Nai), Trần Hồng Quang (Bắc Giang), cùng nhiều bạn khác.

*Đặng Viễn*

---

## Bài T5/219

*Cho tam giác nhọn $ABC$, trực tâm $H$. Chứng minh rằng:*
$$HA + HB + HC < \frac{2}{3}(AB + BC + CA).$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/223/figures/fig-08-t5-219.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T5/219 — Tam giác nhọn ABC với trực tâm H và HM // AC, HN // AB">
  <figcaption>Hình vẽ Bài T5/219</figcaption>
</figure>

**Lời giải.** Do tam giác $ABC$ nhọn nên $H$ nằm ở bên trong tam giác đó. Từ $H$ kẻ $HM \parallel AC$; $HN \parallel AB$ ($M \in AB$; $N \in AC$). Ta có trong $\triangle AMH$:
$$HA < AM + MH.$$
Hơn nữa, $AMHN$ là hình bình hành nên $MH = AN$, do đó:
$$HA < AM + AN. \tag{1}$$

Do $H$ là trực tâm và $HN \parallel AB$; $HM \parallel AC$ nên các tam giác $BHM, CHN$ vuông tại $H$, và ta có:
$$HB < BM;\qquad HC < CN. \tag{2}$$

Kết hợp $(2)$ với $(1)$, ta có:
$$HA + HB + HC < AB + AC.$$

Một cách tương tự, ta cũng có:
$$HA + HB + HC < BC + BA \qquad \text{và} \qquad HA + HB + HC < CA + CB.$$

Vậy $3(HA + HB + HC) < 2(AB + BC + CA)$ hay:
$$HA + HB + HC < \frac{2}{3}(AB + BC + CA).$$

**Nhận xét.** Có $83$ bạn giải bài này, tất cả đều giải đúng. Các bạn có lời giải tốt: Trần Tuấn Anh (8 Toán – Lê Quý Đôn, Nha Trang), Ngô Anh Quân (8A Bế Văn Đàn, Hà Nội), Phạm Minh (9 Toán – Nguyễn Du, Gò Vấp, TP Hồ Chí Minh), Đoàn Ngọc Minh (Sông Bé), Nguyễn Trung Hiếu (Kiến Xương, Thái Bình), Lê Lâm (Phú Thọ, Vĩnh Phú), Lê Ngọc Anh (Bỉm Sơn, Thanh Hóa), Mai Tùng Sơn (Hà Tĩnh), Nguyễn Hồng Anh (10A – ĐHSP Hà Nội I).

*Đặng Viễn*

---

## Bài T6/219

*Dãy số $\{a_n\}$ được xác định như sau:*
$$a_1 = 1,\qquad a_{n+1} = a_n + \frac{1}{\sqrt[3]{a_n}} \quad (n \ge 1).$$
*Tìm tất cả các số thực $\alpha$ sao cho dãy $\{u_n\}$ xác định bởi $u_n = \dfrac{a_n^\alpha}{n}$ ($n \ge 1$) hội tụ và giới hạn của nó khác không.*

**Lời giải.** Từ cách xác định dãy $\{a_n\}$ dễ thấy $a_n > 0, \forall n \ge 1$ và $a_n^4 > \left(\sqrt[3]{a_{n-1}^4} + \dfrac{4}{3}\right)^3, \forall n \ge 2$. Suy ra $\sqrt[3]{a_n^4} > \sqrt[3]{a_{n-1}^4} + \dfrac{4}{3}, \forall n \ge 2 \Rightarrow$
$$\sqrt[3]{a_n^4} > \frac{4}{3}(n - 1),\quad \forall n \ge 2. \tag{1}$$

Mặt khác, từ công thức xác định dãy $\{a_n\}$ ta lại có:
$$a_k = \left(\sqrt[3]{a_{k-1}} + \frac{1}{3a_{k-1}}\right)^3 - \left(\frac{1}{3\sqrt[3]{a_{k-1}^5}} + \frac{1}{27a_{k-1}^3}\right),\quad \forall k \ge 2$$
$$\Rightarrow \sqrt[3]{a_k^4} < \left(\sqrt[3]{a_{k-1}} + \frac{1}{3a_{k-1}}\right)^4 = \sqrt[3]{a_{k-1}^4} + \frac{4}{3} + \frac{2}{3\sqrt[3]{a_{k-1}^4}} + \frac{4}{27\sqrt[3]{a_{k-1}^8}} + \frac{1}{81a_{k-1}^4},\quad \forall k \ge 2.$$

Do đó, với mỗi $n \ge 4$ ta đều có:
$$\sqrt[3]{a_n^4} < 1 + \frac{4}{3}(n - 1) + \frac{2}{3}\sum_{k=2}^{n} \frac{1}{\sqrt[3]{a_{k-1}^4}} + \frac{4}{27}\sum_{k=2}^{n} \frac{1}{\sqrt[3]{a_{k-1}^8}} + \frac{1}{81}\sum_{k=2}^{n} \frac{1}{a_{k-1}^4}. \tag{2}$$

Dựa vào $(1)$ và dựa vào bất đẳng thức Bunhiacôpxki ta sẽ được:

- $\displaystyle \sum_{k=2}^{n} \frac{1}{\sqrt[3]{a_{k-1}^4}} = 1 + \sum_{k=3}^{n} \frac{1}{\sqrt[3]{a_{k-1}^4}} < 1 + \frac{3}{4}\sum_{k=3}^{n} \frac{1}{k - 2} < 1 + \frac{3}{4}\sqrt{(n - 2)\sum_{k=3}^{n} \frac{1}{(k - 2)^2}}$
$$< 1 + \frac{3}{4}\sqrt{(n - 2)\left(1 + \sum_{k=4}^{n} \frac{1}{(k - 3)(k - 2)}\right)} = 1 + \frac{3}{4}\sqrt{(n - 2)\left(2 - \frac{1}{n - 2}\right)} < 1 + \frac{3}{4}\sqrt{2(n - 2)}. \tag{3}$$

- $\displaystyle \sum_{k=2}^{n} \frac{1}{\sqrt[3]{a_{k-1}^8}} = 1 + \sum_{k=3}^{n} \frac{1}{\left(\sqrt[3]{a_{k-1}^4}\right)^2} < 1 + \frac{9}{16}\sum_{k=3}^{n} \frac{1}{(k - 2)^2} < 1 + \frac{9}{8} = \frac{17}{8}. \tag{4}$

- $\displaystyle \sum_{k=2}^{n} \frac{1}{a_{k-1}^4} = 1 + \sum_{k=3}^{n} \frac{1}{\left(\sqrt[3]{a_{k-1}^4}\right)^3} < 1 + \frac{27}{64}\sum_{k=3}^{n} \frac{1}{(k - 2)^3} < 1 + \frac{27}{64}\sum_{k=3}^{n} \frac{1}{(k - 2)^2} < 1 + \frac{27}{32} = \frac{59}{32}. \tag{5}$

Từ $(2), (3), (4), (5)$ ta được:
$$\sqrt[3]{a_n^4} < \frac{4}{3}n + \frac{1}{2}\sqrt{2(n - 2)} + \frac{35}{54} + \frac{1}{81}\cdot\frac{59}{32},\quad \forall n \ge 4. \tag{6}$$

Từ $(1)$ và $(6)$ suy ra:
$$\frac{4}{3}\left(1 - \frac{1}{n}\right) < \frac{a_n^{4/3}}{n} < \frac{4}{3} + \frac{1}{2n}\sqrt{2(n - 2)} + \frac{35}{54n} + \frac{1}{81}\cdot\frac{59}{32}\cdot\frac{1}{n},\quad \forall n \ge 4. \tag{7}$$

Vì $\displaystyle \lim_{n\to\infty} \frac{4}{3}\left(1 - \frac{1}{n}\right) = \lim_{n\to\infty}\left(\frac{4}{3} + \frac{1}{2n}\sqrt{2(n - 2)} + \frac{35}{54n} + \frac{1}{81}\cdot\frac{59}{32}\cdot\frac{1}{n}\right) = \frac{4}{3}$, nên từ $(7)$ suy ra $\displaystyle \lim_{n\to\infty} \frac{a_n^{4/3}}{n} = \frac{4}{3}$. Như vậy $\alpha = \dfrac{4}{3}$ là một giá trị cần tìm.

Do $\displaystyle \lim_{n\to\infty} a_n = +\infty$ (suy ra từ $(1)$) nên:
$$\lim_{n\to\infty} a_n^{\alpha - \frac{4}{3}} = \begin{cases} +\infty & \text{nếu } \alpha > \dfrac{4}{3} \\ 0 & \text{nếu } \alpha < \dfrac{4}{3}. \end{cases}$$

Kết hợp với $\dfrac{a_n^\alpha}{n} = \dfrac{a_n^{4/3}}{n}\cdot a_n^{\alpha - \frac{4}{3}}$ suy ra:
$$\lim_{n\to\infty} \frac{a_n^\alpha}{n} = \begin{cases} +\infty & \text{nếu } \alpha > \dfrac{4}{3} \\ 0 & \text{nếu } \alpha < \dfrac{4}{3}. \end{cases}$$

Vậy $\alpha = \dfrac{4}{3}$ là giá trị duy nhất để dãy $\{u_n\}$ hội tụ và giới hạn của nó khác không.

**Nhận xét.**
1. Có $8$ bạn gửi lời giải cho bài toán. Trong số đó chỉ có các bạn: Ngô Đức Duy (12CT THPT Trần Phú – Hải Phòng), Nguyễn Vũ Hưng (12D Chuyên Ngữ ĐHQG Hà Nội) và Lê Anh Vũ (12CT Quốc học Huế) có lời giải đúng. Bạn Vũ cho lời giải khá phức tạp; bạn Hưng phải dùng tới các kiến thức vượt ra ngoài chương trình THPT để giải bài toán.
2. Bạn **Ngô Đức Duy** đã đề xuất và giải tốt Bài toán khái quát sau: *"Cho số thực dương $a$ và số thực âm $b$. Cho dãy số $\{a_n\}$ được xác định bởi $a_0 = a, a_{n+1} = a_n + a_n^b, \forall n \ge 0$. Tìm tất cả các số thực $\alpha$ sao cho dãy $\{u_n\}$ được xác định bởi $u_n = \dfrac{a_n^\alpha}{n}, \forall n \ge 1$ hội tụ và giới hạn của nó khác không."* (Đáp số: $\alpha = 1 - b$).

*Nguyễn Khắc Minh*

---

## Bài T7/219

*Cho $n, p$ là số tự nhiên và $3p = n^2 + n$. Tìm giá trị của:*
$$S = \frac{7\displaystyle\sum_{k=1}^{n} k^6 + 5(p + 1)\sum_{k=1}^{n} k^4 + p\sum_{k=1}^{n} k^2}{7\displaystyle\sum_{k=1}^{n} k^6 - 5(p - 1)\sum_{k=1}^{n} k^4 - p\sum_{k=1}^{n} k^2}.$$

**Lời giải** *(của bạn Trần Nguyên Ngọc – 11B ĐHTH Hà Nội và Trần Nam Dũng – 10CT Phan Bội Châu, Nghệ An).*

Kí hiệu $S_i = 1^i + 2^i + \ldots + n^i = \displaystyle\sum_{k=1}^{n} k^i$.

Ta có:
$$(x + 1)^{i+1} - x^{i+1} = C_{i+1}^1 x^i + C_{i+1}^2 x^{i-1} + \ldots + C_{i+1}^i x + 1.$$

Lần lượt thay $x = 1, 2, 3, \ldots, n$ rồi cộng lại ta thu được:
$$(n + 1)^{i+1} - 1 = C_{i+1}^1 S_i + C_{i+1}^2 S_{i-1} + \ldots + C_{i+1}^i S_1 + n.$$

Áp dụng công thức này lần lượt cho $i = 1, 2, 3, 4, 5, 6$ ta thu được:
$$S_2 = \frac{n(n + 1)(2n + 1)}{6},$$
$$S_4 = \frac{n(n + 1)(2n + 1)(3n^2 + 3n - 1)}{30},$$
$$S_6 = \frac{n(n + 1)(2n + 1)\left[3n^2(n + 1)^2 - (3n^2 + 3n - 1)\right]}{42}.$$
*(Ghi chú: bản in gốc ghi thiếu mẫu số $30$ và $42$ trong công thức $S_4, S_6$, nhưng các đẳng thức $7S_6, 5(p+1)S_4$ ngay sau đó đã rút gọn chính xác theo $S_2$.)*

Mặt khác $p = \dfrac{n(n + 1)}{3}$, do đó:
$$7S_6 = S_2(27p^2 - 9p + 1),$$
$$5(p + 1)S_4 = S_2(p + 1)(9p - 1),$$
$$5(p - 1)S_4 = S_2(p - 1)(9p - 1).$$

Vậy:
$$S = \frac{S_2\left[27p^2 - 9p + 1 + 9p^2 + 8p - 1 + p\right]}{S_2\left[27p^2 - 9p + 1 - 9p^2 + 10p - 1 - p\right]} = \frac{36p^2}{18p^2} = 2.$$

**Nhận xét.** Ngoài hai bạn Ngọc và Dũng ra các bạn sau cũng có lời giải tốt: Phan Anh Huy (11A Lê Quý Đôn), Thái Minh Hoàng (12T Vĩnh Long), Lê Văn Mạnh (12CT Hòa Bình), Nguyễn Xuân Tương (11A Vinh), Nguyễn Anh Hoa (10A Nam Hà), Nguyễn Anh Kiệt (11T Phú Yên). Nhiều bạn cho đáp số sai.

*Đặng Hùng Thắng*

---

## Bài T8/219

*Cho $x, y, z \ge 0$, $x + y + z = 1$, $n \in \mathbb{N}$. Hãy tìm giá trị lớn nhất của biểu thức:*
$$P = x^n y + y^n z + z^n x.$$

**Lời giải** *(của Nguyễn Hồng Minh, Nguyễn Quang Hải, Phạm Quang Hưng – 12CT Hùng Vương, Vĩnh Phú).*

1) Với $n = 0$ thì $P = x + y + z = 1$. Vậy $\max P = 1$.

2) Với $n = 1$ thì $P = xy + yz + zx \le \dfrac{1}{3}(x + y + z)^2 = \dfrac{1}{3}$. Vậy $\max P = \dfrac{1}{3}$ khi $x = y = z = \dfrac{1}{3}$.

3) Xét $n > 1$. Không giảm tổng quát, có thể coi $x = \max\{x, y, z\}$.

- Do $y \le x$ nên $y^n z \le x^{n-1} yz$. Do $z \le x$ nên $z^n x \le zx^n$ và $z^n x \le z^2 x^{n-1}$.
- Mặt khác, vì $n > 1$ nên $\dfrac{n - 1}{n} \ge \dfrac{1}{2}$ hay $\dfrac{n - 1}{n} z \ge \dfrac{z}{2}$.

Vậy:
$$\begin{aligned}
P &= x^n y + y^n z + z^n x \le x^n y + x^{n-1} yz + \frac{1}{2}z^n x + \frac{1}{2}z^n x \\
&\le x^n y + x^{n-1} yz + \frac{zx^n}{2} + \frac{z^2 x^{n-1}}{2} = x^{n-1}(x + z)\left(y + \frac{z}{2}\right) \\
&\le x^{n-1}(x + z)\left(y + \frac{n - 1}{n} z\right) = n^n \cdot \left[\underbrace{\frac{x}{n}\cdot\frac{x}{n}\cdots\frac{x}{n}}_{n-1 \text{ thừa số}}\cdot\frac{x + z}{n}\cdot\left(y + \frac{n - 1}{n}z\right)\right] \\
&\le n^n \left[\frac{(n - 1)\dfrac{x}{n} + \dfrac{x + z}{n} + y + \dfrac{n - 1}{n}z}{n + 1}\right]^{n+1} = n^n \cdot \frac{(x + y + z)^{n+1}}{(n + 1)^{n+1}} = \frac{n^n}{(n + 1)^{n+1}}.
\end{aligned}$$

Vậy $\max P = \dfrac{n^n}{(n + 1)^{n+1}}$ khi:
$$\begin{cases} x + y + z = 1 \\ z = 0 \\ \dfrac{x}{n} = \dfrac{x + z}{n} = y + \dfrac{n - 1}{n}z \end{cases} \Leftrightarrow \begin{cases} x = \dfrac{n}{n + 1} \\ y = \dfrac{1}{n + 1} \\ z = 0 \end{cases}$$
(và các hoán vị vòng quanh tương ứng).

**Nhận xét.** Các bạn sau đây có lời giải tốt: Nguyễn Lê Lực (10CT ĐHTH TP HCM), Trần Nguyên Ngọc (11CT ĐHQGHN), Nguyễn Vũ Hưng (12D Chuyên Ngữ ĐHQGHN), Lê Anh Vũ (12CT Quốc học Huế), Lê Văn An (11CT Phan Bội Châu, Nghệ An), Lê Thế Sơn, Trịnh Hữu Trung, Nguyễn Ngọc Hưng (11T Lam Sơn, Thanh Hóa).

*Nguyễn Văn Mậu*

---

## Bài T9/219

*Tìm trong tam giác $ABC$ một điểm $M$ sao cho $q = \dfrac{BC}{MA'} + \dfrac{CA}{MB'} + \dfrac{AB}{MC'}$ đạt giá trị nhỏ nhất, trong đó $MA', MB'$ và $MC'$ lần lượt là khoảng cách từ $M$ đến các cạnh $BC, CA$ và $AB$ của tam giác.*

**Lời giải** *(của nhiều bạn).* Đặt $BC = a, CA = b, AB = c$, và $MA' = x, MB' = y, MC' = z$. Thế thì đại lượng $q$ có dạng:
$$q = \frac{a}{x} + \frac{b}{y} + \frac{c}{z}.$$

Nếu gọi $S$ là diện tích tam giác $ABC$, ta có: $2S = ax + by + cz$. Do đó ta được:
$$2Sq = (ax + by + cz)\left(\frac{a}{x} + \frac{b}{y} + \frac{c}{z}\right) = a^2 + b^2 + c^2 + bc\left(\frac{y}{z} + \frac{z}{y}\right) + ca\left(\frac{z}{x} + \frac{x}{z}\right) + ab\left(\frac{x}{y} + \frac{y}{x}\right)$$
$$\ge a^2 + b^2 + c^2 + 2(bc + ca + ab) = (a + b + c)^2,$$
hay là $2Sq \ge 4p^2$, trong đó $2p = a + b + c$. Vậy:
$$\frac{a}{x} + \frac{b}{y} + \frac{c}{z} = q \ge \frac{2p^2}{S} = \frac{2p}{r},$$
trong đó $r$ là bán kính đường tròn nội tiếp tam giác.

Dấu đẳng thức xảy ra khi và chỉ khi $x = y = z$, tức là khi và chỉ khi $M$ trùng với tâm $I$ đường tròn nội tiếp tam giác:
$$q = \min = \frac{2p}{r} \Leftrightarrow M \equiv I.$$

**Nhận xét.**
$1^\circ$) Rất đông, có tới $274$ bạn tham gia giải bài toán trên và hầu hết cho lời giải đúng.
$2^\circ$) Đáng tiếc cũng còn một số bạn giải chưa trọn vẹn, không chỉ ra được giá trị nhỏ nhất của $q$, thậm chí có gần mười bạn giải sai hoàn toàn do áp dụng BĐT không đúng (kết luận tam giác phải đều!!).
$3^\circ$) Có khá đông các bạn ở các trường PTCS cũng tham gia giải bài toán trên.
$4^\circ$) Một số bạn đã biết đề xuất và giải bài toán tổng quát hơn (thay tam giác bằng đa giác ngoại tiếp được một đường tròn) hoặc bài toán tương tự trong không gian (thay tam giác bằng tứ diện hoặc hình chóp, hình đa diện ngoại tiếp được một hình cầu). Các bạn có lời giải tốt: Nguyễn Quang Hải (12CT Hùng Vương, Vĩnh Phú), Vũ Quốc Hùng (12T Lê Khiết, Quảng Ngãi), Đỗ Xuân Trọng, Đỗ Ngọc Anh (10A1 Lê Hồng Phong, Nam Hà), Phan Quang Hưng (12A Hùng Vương, Vĩnh Phú).

*Nguyễn Đăng Phát*

---

## Bài T10/219

*Gọi $S$ là diện tích toàn phần của một tứ diện gần đều $ABCD$ có độ dài các cạnh: $BC = DA = a$, $CA = DB = b$ và $AB = DC = c$. Chứng minh bất đẳng thức sau đây:*
$$\frac{1}{b^2c^2} + \frac{1}{c^2a^2} + \frac{1}{a^2b^2} \le \frac{9}{S^2}. \tag{*}$$
*Dấu bằng xảy ra khi nào?*

**Lời giải.** Vì tứ diện $ABCD$ là gần đều, nên các mặt là những tam giác bằng nhau: $\triangle BCD = \triangle ADC = \triangle DAB = \triangle CBA$. Gọi $s$ là diện tích của mỗi mặt, $R$ là bán kính đường tròn ngoại tiếp mỗi mặt và do đó $4s = S = \dfrac{abc}{R}$; thế thì BĐT $(*)$ cần chứng minh tương đương với BĐT sau đây:
$$a^2 + b^2 + c^2 \le 9R^2. \tag{1}$$

Gọi $O$ là tâm đường tròn ngoại tiếp tam giác $ABC$, ta có:
$$\begin{aligned}
a^2 + b^2 + c^2 &= \overrightarrow{BC}^2 + \overrightarrow{CA}^2 + \overrightarrow{AB}^2 \\
&= (\overrightarrow{OC} - \overrightarrow{OB})^2 + (\overrightarrow{OA} - \overrightarrow{OC})^2 + (\overrightarrow{OB} - \overrightarrow{OA})^2 \\
&= 6R^2 - 2(\overrightarrow{OB}\cdot\overrightarrow{OC} + \overrightarrow{OC}\cdot\overrightarrow{OA} + \overrightarrow{OA}\cdot\overrightarrow{OB}) \\
&= 9R^2 - (\overrightarrow{OA} + \overrightarrow{OB} + \overrightarrow{OC})^2 \le 9R^2.
\end{aligned}$$

Dấu đẳng thức đạt được khi và chỉ khi $\overrightarrow{OA} + \overrightarrow{OB} + \overrightarrow{OC} = \vec{0}$, nghĩa là $O$ trùng với trọng tâm $G$ của tam giác $ABC$, và do đó $ABC$ là một tam giác đều và $ABCD$ là một *tứ diện đều*.

**Nhận xét.**
$1^\circ$) Có $114$ bạn tham gia giải bài toán trên, hầu hết đều cho lời giải đúng. Đáng tiếc, có một bạn giải sai (cho rằng không tồn tại một tứ diện nào thỏa mãn BĐT $(*)$!!!), và cũng còn một vài bạn không chỉ ra được khi nào thì xảy ra đẳng thức.
$2^\circ$) Số lời giải bài toán trên đây bằng cách sử dụng véctơ không nhiều, đa số các bạn đều sử dụng định lý hàm sin và chuyển BĐT $(1)$ về dạng BĐT lượng giác sau đây trong tam giác:
$$(1) \Leftrightarrow \sin^2 A + \sin^2 B + \sin^2 C \le \frac{9}{4}. \tag{2}$$
$3^\circ$) Cũng có một số bạn, tuy không sử dụng véctơ, nhưng biết vận dụng công thức Lépnít:
$$MA^2 + MB^2 + MC^2 = GA^2 + GB^2 + GC^2 + 3MG^2 = \frac{1}{3}(a^2 + b^2 + c^2) + 3MG^2 \quad (\forall M). \tag{3}$$
Cho $M \equiv O$, thì được hệ thức: $9R^2 = a^2 + b^2 + c^2 + 9OG^2 \ge a^2 + b^2 + c^2$.
$4^\circ$) Các bạn có lời giải tốt: Phạm Văn Khánh (11T PTNK Hải Hưng), Trần Mạnh Tùng (11), Nguyễn Quang Hải (12CT Hùng Vương, Vĩnh Phú), Nguyễn Hồng Chung (11), Hồ Sĩ Hiền (12T Phan Bội Châu, Nghệ An), Nguyễn Ngọc Linh (10T Đào Duy Từ, Quảng Bình), Lê Duy Diễn (10T Lam Sơn, Thanh Hóa), Lê Anh Vũ (12T Quốc học Huế), Nguyễn Anh Kiệt (11T Lương Văn Chánh, Phú Yên), Lê Thái Nhân và Thái Minh Hoàng (12T1 Nguyễn Bỉnh Khiêm, Vĩnh Long).

*Nguyễn Đăng Phát*

---

## Bài L1/219

*Một con lắc đơn chiều dài $l = 0{,}4\text{ m}$ được treo vào trần ôtô đang chuyển động lên dốc (góc nghiêng $\alpha = 30^\circ$). Hãy xác định gia tốc $a$ của ôtô và chu kì dao động bé $T$ của con lắc, biết rằng vị trí cân bằng của con lắc lệch với phương thẳng đứng (về phía trước xe) một góc $\beta = 10^\circ$. Lấy $g = 9{,}8\text{ m/s}^2$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/223/figures/fig-09-l1-219.svg' | relative_url }}" alt="Hình vẽ phân tích lực con lắc đơn trong ôtô lên dốc — Bài L1/219">
  <figcaption>Hình vẽ Bài L1/219</figcaption>
</figure>

**Hướng dẫn giải.** Con lắc chịu tác dụng của 2 lực: trọng lực $\vec{P}$ và lực căng $\vec{T}$. Áp dụng định luật II Niutơn $m\vec{a} = \vec{P} + \vec{T}$ với $\vec{a}$ có phương song song với mặt phẳng nghiêng. Áp dụng định lí hàm số sin:
$$\frac{P}{\sin \gamma} = \frac{ma}{\sin \beta} \qquad \text{với } \gamma = 90^\circ + (\alpha - \beta) = 110^\circ.$$

Thay số rút ra $a = 1{,}81\text{ m/s}^2$ (chú ý là $\vec{a}$ hướng về phía dưới). Tương tự rút ra:
$$T = 2\pi\sqrt{\frac{l}{g'}} \qquad \text{với } g' = g\frac{\sin(90^\circ - \alpha)}{\sin \gamma} \approx 9\text{ m/s}^2; \quad \text{từ đó } T = 1{,}32\text{ s}.$$

**Nhận xét.** Các em có lời giải đúng và gọn: Nguyễn Hồng Minh (12A Hùng Vương, Vĩnh Phú), Nguyễn Vũ Hưng (12D Chuyên Ngữ ĐHSPNN Hà Nội), Từ Minh Hải (12CT Buôn Ma Thuột, Đăk Lăk), Lê Thanh Tâm (12CL Lê Quý Đôn, Hà Đông), Trương Minh Đức (10F Lam Sơn, Thanh Hóa), Nguyễn Quang Trường (11CL Phan Bội Châu, Nghệ An), Phạm Thanh Thế (11CL Đào Duy Từ, Quảng Bình), Lương Văn Hải (12A Bạc Liêu, Minh Hải).

*M.A.*

---

## Bài L2/219

*Cho một mạch điện như hình vẽ. Nguồn điện có suất điện động $E$, điện trở trong $r = \dfrac{8}{3}\,\Omega$, các điện trở $R_1 = 6\,\Omega$, $R_3 = 12\,\Omega$; ampe kế, dây nối và các khóa $K_1, K_2$ có điện trở không đáng kể; điện trở các vôn kế rất lớn. Khi khóa $K_1$ ngắt, $K_2$ đóng và con chạy $C$ ở đầu $N$ thì ampe kế chỉ $0{,}5\text{ A}$.*

*Khi $K_1$ và $K_2$ đều đóng, con chạy $C$ ở trong đoạn $MN$ sao cho hai vôn kế có số chỉ như nhau và ampe kế chỉ $0{,}41\text{ A}$ (lấy $0{,}41 = 9/22$).*

*Tìm suất điện động $E$ của nguồn và điện trở $R_4$ của vật dẫn $MN$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/223/figures/fig-10-l2-219.svg' | relative_url }}" alt="Sơ đồ mạch điện Bài L2/219">
  <figcaption>Hình vẽ Bài L2/219</figcaption>
</figure>

**Hướng dẫn giải.** Khi $K_1$ ngắt, $K_2$ đóng và $C$ ở $N$, các điện trở mắc $(R_1 \text{ nt } R_4) \parallel R_3$; với $I = 0{,}5\text{ A}$ rút ra:
$$E = \frac{22R_4 + 180}{3(R_4 + 18)}. \tag{1}$$

Khi $K_1$ và $K_2$ đóng, mạch điện có dạng mạch cầu: $R_{MN} = R_2$; đặt $R_{MC} = R_x$, $R_{CN} = R_y$. Vì hai vôn kế có cùng số chỉ nên $U_{MN} = 0 \Rightarrow$ mạch cân bằng, rút ra $R_y = 2R_x$ (chú ý: $R_x + R_y = R_4$).

Từ đó $I_x = 2I_y$. Biết $I_x + I_y = I = 0{,}41 = \dfrac{9}{22}$, rút ra $I_x = \dfrac{3}{11}\text{ (A)}$. Áp dụng định luật Ôm: $U_{BC} = E - rI'$ và $U_{BC} = I_x(R_1 + R_x)$, rút ra:
$$E = \frac{R_4 + 30}{11}. \tag{2}$$

Từ $(1)$ và $(2)$ suy ra $R_4 = 36\,\Omega$ (loại nghiệm $R_4 = -\dfrac{10}{3}\,\Omega$) và $E = 6\text{ V}$.

**Nhận xét.** Nhiều bạn có lời giải đúng và gọn (tiêu biểu: Nguyễn Trọng Nguyên – Lê Quý Đôn, Đà Nẵng; Nguyễn Thanh Long – Đào Duy Từ, Đồng Hới; Lý Minh Hiếu – Thái Bình; Nguyễn Mậu Phú Liêm – Lê Khiết, Quảng Ngãi; Thái Minh Trí – Vĩnh Long; Nguyễn Đình Thịnh – Phan Bội Châu, Nghệ An; Vũ Duy Hải – Lê Hồng Phong, Nam Định; Bùi Thanh Tân – Bà Rịa, Vũng Tàu; Lê Xuân Quyền – Thanh Hóa; Phạm Quang Hưng – Hùng Vương, Vĩnh Phú, cùng nhiều bạn khác).

*M.A.*
