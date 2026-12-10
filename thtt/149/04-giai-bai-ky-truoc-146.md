---
layout: thtt_article
title: "Giải các bài toán số 146 (Bài 1/146 – Bài 10/146)"
slug: "04-giai-bai-ky-truoc-146"
section: "Giải bài kỳ trước"
issue: 149
month: "5–6"
year: 1986
magazine_pages: "7–11"
lang: vi
permalink: /thtt/149/04-giai-bai-ky-truoc-146/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/149/photos/giai-bai-ky-truoc.webp' | relative_url }}" alt="Minh họa tiêu đề chuyên mục Giải bài kỳ trước">
  <figcaption>Tiêu đề chuyên mục Giải bài kỳ trước (THTT Số 149, tr. 7)</figcaption>
</figure>

## Bài 1/146

*Cho $n, p, k$ là ba số tự nhiên bất kỳ. Chứng minh rằng các số $n^{p+4k}$ và $n^p$ có chữ số hàng đơn vị giống nhau.*

**Lời giải** *(của Trần Văn Thắng, lớp 11T, trường PTTH Lam Sơn, Thanh Hóa).*

Đặt $A = n^{p+4k} - n^p$, ta sẽ chứng minh $A \;\vdots\; 10$. Thật vậy:

$$A = n^p(n^{4k} - 1) = n^p(n^4 - 1)\big((n^4)^{k-1} + \dots + 1\big).$$

Ta chỉ cần chứng minh $B = n^p(n^4 - 1) \;\vdots\; 10$. Ta thấy ngay:

$$n(n^4 - 1) = n(n - 1)(n + 1)(n^2 + 1) \;\vdots\; 2. \tag{1}$$

Nếu $n \;\vdots\; 5$ thì ta có ngay $B \;\vdots\; 10 \Rightarrow A \;\vdots\; 10$.

Nếu $n = 5m + r$ với $r = \pm 1, \pm 2$, khi đó:
- với $r = \pm 1$ thì $(n - 1)(n + 1) \;\vdots\; 5$;
- với $r = \pm 2$ thì $(n^2 + 1) \;\vdots\; 5$.

Vậy trong mọi trường hợp ta đều có

$$n(n^4 - 1) \;\vdots\; 5. \tag{2}$$

Từ (1) và (2) cho ta thấy $B \;\vdots\; 10$. Từ đó $A \;\vdots\; 10$ (đpcm).

*Nhận xét:*
1. Một số bạn sử dụng định lý Fecma cũng cho lời giải tốt.
2. Nếu các bạn tinh ý thì thấy ngay rằng thực ra ta chỉ cần chứng minh $(n^{p+4} - n^p) \;\vdots\; 10$ là đủ.

*L.T.H*

## Bài 2/146

*Tìm nghiệm nguyên dương của phương trình*

$$x^y + x^{y+1} + x^{y+2} + x^{y+3} + x^{y+4} = 1984 \tag{*}$$

**Lời giải** *(của nhiều bạn).*

$$(*) \iff x^y(1 + x + x^2 + x^3 + x^4) = 2^6 \cdot 31.$$

Từ đó $x > 1$ và $1 + x + x^2 + x^3 + x^4$ là ước số lẻ, lớn hơn $1$ của $2^6 \cdot 31$ ($x$ dù chẵn hay lẻ thì $1 + x + x^2 + x^3 + x^4$ cũng lẻ).

Do đó:

$$(*) \iff \begin{cases} 1 + x + x^2 + x^3 + x^4 = 31 & (1) \\ x^y = 2^6 & (2) \end{cases}$$

Từ (1) $\iff x < 3$ mà $x > 1$. Vậy (1) chỉ có nghiệm $x = 2$, thay vào (2) $\Rightarrow y = 6$.

Vậy phương trình đã cho có duy nhất 1 nghiệm nguyên dương $x = 2, y = 6$.

*Nhận xét:* Các bạn gửi bài đến đều giải đúng bài này, song một số bạn trình bày chưa rõ ý hoặc thiếu chặt chẽ.

*Đ.B.K.*

## Bài 3/146

*Giải phương trình $\cos x - \cos 2x + \cos 3x = 1/2$.*

**Lời giải.**

*Nguyễn Thanh Hoàn 10 (chuyên lý Lê Quí Đôn, Nha Trang) và các bạn Lương Văn Sĩ 12 (Phú Khánh); Nguyễn Trần Chinh 11 (Đà Nẵng); Lê Đình Thông 10 (Huế); Trịnh Đào Cung 11 (Gia Lai – Công Tum); Nguyễn Hoàng Nhân 10, Nguyễn Huy Toàn 11, Đào Quang Huy 11, Trần Đức Dương 11 (Nghĩa Bình); Trần Lê Minh Triết 11 (Cửu Long); Phan Tử Lâm 10, Mai Phước Tuấn 10, Nguyễn Ngọc Võ Khoa 11, Ngô Đức Hải 11 (Quảng Nam Đà Nẵng); Nguyễn Việt Trung 11, Lê Hữu Hùng 11 (Thanh Hóa); Đoàn Anh Trung 11, Bùi Đức Thọ 11 (Nha Trang); Trần Trọng Hùng 10, Đỗ Chí Cương 10 (Đại học SPHN1), Lê Quang Vịnh 10 (Đại học THHN).*

Nhận xét rằng $\cos(x/2) \ne 0$. Nhân hai vế với $\cos(x/2)$, biến tích thành tổng và rút gọn ta được $\cos(7x/2) = 0$.

*Đỗ Ngọc Minh Châu 11 (Gia Lai – Kon Tum), Mai Văn Huỳnh 11 (Nghĩa Bình), Nguyễn Văn Thuận 12 (Cửu Long).*

Nhận xét rằng $\cos x + 1 \ne 0$. Nhân hai vế với $\cos x + 1$, qui về $\cos 4x + \cos 3x = 0$ hoặc $\cos 7x = -1$.

*Nguyễn Bình An 11 (Quảng Nam Đà Nẵng); Trương Văn Sơn (Thành phố HCM).*

Nhận xét rằng $\sin x \ne 0$. Nhân hai vế với $\sin x$, biến tích thành tổng và thu được $\sin 4x = \sin 3x$.

*N.Q.T*

## Bài 4/146

*Chứng minh rằng với $A, B, C$ là các góc của một tam giác, ta có:*

$$1 + \cos A \cdot \cos B \cdot \cos C \ge \sqrt{3} \cdot \sin A \cdot \sin B \cdot \sin C.$$

**Lời giải.**

Đặt $\operatorname{tg}(A/2) = m$, $\operatorname{tg}(B/2) = n$ và $\operatorname{tg}(C/2) = p$. Theo đẳng thức quen thuộc

$$\operatorname{tg}\frac{A}{2} \cdot \operatorname{tg}\frac{B}{2} + \operatorname{tg}\frac{B}{2} \cdot \operatorname{tg}\frac{C}{2} + \operatorname{tg}\frac{C}{2} \cdot \operatorname{tg}\frac{A}{2} = 1,$$

ta có:

$$mn + np + pm = 1. \tag{1}$$

Áp dụng bất đẳng thức Côsi, Bunhiacôpxki và theo (1) ta có:

$$m^2 n^2 + n^2 p^2 + p^2 m^2 \ge \frac{1}{3}(mn + np + pm)^2 = \frac{1}{3} \tag{2}$$

và

$$mnp \le \left[\frac{mn + np + pm}{3}\right]^{3/2} = \frac{1}{3\sqrt{3}}. \tag{3}$$

Từ (2) và (3) ta có $1 + m^2 n^2 + n^2 p^2 + p^2 m^2 \ge 4\sqrt{3}\, mnp$, từ đó có:

$$\begin{aligned}
&2(1 + m^2 n^2 + n^2 p^2 + p^2 m^2) \ge 8\sqrt{3}\, mnp \\
\iff\;& (1 + m^2)(1 + n^2)(1 + p^2) + (1 - m^2)(1 - n^2)(1 - p^2) \ge 8\sqrt{3}\, mnp \\
\iff\;& 1 + \frac{1 - m^2}{1 + m^2} \cdot \frac{1 - n^2}{1 + n^2} \cdot \frac{1 - p^2}{1 + p^2} \ge \sqrt{3} \cdot \frac{2m}{1 + m^2} \cdot \frac{2n}{1 + n^2} \cdot \frac{2p}{1 + p^2},
\end{aligned}$$

tức là:

$$1 + \frac{1 - \operatorname{tg}^2(A/2)}{1 + \operatorname{tg}^2(A/2)} \cdot \frac{1 - \operatorname{tg}^2(B/2)}{1 + \operatorname{tg}^2(B/2)} \cdot \frac{1 - \operatorname{tg}^2(C/2)}{1 + \operatorname{tg}^2(C/2)} \ge \sqrt{3} \cdot \frac{2\operatorname{tg}(A/2)}{1 + \operatorname{tg}^2(A/2)} \cdot \frac{2\operatorname{tg}(B/2)}{1 + \operatorname{tg}^2(B/2)} \cdot \frac{2\operatorname{tg}(C/2)}{1 + \operatorname{tg}^2(C/2)}.$$

Vậy $1 + \cos A \cdot \cos B \cdot \cos C \ge \sqrt{3} \cdot \sin A \cdot \sin B \cdot \sin C$.

Dấu bằng xảy ra khi $m = n = p$, tức là $A = B = C$.

*Nhận xét:* Bạn *Lê Đình Thông* (10CT, Quốc học Huế) giải bài này tương đối tốt.

*T.V.T*

## Bài 5/146

*Chứng minh rằng với mọi cặp đa thức $P(x)$ và $Q(x)$ với hệ số thực mà ít nhất một trong hai đa thức đó có bậc lớn hơn hoặc bằng $1$ thì tồn tại $x \in [0, 1]$ mà $P(\sin x) \ne Q(x)$.*

**Lời giải.**

Ta chứng minh bằng phản chứng. Giả sử với mọi $x \in [0, 1]$ ta có

$$P(\sin x) = Q(x). \tag{1}$$

- Nếu bậc của $P$ (ký hiệu là $\deg P$) bằng không thì $Q(x) \equiv C$ (hằng số) (trên $[0, 1]$ và do đó trên cả trục số). Điều này mâu thuẫn với giả thiết $\max(\deg P, \deg Q) \ge 1$.
- Vậy xét trường hợp $\deg P \ge 1$. Lấy đạo hàm hai vế của (1) cho tới cấp $2$ đối với $x \in [0, 1]$ ta được:

$$\begin{aligned}
\cos x \cdot P'(\sin x) &= Q'(x), \\
(1 - \sin^2 x) P''(\sin x) - \sin x \cdot P'(\sin x) &= Q''(x).
\end{aligned}$$

Đặt $P_1(x) = (1 - x^2) P''(x) - x P'(x)$ thì $\deg P_1 = \deg P$ và $P_1(\sin x) = Q''(x)$ $\forall x \in [0, 1]$.

Xác định theo công thức qui nạp

$$P_{k+1}(x) = (1 - x^2) P_k''(x) - x P_k'(x), \quad k \ge 1,$$

ta có $P_k(\sin x) = Q^{(2k)}(x)$ $\forall x \in [0, 1]$ và $\deg P_k = \deg P$.

Nếu $2k > \deg Q$ thì $Q^{(2k)}(x) \equiv 0 \Rightarrow P_k(\sin x) = 0$ $\forall x \in [0, 1] \iff P_k(t) = 0$ $\forall t \in [0, \sin 1] \Rightarrow P_k(x) \equiv 0$. Điều này mâu thuẫn với $\deg P_k = \deg P \ge 1$.

Vậy phải tồn tại $x \in [0, 1]$ mà $P(\sin x) \ne Q(x)$.

*Nhận xét:* Phần chứng minh cho trường hợp $\deg P \ge 1$ của bạn *Nguyễn Ngọc Võ Khoa* chưa được chặt chẽ.

*N.K.M.*

## Bài 6/146

*Ta chia hai đường tròn bằng nhau làm $n$ phần bằng nhau. Tại các điểm chia trên mỗi đường tròn ta gán các số tự nhiên từ $1$ đến $n$ một cách tùy ý. Hãy chứng minh rằng:*

*a) Nếu $n$ là một số chẵn thì ta có thể đặt hai đường tròn lên nhau sao cho có hai số $i \ne j$ của đường tròn thứ nhất trùng với hai số bằng chúng ở trên đường tròn thứ hai.*

*b) Nếu $n$ là số lẻ thì luôn có một cách gán các số lên đường tròn thứ hai sao cho mọi cách đặt đường tròn thứ nhất lên đường tròn thứ hai đều chỉ cho ta nhiều nhất là một cặp $2$ số bằng nhau trùng nhau.*

**Lời giải.**

a) $n = 2k$. Ta gán các số trên các đường tròn theo chiều kim đồng hồ, bắt đầu từ số nào đó. Ký hiệu $a_1, a_2, \dots, a_{2k}$ là các số gắn trên đường tròn thứ nhất; $b_1, b_2, \dots, b_{2k}$ là các số gắn trên đường tròn thứ hai. Ta hãy đặt hai đường tròn lên nhau sao cho $a_i$ trùng với $b_i$. Vì $a_1, a_2, \dots, a_{2k}$ và $b_1, b_2, \dots, b_{2k}$ là hai hoán vị khác nhau của $1, 2, \dots, 2k$ nên với mọi $i \le 2k$ luôn có $j_i \le 2k$ sao cho $a_i = b_{j_i}$.

Bây giờ ta giả sử rằng không tồn tại $i_1 \ne i_2$ sao cho $j_{i_1} - i_1 \equiv j_{i_2} - i_2 \pmod{2k}$. Khi đó vì các chỉ số $i_1, i_2, \dots, i_{2k}$ và $j_{i_1}, j_{i_2}, \dots, j_{i_{2k}}$ cũng là các hoán vị của $1, 2, \dots, 2k$ nên số dư $\pmod{2k}$ của các hiệu $j_{i_1} - i_1, j_{i_2} - i_2, \dots, j_{i_{2k}} - i_{2k}$ là một hoán vị của $0, 1, 2, \dots, 2k - 1$ và ta thấy:

$$\sum_{r=1}^{2k} (j_{i_r} - i_r) \equiv \sum_{s=0}^{2k-1} s \pmod{2k}$$

hay

$$\sum_{r=1}^{2k} j_{i_r} - \sum_{r=1}^{2k} i_r \equiv k(2k - 1) \pmod{2k}$$

$$0 \equiv k(2k - 1) \pmod{2k} \quad \text{(mâu thuẫn)}.$$

Vậy phải có $i_1 \ne i_2$ để $j_{i_1} - i_1 \equiv j_{i_2} - i_2 \pmod{2k}$. Ta quay đường tròn thứ hai quanh tâm cho $b_{j_{i_1}}$ tới trùng với $a_{i_1} = b_{j_{i_1}}$, lúc đó $b_{j_{i_2}}$ tới trùng với $a_{i_2} = b_{j_{i_2}}$ (đpcm).

b) $n = 2k + 1$. Giả sử cách gán số trên đường tròn thứ nhất là $a_1, a_2, \dots, a_n$. Trên đường tròn thứ hai ta gán $b_1 = a_1$ trùng với $a_1$ và $b_i = a_{n - i + 2}$ thì các số $b_i$, $i \ne 1$ trên đường tròn thứ hai đối xứng với các số $a_i$ bằng nó trên đường tròn thứ nhất qua đường thẳng đi qua tâm của 2 đường tròn và điểm $a_1 = b_1$. Như thế trừ $a_1$ ra, trên đường tròn thứ hai $2k$ số $a_2, a_3, \dots, a_{2k+1}$ đã được sắp xếp theo thứ tự ngược lại so với đường tròn thứ nhất. Bởi vậy khi ta quay đường tròn thứ hai sao cho có một cặp số bằng nhau thì các cặp số bằng nhau khác không thể trùng nhau được.

*N.K.M.*

## Bài 7/146

*Cho $\triangle ABC$ ($AB < AC$), trên $AB$ và $AC$ lấy $M, N$ sao cho $BM = MN = NC$; $O$ là giao điểm của $BN$ và $CM$. Từ $O$ kẻ một đường song song với đường phân giác góc $A$ cắt $AC$ tại $D$. Chứng minh rằng $CD = AB$.*

**Lời giải** *(của Lê Quang Vịnh, 10 CT, ĐHTH, Hà Nội).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/149/figures/fig-04-bai7.svg' | relative_url }}" alt="Hình vẽ Bài 7/146: Tam giác ABC với BM = MN = NC và hình bình hành AMEN">
  <figcaption>Hình vẽ Bài 7/146</figcaption>
</figure>

Từ $M$ và $N$ theo thứ tự, kẻ các đường song song với $AC$ và $AB$, chúng cắt nhau tại $E$ (xem hình vẽ), ta có:

$$\widehat{M_2} = \widehat{C_1} \quad \text{(2 góc so le)},$$

$$\widehat{M_1} = \widehat{C_1} \quad (MN = NC).$$

Vậy $MC$ là phân giác của $\widehat{NME}$. Một cách tương tự ta cũng có $NB$ là phân giác của góc $\widehat{MNE}$. Nghĩa là $OE$ cũng là phân giác của $\widehat{MEN}$. Nhưng $AMEN$ là hình bình hành ($AM \parallel NE, AN \parallel ME$) nên $OE$ song song với đường phân giác của góc $A$, và cắt $AC$ tại $D$. Từ đó ta có:

$$\widehat{DEN} = \widehat{A}/2 = \widehat{EDN} \quad \text{hay} \quad DN = NE = MA.$$

Từ đây và điều kiện $MB = NC$ ta suy ra điều phải chứng minh.

*Nhận xét:* Các bạn *Phan Long Ân*, *Nguyễn Thanh Hoàn* (10, Lê Quý Đôn, Nha Trang), *Trần Trọng Hùng* (10, ĐHSP Hà Nội 1) cũng có lời giải tốt.

*L.T.H*

## Bài 8/146

*Chứng minh: nếu tứ diện có các cặp cạnh đối diện vuông góc với nhau thì $6$ chân đường vuông góc chung của ba cặp đường thẳng chứa ba cặp cạnh đối diện của tứ diện, nằm trên cùng một mặt cầu có tâm là trọng tâm của tứ diện (trọng tâm của một tứ diện là giao điểm của các đường thẳng đi qua đỉnh và trọng tâm mặt đối diện).*

**Lời giải** *(Nguyễn Ngọc Võ Khoa, 11 T, Phan Châu Trinh, Đà Nẵng).*

Trước hết chú ý rằng trọng tâm của tứ diện là trung điểm của đoạn nối hai trung điểm hai cạnh đối diện. Ba đường nối ba cặp trung điểm của các cặp cạnh đối diện đồng qui tại trung điểm $O$ của mỗi đường.

Gọi $M, P$ lần lượt là trung điểm của $AB$ và $CD$, $I$ là trọng tâm $\triangle BCD$. Khi đó xét tam giác $BPM$ ta có:

$$\frac{IP}{IB} \cdot \frac{AB}{AM} \cdot \frac{OM}{OP} = \frac{1}{2} \cdot \frac{2}{1} \cdot \frac{1}{1} = 1.$$

Vậy theo định lý Mênêlaus $A, O, I$ thẳng hàng, tương tự đường nối $B, C, D$ với trọng tâm của mặt đối diện sẽ đi qua $O$. Vậy $O$ là trọng tâm của tứ diện.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/149/figures/fig-04-bai8-h1.svg' | relative_url }}" alt="Hình 1 Bài 8/146: Trọng tâm O của tứ diện ABCD là trung điểm của MP">
  <figcaption>Hình 1 (Bài 8/146)</figcaption>
</figure>

Hạ $MM' \perp CD$, $PP' \perp AB$. Do $CD \perp AB$ nên $CD \perp (ABM')$, do đó $CD \perp M'P'$; tương tự $AB \perp M'P'$. Ta có $M'P'$ là đường vuông góc chung của $AB$ và $CD$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/149/figures/fig-04-bai8-h2.svg' | relative_url }}" alt="Hình 2 Bài 8/146: Đường vuông góc chung M'P' của AB và CD cùng hình chữ nhật MNPQ">
  <figcaption>Hình 2 (Bài 8/146)</figcaption>
</figure>

Tam giác $M'MP$ vuông tại $M'$, vậy $OM' = \frac{1}{2} MP$. Tam giác $P'MP$ vuông tại $P'$, vậy $OP' = \frac{1}{2} MP$. Chú ý rằng nếu $N, Q$ là trung điểm của $AD$ và $BC$ thì $MNPQ$ là hình chữ nhật, vậy $MP = NQ$. Từ đó ta có ba đường nối trung điểm các cạnh đối diện có cùng độ dài. Do đó $6$ chân các đường vuông góc chung của các cạnh đối diện đều cách $O$ một độ dài như nhau là $\frac{1}{2} MP$.

*N.Q.T.*

## Bài 9/146

*Cho hình lập phương $ABCD.A_1B_1C_1D_1$ cạnh $a$. Gọi $E$ là điểm giữa của $B_1C_1$, $F$ chia đoạn $B_1D_1$ theo tỷ số $1/3$ kể từ $B_1$. Hãy tính khoảng cách giữa đường thẳng $AD_1$ và đường thẳng $EF$.*

**Lời giải.** Ta xét hai trường hợp:

**Khi $F$ chia trong đoạn $B_1D_1$:**

Có $EF \parallel OC_1$, từ đó gọi $M, N$ là các điểm giữa của $A_1B_1$ và $A_1D_1$, ta có $M, E, F$ thẳng hàng và $MN \perp EF$. Gọi $P$ là điểm giữa của $AD_1$, ta có $PN \parallel AA_1$ mà $AA_1 \perp (A_1B_1C_1)$ nên $PN \perp (A_1B_1C_1)$. Vậy theo định lý 3 đường vuông góc ta có $PM \perp EF$. Lại có $\triangle A_1D_1M = \triangle A_1AM$ (c.g.c) nên $\triangle MAD_1$ cân, từ đó $MP \perp AD_1$. Như vậy $MP$ là đường vuông góc chung của $EF$ và $AD_1$ và ta có:

$$PM = \sqrt{NP^2 + NM^2} = \sqrt{\frac{a^2}{4} + \frac{a^2}{2}} = \frac{a\sqrt{3}}{2}.$$

**Khi $F$ chia ngoài đoạn $B_1D_1$:**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/149/figures/fig-04-bai9.svg' | relative_url }}" alt="Hình vẽ Bài 9/146: Hình lập phương ABCD.A1B1C1D1 và điểm F chia ngoài đoạn B1D1">
  <figcaption>Hình vẽ Bài 9/146</figcaption>
</figure>

Từ $B_1F / FD_1 = 1/3$ ta có $B_1F / B_1D_1 = 1/2$. Gọi $Q$ là giao điểm của đường thẳng $B_1C_1$ và đường thẳng $D_1M$, ta có $QB_1 = A_1D_1 = a$. Vậy $EB_1 / B_1Q = B_1F / B_1D_1$ nên $EF \parallel D_1M$; từ đó $EF \parallel (AD_1M)$. Suy trực tiếp từ cách dựng đường vuông góc chung của hai đường thẳng chéo nhau, ta có khi $EF \parallel (AD_1M)$ thì khoảng cách giữa đường thẳng $EF$ và $AD_1$ bằng khoảng cách giữa $EF$ và mặt phẳng $(AD_1M)$. Như vậy để xác định khoảng cách giữa $AD_1$ và $EF$ ta tìm khoảng cách giữa $E$ và mặt phẳng $(AD_1M)$. Gọi $E_1$ là chân đường vuông góc hạ từ $E$ tới mặt phẳng $(AD_1M)$, ta có:

$$\frac{1}{3} EE_1 \cdot \operatorname{dt}(\triangle AD_1M) = V_{E.AD_1M}$$

từ đó $EE_1 = 3 V_{A.ED_1M} / \operatorname{dt}(\triangle AD_1M)$. Ta có thể tích

$$V_{A.ED_1M} = \frac{1}{3} AA_1 \cdot \operatorname{dt}(MD_1E) = \frac{1}{3} \cdot \frac{1}{2} ME \cdot D_1I = \frac{a^3}{8}$$

và

$$\operatorname{dt}(AMD_1) = \frac{1}{2} MP \cdot AD_1 = \frac{1}{2} \cdot \frac{a\sqrt{3}}{2} \cdot a\sqrt{2} = \frac{a^2\sqrt{6}}{4},$$

nên cuối cùng ta có $EE_1 = \dfrac{a\sqrt{6}}{4}$.

*Nhận xét:* Không có bạn nào giải trọn vẹn bài toán này. Có 17 bạn xác định sai đường vuông góc chung hoặc tính sai. Bạn *Nguyễn Bình An* (11CT, Phan Châu Trinh, Đà Nẵng), *Đặng Quốc Anh* (12T, PTTH Nguyễn Trung Trực, Kiên Giang) có lời giải tốt hơn cả.

*T.V.T*

## Bài 10/146

*Bốn xã ở bốn đỉnh của 1 hình vuông cạnh $10\text{ km}$. Người ta muốn xây dựng 1 hệ thống đường liên xã sao cho từ bất cứ một xã nào có thể đến bất cứ một xã nào khác.*

*a) Hỏi với vật liệu đủ xây dựng $28\text{ km}$ đường có thể đạt mục đích đã đề ra hay không.*

*b) Hỏi tổng độ dài các con đường ngắn nhất là bao nhiêu?*

**Lời giải.**

a) Có thể có một cách xây dựng như hình 1. Khi đó tổng độ dài con đường phải xây dựng là:

$$10\sqrt{3} + 10\text{ km}$$

và dễ thấy $10\sqrt{3} + 10 < 28$.

b) Ta chứng minh cách làm trên là cách tốt nhất.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/149/figures/fig-04-bai10-h1.svg' | relative_url }}" alt="Hình 1 Bài 10/146: Mạng đường liên xã ngắn nhất tạo góc 30 độ với các cạnh hình vuông">
  <figcaption>Hình 1 (Bài 10/146)</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/149/figures/fig-04-bai10-h2.svg' | relative_url }}" alt="Hình 2 Bài 10/146: Dạng tổng quát của mạng nối 4 đỉnh hình vuông qua hai điểm M, N">
  <figcaption>Hình 2 (Bài 10/146)</figcaption>
</figure>

Trước hết ta chứng minh là con đường ngắn nhất phải có dạng như hình 2 với $M, N$ là 2 điểm nào đó trong hình vuông. Thật vậy từ $A$ đến $D$ có 1 đường đi. Vì từ $B$ và $C$ có thể đến được $A$ nên phải có con đường nối từ $B$ và $C$ đến con đường nối $A$ với $D$. Gọi $M$ và $N$ là 2 điểm chạm đầu tiên của 2 con đường từ $B$ và từ $C$ với con đường nối $A$ với $D$. Muốn con đường là ngắn nhất thì các đoạn đường $AM, MN, ND, BM, CN$ phải thẳng và ta có hình 2.

Bây giờ ta chứng minh trong số các đường có dạng ở hình 2, đường ngắn nhất có tổng độ dài bằng $10\sqrt{3} + 10$.

Trước hết ta chứng minh bổ đề sau.

**Bổ đề:** Cho tam giác $ABC$ và một điểm $M$ bất kỳ. Dựng tam giác đều $BCD$ về phía ngoài $\triangle ABC$. Khi đó ta có $MA + MB + MC \ge AD$, và dấu bằng xảy ra khi và chỉ khi $M$ là giao của $AD$ với đường tròn ngoại tiếp tam giác $BCD$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/149/figures/fig-04-bai10-h3.svg' | relative_url }}" alt="Hình vẽ Bổ đề Bài 10/146: Phép quay 60 độ quanh B chứng minh MA + MB + MC >= AD">
  <figcaption>Hình vẽ Bổ đề (Bài 10/146)</figcaption>
</figure>

*Chứng minh:* Quay tam giác $ABC$ và điểm $M$ quanh $B$ góc $60^\circ$, khi đó $C$ trùng với $D$ còn $M$ trùng với $M'$. Dễ dàng chứng minh

$$MA + MB + MC = AM + MM' + M'D \ge AD$$

và dấu bằng xảy ra khi $M$ và $M' \in AD$ hay $M$ là giao của $AD$ với đường tròn ngoại tiếp $\triangle BCD$.

Ta tiếp tục chứng minh bài toán của chúng ta. Dựng về phía ngoài hình vuông $ABCD$ các tam giác đều $ABE$ và $CDF$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/149/figures/fig-04-bai10-h4.svg' | relative_url }}" alt="Hình vẽ chứng minh Bài 10/146: Dựng hai tam giác đều ABE và CDF về phía ngoài hình vuông ABCD">
  <figcaption>Hình vẽ chứng minh Bài 10/146</figcaption>
</figure>

Ứng dụng bổ đề vào $\triangle MCD$ và điểm $N$ ta có: $NM + NC + ND \ge MF$. Lại ứng dụng bổ đề vào $\triangle ABF$ và điểm $M$ ta có $MA + MB + MF \ge EF$.

Vậy:

$$MA + MB + MN + ND + NC \ge EF.$$

Mà dễ dàng tính được $EF = 10 + 10\sqrt{3}$ (đpcm).

*Nhận xét:* Bài này chỉ có bạn *Nguyễn Ngọc Võ Khoa* (11CT Phan Châu Trinh, Đà Nẵng) giải đúng. Các bạn *Phan Văn Hòa* (10 CT, ĐHSP 1 Hà Nội) và *Lê Đình Thông* (10CT, Quốc học Huế) lập luận chưa chặt chẽ. Còn các bạn khác đều giải sai vì thừa nhận 2 đường chéo của hình vuông là đường liên xã ngắn nhất.

*Đ.B.K*
