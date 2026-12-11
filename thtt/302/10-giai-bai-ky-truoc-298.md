---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 298)"
slug: "10-giai-bai-ky-truoc-298"
section: "Giải bài kì trước"
author: "Nhiều tác giả"
issue: 302
month: "08"
year: 2002
magazine_pages: "14–21"
pages: "14–21"
lang: vi
permalink: /thtt/302/10-giai-bai-ky-truoc-298/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/302/photos/banner-giai-bai-ky-truoc.webp' | relative_url }}" alt="Giải bài kì trước">
</figure>

## Bài T1/298

*Chứng minh rằng số các chữ số viết trong hệ thập phân của hai số $2002^{2001}$ và $2002^{2001} + 2^{2001}$ là bằng nhau.*

**Lời giải.** Giả sử số $2002^{2001}$ có $m$ chữ số thì $1000^{2001} < 2002^{2001} < 10^m$ (1) $\implies m > 6003$. Ta sẽ chứng minh bằng phản chứng: Giả sử số $2002^{2001} + 2^{2001}$ có nhiều hơn $m$ chữ số, tức là ít nhất có $m + 1$ chữ số thì $2002^{2001} + 2^{2001} \ge 10^m$ (2). Từ (1), (2) có:
$$2002^{2001} < 10^m \le 2002^{2001} + 2^{2001} \implies 2^{2001} \cdot 1001^{2001} < 2^m \cdot 5^m \le 2^{2001}(1001^{2001} + 1)$$
$$\implies 1001^{2001} < 2^{m - 2001} \cdot 5^m \le 1001^{2001} + 1.$$
Vì $2^{m - 2001} \cdot 5^m$ là số nguyên nên chỉ có thể $2^{m - 2001} \cdot 5^m = 1001^{2001} + 1$. Điều này không xảy ra vì vế trái chia hết cho $5$ nhưng vế phải luôn có tận cùng là $2$. Vậy hai số $2002^{2001}$ và $2002^{2001} + 2^{2001}$ đều có đúng $m$ chữ số.

*Nhận xét.* Nhiều bạn đã mở rộng cho các số $2002^n$ và $2002^n + 8 \cdot 2^n$ ($n \in \mathbb{N}^*$) hoặc $a^n$ và $a^n \pm 2^n$ với $a = 10t + 2,\; t \ge 3$. *(Việt Hải).*

## Bài T2/298

*Tìm giá trị lớn nhất của biểu thức $x^2 + xy + y^2$, trong đó $x, y$ là các số thực thỏa mãn 2 điều kiện $|2x - y| \le 3$ và $|x - 3y| \le 1$.*

**Lời giải.** Từ các bất đẳng thức đã cho, bằng cách nhân lên theo hệ số 3 và 2, ta có các bất đẳng thức tương đương:
$$|6x - 3y| \le 9 \text{ và } |x - 3y| \le 1; \qquad (1)$$
$$|2x - y| \le 3 \text{ và } |2x - 6y| \le 2. \qquad (2)$$
Sử dụng bất đẳng thức $|A + B| \le |A| + |B|$ từ (1) và (2) ta thu được:
$$|5x| = |(6x - 3y) + (3y - x)| \le |6x - 3y| + |x - 3y| \le 9 + 1 = 10 \implies |x| \le 2,$$
$$|5y| = |(2x - y) + (6y - 2x)| \le |2x - y| + |2x - 6y| \le 3 + 2 = 5 \implies |y| \le 1.$$
Như vậy, $x^2 + xy + y^2 \le x^2 + |xy| + y^2 \le 4 + 2 + 1 = 7$, với đẳng thức xảy ra chỉ khi $|x| = 2$ và $|y| = 1$ trong đó $x, y$ cùng dấu, hay $(x, y) \in \{(2, 1),\; (-2, -1)\}$, lúc đó $x^2 + xy + y^2 = 7$. *(Vũ Đình Hòa).*

## Bài T3/298

*Chứng minh rằng nếu phương trình $ax^4 + bx^3 + cx^2 - 2bx + 4a = 0$ ($a \ne 0$) (*) có 2 nghiệm $x_1, x_2$ thỏa mãn $x_1 \cdot x_2 = 1$ thì $5a^2 = 2b^2 + ac$.*

**Lời giải.** Nếu phương trình ở đề bài có 2 nghiệm $x_1, x_2$ thỏa mãn $x_1 x_2 = 1$ thì đa thức bậc 4 ở vế trái phân tích được thành:
$$ax^4 + bx^3 + cx^2 - 2bx + 4a = (x - x_1)(x - x_2)(ax^2 + mx + n) = (x^2 - px + 1)(ax^2 + mx + n)$$
$$= ax^4 + (m - ap)x^3 + (a - mp + n)x^2 + (m - pn)x + n, \quad \text{trong đó } p = x_1 + x_2.$$
Đồng nhất hệ số ta có: $n = 4a$ (1); $m - pn = -2b$ (2); $a - mp + n = c$ (3); $m - ap = b$ (4).
Thay (1) vào (2), (3) được: $m - 4ap = -2b$ (5); $5a - mp = c$ (6).
Từ (4), (5) có $b = ap$ (7) và $m = 2b$ (8). Từ (6), (7), (8) có $5a^2 = map + ac = 2b^2 + ac$.

*Nhận xét.* Bạn Trần Vĩnh Trung (9/2, THCS Võ Văn Ký, Nha Trang) giải gọn bằng cách thay $x_1$ và $x_2 = 1/x_1$ vào (*) rồi trừ hai đẳng thức dẫn đến $(x_1 + 1)(x_1 - 1)(ax_1^2 - bx_1 + a) = 0$ và xét 3 trường hợp $x_1 = -1,\; x_1 = 1,\; |x_1| \ne 1$. *(Hoàng Nguyễn).*

## Bài T4/298

*Gọi $P$ là trung điểm cạnh $BC$ của tam giác $ABC$ và $BE, CF$ là hai đường cao. Đường thẳng qua $A$, vuông góc với $PF$, cắt đường thẳng $CF$ tại $M$. Đường thẳng qua $A$, vuông góc với $PE$, cắt đường thẳng $BE$ tại $N$. Gọi $K$ và $G$ lần lượt là trung điểm của $BM$ và $CN$. Gọi $H$ là giao điểm của đường thẳng $KF$ và $GE$. Chứng minh rằng $AH$ vuông góc với $EF$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/302/figures/hinh-t4-298.svg' | relative_url }}" alt="Hình vẽ bài T4/298">
  <figcaption>Hình vẽ bài T4/298</figcaption>
</figure>

**Lời giải.** Xét $\triangle ABC$ nhọn. Gọi $I$ là trực tâm của $\triangle ABC$, $D$ là giao điểm của $AI$ và $BC$. Ta có $\widehat{A_1} = \widehat{C_1}$ (góc có cạnh tương ứng vuông góc). Mặt khác tam giác vuông $BFC$ có $BP = PC$ nên $\widehat{C_1} = \widehat{F_1}$. Mà $\widehat{F_1} = \widehat{F_2}$. Lại có $\widehat{F_2} = \widehat{A_2}$ (góc có cạnh tương ứng vuông góc). Do đó $\widehat{A_1} = \widehat{A_2}$. Cùng với $CF \perp AB$ suy ra $\triangle AMI$ cân. Do đó $MF = FI$ tức là $KF$ là đường trung bình của $\triangle MBI$. Suy ra $KH \parallel BE$ và suy tiếp ra $KH \perp AE$.

Tương tự $EH \perp AF$. Nghĩa là $H$ là trực tâm $\triangle FAE$. Vậy $AH \perp EF$. Trường hợp $\triangle ABC$ tù bài toán vẫn đúng. *(Vũ Kim Thủy).*

## Bài T5/298

*Cho hình vuông $ABCD$. Lấy điểm $E$ trên cạnh $AB$ và điểm $F$ trên cạnh $CD$ sao cho $AE = CF$. Các đường thẳng $BF$ và $CE$ cắt đường thẳng $AD$ lần lượt tại $N$ và $M$. Tìm quỹ tích giao điểm $P$ của các đường thẳng $BM$ và $CN$ khi $E, F$ di chuyển trên các cạnh $AB$ và $CD$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/302/figures/hinh-t5-298.svg' | relative_url }}" alt="Hình vẽ bài T5/298">
  <figcaption>Hình vẽ bài T5/298</figcaption>
</figure>

**Lời giải.**

*Phần thuận:* Áp dụng định lí Ta-lét ta được $\dfrac{CF}{FD} = \dfrac{CB}{ND}$ (1) và $\dfrac{AE}{EB} = \dfrac{AM}{BC}$ (2). Vì $AE = CF$ nên $\dfrac{CF}{FD} = \dfrac{AE}{EB}$ (3). Từ (1), (2), (3) và $ABCD$ là hình vuông suy ra $\dfrac{CD}{ND} = \dfrac{AM}{AB}$, vậy hai tam giác vuông $NCD$ và $BMA$ đồng dạng. Từ đó $\widehat{MBA} = \widehat{CND} \implies \widehat{PNM} + \widehat{PMN} = \widehat{MBA} + \widehat{PMN} = 90^\circ$ hay $\widehat{BPC} = 90^\circ$. Do đó $P$ thuộc nửa đường tròn đường kính $BC$, nằm ngoài hình vuông $ABCD$ trừ đi hai điểm $B$ và $C$.

*Phần đảo:* Lấy điểm $P$ bất kì trên nửa đường tròn đường kính $BC$ nằm ngoài hình vuông $ABCD$ ($P \ne B,\; P \ne C$). Gọi $M, N$ lần lượt là giao điểm của $PB, PC$ với $AD$, $E$ là giao điểm của $MC$ với $AB$, $F$ là giao điểm của $NB$ với $CD$. Do $\widehat{MPN} = 90^\circ$ nên $\widehat{PMN} + \widehat{PNM} = 90^\circ$, $\widehat{PMN} + \widehat{MBA} = 90^\circ \implies \widehat{MBA} = \widehat{PNM} \implies \triangle CDN \sim \triangle MAB$ (g-g). Suy ra $\dfrac{AM}{AB} = \dfrac{CD}{ND} \implies \dfrac{AM}{BC} = \dfrac{CB}{ND} \implies \dfrac{AE}{BE} = \dfrac{CF}{DF} \implies \dfrac{AE}{AB} = \dfrac{CF}{CD} \implies AE = CF$ (đpcm).

*Kết luận:* Quỹ tích điểm $P$ là nửa đường tròn đường kính $BC$, nằm ngoài hình vuông $ABCD$, bỏ đi hai điểm $B, C$. *(Hồ Quang Vinh).*

## Bài T6/298

*Tìm số dư của phép chia $\displaystyle\prod_{i=1}^{2003} (1 + i^2)$ cho $2003$.*

**Lời giải** *(của bạn Hoàng Thị Tuyết Mai, 10NK Trần Phú, Hải Phòng).*
Nhận thấy $2003$ là một số nguyên tố. Ta giải bài toán tổng quát: tìm số dư của $\prod_{i=1}^{p} (1 + i^2)$ khi chia cho số nguyên tố lẻ $p$.

Vì $i^2 \equiv (p - i)^2 \pmod{p}$ nên nếu đặt $S = \prod_{i=1}^{p} (1 + i^2)$ và $T = \prod_{i=1}^{\frac{p-1}{2}} (1 + i^2)$ thì $S \equiv \prod_{i=1}^{p-1} (1 + i^2) \equiv T^2 \pmod{p}$.

Xét đa thức $P(x) = \prod_{i=1}^{\frac{p-1}{2}} (x - i^2) - \left(x^{\frac{p-1}{2}} - 1\right)$. Ta có $\deg P < \dfrac{p - 1}{2}$ và $P(i^2) \equiv 0 \pmod{p}$ với $i = 1, 2, \dots, \dfrac{p - 1}{2}$. Dễ thấy $i^2 \not\equiv j^2 \pmod{p}$ với $1 \le i < j \le \dfrac{p - 1}{2}$. Theo định lí La-grăng thì $P(x) \equiv 0 \pmod{p}$ với mọi $x \in \mathbb{Z}$. Nói riêng:
$$P(-1) \equiv 0 \pmod{p} \iff T \equiv -\left[(-1)^{\frac{p - 1}{2}} - 1\right] \pmod{p}.$$
Vậy:
$$S \equiv \left[(-1)^{\frac{p - 1}{2}} - 1\right]^2 \equiv \begin{cases} 0 \pmod{p} & \text{nếu } p = 4k + 1 \\ 4 \pmod{p} & \text{nếu } p = 4k + 3. \end{cases}$$
Với $p = 2003 = 4 \cdot 500 + 3 \implies S \equiv 4 \pmod{2003}$. *(Đặng Hùng Thắng).*

## Bài T7/298

*Giải phương trình $3^x = 1 + x + \log_3(1 + 2x)$.*

**Lời giải.** Điều kiện: $1 + 2x > 0 \iff x > -\dfrac{1}{2}$. Cộng hai vế của phương trình với $x$ thì phương trình trên có dạng $\varphi(3^x) = \varphi(1 + 2x)$, trong đó $\varphi(t) = t + \log_3 t$. Chú ý $\varphi(t)$ với $t > 0$ là hàm số đồng biến, nên điều trên xảy ra khi và chỉ khi $3^x = 1 + 2x$.

Xét hàm số $f(x) = 3^x - 1 - 2x$ với $x > -\dfrac{1}{2}$. Ta có $f'(x) = 3^x \ln 3 - 2$ là hàm số đồng biến. Do đó, theo định lí Rôn, phương trình $f(x) = 0$ có không quá hai nghiệm. Rõ ràng $f(0) = f(1) = 0$. Vậy phương trình đã cho chỉ có hai nghiệm $x = 0$ và $x = 1$. *(Nguyễn Minh Đức).*

## Bài T8/298

*Dãy số $(x_n)$ ($n = 0, 1, 2, \dots$) được xác định bởi $x_0 = 1,\; x_1 = \dfrac{1}{2}$,*
$$x_{n+2} = \frac{x_{n+1} \cdot x_n}{2002 x_{n+1} + 2001 x_n + 2000 x_{n+1} x_n} \quad \text{với mọi } n = 0, 1, 2, \dots$$
*Hãy tìm công thức tổng quát của $x_n$ theo $n$.*

**Lời giải** *(của bạn Hà Hữu Cao Trình, 11 Toán, THPT chuyên Hoàng Văn Thụ, Hòa Bình).*
Từ giả thiết suy ra $x_n \ne 0$ với mọi $n$ và $\dfrac{1}{x_{n+2}} = \dfrac{2001}{x_{n+1}} + \dfrac{2002}{x_n} + 2000$.
Đặt $y_n = \dfrac{1}{x_n} + \dfrac{1000}{2001}$ ta có $y_0 = \dfrac{3001}{2001},\; y_1 = \dfrac{5002}{2001}$ và $y_{n+2} = 2001 y_{n+1} + 2002 y_n$.
Suy ra $y_{n+2} + y_{n+1} = 2002(y_{n+1} + y_n) = \dots = 2002^{n+1}(y_1 + y_0) = \dfrac{8003}{2001} \cdot 2002^{n+1}$.
Đặt $a = y_1 + y_0 = \dfrac{8003}{2001}$ và $b = 2002$, ta có:
$$y_n = a b^{n-1} - y_{n-1} = \frac{a\left(b^n - (-1)^n\right)}{b + 1} + (-1)^n y_0 = \frac{3000}{2003}(-1)^n + \frac{8003}{2001 \cdot 2003} \cdot 2002^n.$$
Từ đó công thức tổng quát của $x_n$ là:
$$x_n = \frac{2001 \cdot 2003}{2002^n \cdot 8003 + (-1)^n \cdot 3000 \cdot 2001 - 1000 \cdot 2003}.$$
*(Nguyễn Văn Mậu).*

## Bài T9/298

*Gọi $AH$ và $r$ lần lượt là đường cao và bán kính đường tròn nội tiếp của tam giác $ABC$. Gọi $p_1$ là nửa chu vi $\triangle ABH$ và $r_1$ là bán kính đường tròn nội tiếp của nó. Gọi $p_2$ là nửa chu vi $\triangle ACH$ và $r_2$ là bán kính đường tròn nội tiếp của nó. Chứng minh rằng tam giác $ABC$ vuông tại $A$ khi và chỉ khi $r = \dfrac{p_1 r_1 + p_2 r_2}{\sqrt{p_1^2 + p_2^2}}$ và các góc $B, C$ không tù.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/302/figures/hinh-t9-298.svg' | relative_url }}" alt="Hình vẽ bài T9/298">
  <figcaption>Hình vẽ bài T9/298</figcaption>
</figure>

**Lời giải.** Khi góc $A$ vuông thì $H$ thuộc đoạn $BC$. Để chứng minh chiều ngược lại ta cần điều kiện $\max\{B, C\} \le 90^\circ$ để $H$ thuộc đoạn $BC$. Đặt $h = AH$, $p$ là nửa chu vi $\triangle ABC$, $S, S_1, S_2$ là diện tích $\triangle ABC, \triangle ABH, \triangle ACH$. Lúc đó:
$$r = \frac{p_1 r_1 + p_2 r_2}{\sqrt{p_1^2 + p_2^2}} \iff \frac{S}{p} = \frac{S_1 + S_2}{\sqrt{p_1^2 + p_2^2}} \iff p^2 = p_1^2 + p_2^2. \qquad (*)$$
Dễ thấy $p = \dfrac{h}{2}\left(\cot B + \dfrac{1}{\sin B} + \cot C + \dfrac{1}{\sin C}\right)$, $p_1 = \dfrac{h}{2}\left(\cot B + \dfrac{1}{\sin B} + 1\right)$, $p_2 = \dfrac{h}{2}\left(\cot C + \dfrac{1}{\sin C} + 1\right)$. Do $\cot B + \dfrac{1}{\sin B} = \cot\dfrac{B}{2}$, ta có:
$$(*) \iff \left(\cot\frac{B}{2} + \cot\frac{C}{2}\right)^2 = \left(\cot\frac{B}{2} + 1\right)^2 + \left(\cot\frac{C}{2} + 1\right)^2$$
$$\iff \cot\frac{B}{2}\cot\frac{C}{2} = \cot\frac{B}{2} + \cot\frac{C}{2} + 1 \iff \tan\frac{B}{2} + \tan\frac{C}{2} + \tan\frac{B}{2}\tan\frac{C}{2} = 1$$
$$\iff \tan\left(\frac{B + C}{2}\right) = 1 \iff \widehat{A} = 90^\circ \text{ (đpcm)}.$$
*(Nguyễn Minh Hà).*

## Bài T10/298

*Cho tứ diện gần đều $ABCD$ ($AB = CD,\; AC = BD,\; AD = BC$). Gọi $R$ và $r$ lần lượt là bán kính các mặt cầu ngoại tiếp và nội tiếp của tứ diện $ABCD$. Gọi $R_0$ và $r_0$ lần lượt là bán kính các đường tròn ngoại tiếp và nội tiếp của tam giác $ABC$. Chứng minh rằng:*
$$\frac{R_0 + r_0}{\sqrt{R^2 - 3r^2}} \le \sqrt{3}.$$
*Đẳng thức xảy ra khi nào?*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/302/figures/hinh-t10-298.svg' | relative_url }}" alt="Hình vẽ bài T10/298">
  <figcaption>Hình vẽ bài T10/298</figcaption>
</figure>

**Lời giải** *(Nguyễn Lâm Tuyền, 12 Toán, THPT chuyên Hoàng Văn Thụ, Hòa Bình).*
Gọi $O$ là tâm mặt cầu ngoại tiếp tứ diện $ABCD$. Vì $ABCD$ là tứ diện gần đều nên $O$ trùng với trọng tâm $G$ và tâm $I$ mặt cầu nội tiếp của tứ diện, do đó $O \in DD'$ và $\dfrac{DO}{DD'} = \dfrac{3}{4}$, hay $OD' = \dfrac{1}{3}OD = \dfrac{1}{3}R$ ($D'$ là trọng tâm $\triangle ABC$). Gọi $O'$ là hình chiếu vuông góc của $O$ trên $(ABC)$ thì $O'$ là tâm đường tròn ngoại tiếp $\triangle ABC$, nên $O'A = O'B = O'C = R_0$ và $OO' = r$.

Ta có $OD' \ge OO' = r \implies R \ge 3r$ (1) và $OA^2 = OO'^2 + O'A^2 \implies R_0^2 = R^2 - r^2$ (2). Từ (1) ta được $4R^2 - 12r^2 \ge 3R^2 - 3r^2$, kết hợp với (2) suy ra:
$$2\sqrt{R^2 - 3r^2} \ge \sqrt{3(R^2 - r^2)} = R_0\sqrt{3}. \qquad (3)$$
Mặt khác, trong mọi tam giác $ABC$ ta có $R_0 \ge 2r_0 \implies r_0 \le \dfrac{R_0}{2}$ (4). Từ (3) và (4) suy ra:
$$\frac{R_0 + r_0}{\sqrt{R^2 - 3r^2}} \le \frac{3R_0}{2\sqrt{R^2 - 3r^2}} \le \sqrt{3} \text{ (đpcm)}.$$
Đẳng thức xảy ra khi và chỉ khi $ABCD$ là một tứ diện đều. *(Nguyễn Đăng Phất).*

## Bài L1/298

*Một quả cầu khối lượng $m = 1{,}2\text{ kg}$ nối bằng 2 sợi dây không khối lượng vào một thanh thẳng đứng đang quay với vận tốc góc $\omega$. Hai dây buộc vật bị căng và tạo thành một tam giác cân $ABC$ với $AB = AC = l = 1{,}5\text{ m},\; BC = 1{,}8\text{ m}$. Lực căng của dây $AB$ là $T_1 = 35\text{ N}$. Cho $g = 10\text{ m/s}^2$. Hãy xác định: a) Lực căng $T_2$ của dây $AC$; b) Vận tốc góc $\omega$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/302/figures/hinh-l1-298-he.svg' | relative_url }}" alt="Hình vẽ hệ con lắc bài L1/298">
  <figcaption>Sơ đồ hệ bài L1/298</figcaption>
</figure>

**Lời giải.** a) Vật $m$ chịu tác dụng của 3 lực: trọng lực $\vec{P} = m\vec{g}$, lực căng $\vec{T}_1$ của dây $AB$ và lực căng $\vec{T}_2$ của dây $AC$. Lực tổng hợp $\vec{F} = \vec{P} + \vec{T}_1 + \vec{T}_2$ đóng vai trò lực hướng tâm $F = m\omega^2 R$ (1).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/302/figures/hinh-l1-298-luc.svg' | relative_url }}" alt="Đa giác lực bài L1/298">
  <figcaption>Đa giác lực bài L1/298</figcaption>
</figure>

Chiếu lên các trục $Ox$ (theo $AH$) và $Oy$ ta có $F = T_1\cos\alpha + T_2\cos\alpha$ (2) và $T_1\sin\alpha = P + T_2\sin\alpha$ (3), với $\sin\alpha = \dfrac{BH}{BA} = \dfrac{0{,}9}{1{,}5} = 0{,}6$ và $\cos\alpha = 0{,}8$. Từ (2) và (3) tìm được $T_2 = 15\text{ N}$; $F = 40\text{ N}$.

b) $R = AH = \sqrt{1{,}5^2 - 0{,}9^2} = 1{,}2\text{ m}$. Từ (1) tìm được $\omega = \sqrt{\dfrac{F}{mR}} \approx 5{,}3\text{ (rad/s)}$. *(Mai Anh).*

## Bài L2/298

*Ba quả cầu nhỏ giống hệt nhau (mỗi quả có khối lượng $m$, điện tích $q$) nằm yên ở các đỉnh của tam giác $ABC$ vuông tại $A$ nhờ các sợi dây nối không giãn, không dẫn điện, khối lượng không đáng kể và chiều dài các sợi dây bằng độ dài các cạnh tương ứng của tam giác. Hệ thống đặt trên mặt phẳng ngang, nhẵn và cách điện. Gọi $\widehat{ABC} = \alpha,\; BC = l$. Hãy xác định gia tốc của các quả cầu ngay sau khi dây $BC$ bị đứt đột ngột.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/302/figures/hinh-l2-298.svg' | relative_url }}" alt="Hệ tọa độ và các lực bài L2/298">
  <figcaption>Hệ tọa độ và các vectơ gia tốc bài L2/298</figcaption>
</figure>

**Lời giải.** Chọn hệ trục $xOy$ như hình vẽ. Kí hiệu $\vec{F}_1, \vec{F}_2$ là các lực tương tác giữa quả cầu $B$ với các quả cầu $C$ và $A$. Xét hệ gồm 2 quả cầu $A$ và $C$, ngoại lực tác dụng lên hệ theo phương $Ox$ là $F_1\sin\alpha$, do đó:
$$F_1\sin\alpha = 2m a_x \implies a_{Ax} = a_{Cx} = a_x = \frac{F_1}{2m}\sin\alpha = \frac{kq^2}{2ml^2}\sin\alpha.$$
Tương tự xét hệ gồm 2 quả cầu $A$ và $B$, theo phương $Oy$ ta có:
$$a_{Ay} = a_{By} = \frac{F_1}{2m}\cos\alpha = \frac{kq^2}{2ml^2}\cos\alpha.$$
Độ lớn gia tốc của quả cầu $A$ là $a_A = \sqrt{a_{Ax}^2 + a_{Ay}^2} = \dfrac{kq^2}{2ml^2}$, vectơ $\vec{a}_A$ hợp với $Ox$ góc $\beta$ xác định bởi $\tan\beta = \dfrac{a_{Ay}}{a_{Ax}} = \cot\alpha$.

Xét quả cầu $B$ theo phương $Ox$ và quả cầu $C$ theo phương $Oy$ ta có $a_{Bx} = -\dfrac{kq^2}{ml^2}\sin\alpha$ và $a_{Cy} = -\dfrac{kq^2}{ml^2}\cos\alpha$. Suy ra:
$$a_B = \sqrt{a_{Bx}^2 + a_{By}^2} = \frac{kq^2}{2ml^2}\sqrt{1 + 3\sin^2\alpha}, \qquad a_C = \sqrt{a_{Cx}^2 + a_{Cy}^2} = \frac{kq^2}{2ml^2}\sqrt{1 + 3\cos^2\alpha}.$$
Các vectơ $\vec{a}_B, \vec{a}_C$ hợp với trục $Ox$ các góc $\gamma$ và $\delta$ tương ứng mà $\tan\gamma = \dfrac{1}{2}\cot\alpha$ và $\tan\delta = 2\cot\alpha$. *(Mai Anh).*
