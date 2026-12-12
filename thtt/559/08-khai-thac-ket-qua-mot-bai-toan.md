---
layout: thtt_article
title: "Khai thác kết quả một bài toán"
slug: "08-khai-thac-ket-qua-mot-bai-toan"
section: "Bạn đọc tìm tòi"
author: "Đậu Anh Hùng (GV THPT chuyên Lê Quý Đôn, Quảng Trị)"
issue: 559
month: 1
year: 2024
magazine_pages: "36–39"
pages: "36–39"
lang: vi
permalink: /thtt/559/08-khai-thac-ket-qua-mot-bai-toan/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/559/photos/sec-ban-doc.webp' | relative_url }}" alt="Chuyên mục Bạn đọc tìm tòi">
</figure>

Trong quá trình tìm tòi, nghiên cứu tôi phát hiện một kết quả của một bài toán xuất hiện trong Tạp chí Pi rất thú vị và đã được ứng dụng để chứng minh một số bài toán. Xin giới thiệu cùng bạn đọc.

## Bài toán 1 (P628, số 7, 8, tháng 8/2022)

*Cho tam giác $ABC$. Đường tròn $(I)$ nội tiếp tam giác, tiếp xúc với $BC, CA, AB$ lần lượt tại $A_1, B_1, C_1$. Gọi $A_2, B_2, C_2$ lần lượt là các điểm đối xứng của $A_1$ qua $B_1C_1$, $B_1$ qua $C_1A_1$, $C_1$ qua $A_1B_1$; $A_3, B_3, C_3$ lần lượt là giao điểm của các cặp đường thẳng $AA_2$ với $BC$, $BB_2$ với $AC$, $CC_2$ với $AB$. Chứng minh rằng $A_3, B_3, C_3$ thẳng hàng.*

Lời giải của bài toán trên bạn đọc có thể tham khảo [1].

**Nhận xét 1.** Các điểm $A_3, B_3, C_3$ nằm trên đường thẳng $IO$, hay ta có $AA_2;\ IO;\ BC$ đồng quy. Trong bài viết kí hiệu $(XYZ)$ chỉ đường tròn đi qua các điểm $X, Y, Z$.

## Bài toán 2 (Iran MO 2019)

*Cho tam giác $ABC$ nội tiếp $(O)$, ngoại tiếp đường tròn $(I)$. $(I)$ tiếp xúc với $AB, AC$ lần lượt tại $F, E$. Tiếp tuyến tại $E$ của đường tròn $(IEC)$ cắt tiếp tuyến tại $F$ của đường tròn $(IFB)$ tại $P$. Chứng minh rằng $AP, OI, BC$ đồng quy.*

**Lời giải** *(Của tác giả bài viết)*.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/559/figures/fig-08-1.svg' | relative_url }}" alt="Hình vẽ giải Bài toán 2 (Iran MO 2019)">
</figure>

Gọi $D$ là điểm tiếp xúc của $(I)$ với cạnh $BC$; $K$ là giao điểm của $PF$ và $(I)$, $K \ne F$; $L$ là giao điểm của $PE$ và $(I)$, $L \ne E$; $D'$ là giao của $FL$ và $EK$.

Ta có: $\widehat{KFI} = \widehat{IFD} = \left(\dfrac{1}{2}\text{sđ}\ \wideparen{FI}\right)$ và $IF \perp AB$ nên $\widehat{AFK} = \widehat{DFB}$, suy ra:
$$\text{sđ}\ \wideparen{FK} = \text{sđ}\ \wideparen{FD}\ (\text{trên } (I)), \quad \text{suy ra } \widehat{D'EF} = \widehat{FED}.$$
Chứng minh tương tự ta có $\widehat{D'FE} = \widehat{EFD}$. Từ đây suy ra $D, D'$ đối xứng nhau qua $EF$.
Trên đường tròn $(I)$, áp dụng định lý Pascal cho bộ điểm $\begin{pmatrix} F & E & L \\ E & F & K \end{pmatrix}$ ta có $A, D', P$ thẳng hàng. Áp dụng kết quả bài toán 1 ta có điều phải chứng minh.

## Bài toán 3 (China National Olympiad 2017)

*Cho tam giác $ABC$ nội tiếp đường tròn $(O)$, ngoại tiếp đường tròn $(I)$. Đường tròn $(I)$ tiếp xúc với $BC$ tại $D$. Tiếp tuyến của $(O)$ tại $B$ và $C$ cắt nhau tại $L$. Gọi $X$ là giao điểm của $AO$ và $BC$; $P, Q$ là các giao điểm của $IO$ và $(O)$; $Y$ là hình chiếu của $A$ lên $BC$. Chứng minh rằng $P, Q, X, Y$ cùng thuộc một đường tròn khi và chỉ khi $A, D, L$ thẳng hàng.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/559/figures/fig-08-2.svg' | relative_url }}" alt="Hình vẽ giải Bài toán 3 (China National Olympiad 2017)">
</figure>

Giả sử $(I)$ tiếp xúc với $AC, AB$ tại $E, F$ tương ứng. Gọi $T, S$ lần lượt là giao điểm của $BC$ với phân giác trong, phân giác ngoài của $\widehat{BAC}$; $D'$ là điểm đối xứng của $D$ qua $EF$; $M$ là trung điểm của $ST$. Ta có $(ST; BC) = -1$ nên
$$MA^2 = MT^2 = \overline{MB} \cdot \overline{MC},$$
từ đây suy ra $MA$ là tiếp tuyến của $(O)$. Do đó $\triangle MAX$ vuông tại $A$, cũng vì vậy ta có:
$$MA^2 = \overline{MY} \cdot \overline{MX}.$$
Vậy $\overline{MB} \cdot \overline{MC} = \overline{MY} \cdot \overline{MX}$.

- Giả sử tứ giác $PQXY$ nội tiếp. Gọi $P'$ là giao điểm của $MQ$ và $(O)$ ($P' \ne Q$). Khi đó ta có $\overline{MQ} \cdot \overline{MP'} = \overline{MB} \cdot \overline{MC} = \overline{MX} \cdot \overline{MY}$. Điều này chứng tỏ $P' \in (PQXY)$ hay $P \equiv P'$. Theo kết quả bài toán 1 thì $D' \in MA$. Vì $DD' \parallel AT$ nên $\triangle MDD'$ cân tại $M$. Tức $M$ thuộc trung trực $DD'$. Nói cách khác $M$ thuộc $EF$. Suy ra $(MD; BC) = -1$. Do đó $A, D, L$ thuộc đường đối cực của $M$ đối với $(O)$, nghĩa là $A, D, L$ thẳng hàng.
- Nếu $A, D, L$ thẳng hàng thì $(M'D; BC) = -1$, với $M'$ là giao điểm của $EF$ và $BC$. Suy ra $DL$ là đường đối cực của $M'$ đối với $(O)$. Do đó $M'A$ là tiếp tuyến của $(O)$, từ đây ta có $M \equiv M'$. Kết quả này suy ra $D'$ thuộc $MA$. Theo kết quả bài toán 1 thì $M, P, Q$ thẳng hàng. Ta có $\overline{MP} \cdot \overline{MQ} = \overline{MB} \cdot \overline{MC} = \overline{MX} \cdot \overline{MY}$. Suy ra tứ giác $PQYX$ nội tiếp. Bài toán được chứng minh.

## Bài toán 4 (Taiwan TST 2020)

*Cho tam giác $ABC$ nội tiếp $(O)$, ngoại tiếp đường tròn $(I)$. Đường tròn $(I)$ tiếp xúc với $BC$ tại $D$. Gọi $S, T$ là điểm trên $(O)$ sao cho $AS, OI, BC$ đồng quy và $\widehat{ATI} = 90^\circ$; $H$ là trực tâm của tam giác $IBC$. Chứng minh rằng $D, T, S, H$ cùng thuộc một đường tròn.*

**Lời giải.** Trước hết ta có bổ đề sau:

**Bổ đề.** *Cho tam giác $ABC$ có đường tròn nội tiếp $(I)$ tiếp xúc với $BC, CA, AB$ lần lượt tại $D, E, F$. Gọi $N, P$ lần lượt là trung điểm của các cạnh $CA, AB$ và $L$ là giao điểm của $BI$ và $DE$. Khi đó $AL \perp BI$ và $P, N, L$ thẳng hàng.*

*Chứng minh bổ đề.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/559/figures/fig-08-3.svg' | relative_url }}" alt="Hình vẽ chứng minh bổ đề cho Bài toán 4">
</figure>

Gọi $S$ là giao điểm của $AL$ và $BC$. Ta chứng minh tứ giác $AILE$ nội tiếp. Thật vậy, ta có:
$$\widehat{BLD} = \widehat{EDC} - \widehat{LBC} = 90^\circ - \frac{\widehat{C} }{2} - \frac{\widehat{B} }{2} = \frac{\widehat{A} }{2} = \widehat{IAE}.$$
Suy ra tứ giác $AILE$ nội tiếp. Do đó $\widehat{ALI} = \widehat{AEI} = 90^\circ$.
Tam giác $ABS$ có $BL$ là phân giác cùng là đường cao nên nó là tam giác cân tại $B$. Suy ra $L$ là trung điểm $AS$. Điều này chứng tỏ $P, N, L$ thẳng hàng.

*Trở lại bài toán.* Gọi $P$ là giao điểm của $AS$ và $BC$; $D'$ là điểm đối xứng $D$ qua $EF$; $K$ là hình chiếu của $D$ trên $EF$; $X$ là giao điểm của $AI$ và $(O)$ ($X \ne A$).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/559/figures/fig-08-4.svg' | relative_url }}" alt="Hình vẽ giải Bài toán 4 (Taiwan TST 2020)">
</figure>

Ta có $\triangle TFB \sim \triangle TEC$ (g.g) nên $\dfrac{TB}{TC} = \dfrac{FB}{EC} = \dfrac{DB}{DC}$, suy ra $TD$ là phân giác $\widehat{BTC}$. Do đó $T, D, X$ thẳng hàng. Lại có:
$$\frac{KF}{KE} = \frac{\tan\widehat{KED} }{\tan\widehat{KFD} } = \frac{\tan\widehat{FIB} }{\tan\widehat{EIC} } = \frac{BF}{CE} = \frac{TF}{TE},$$
suy ra $TK$ là phân giác $\widehat{FTE}$. Do đó $T, K, I$ thẳng hàng. Gọi $Q, L, R$ lần lượt là giao điểm của $BI, CI, DI$ với $FE$. Theo bổ đề trên thì $CL \perp BL;\ BQ \perp CQ$. Do đó $BQ, CL$ là các đường cao của tam giác $HBC$. Suy ra:
$$-1 = (DR; IH) = K(DR; IH),$$
kết hợp với $KR \perp KD$ thì ta có $KD'$ là phân giác góc $\widehat{TKH}$. Do đó $\widehat{TKD} = \widehat{DKH}$.

Gọi $A' = OA \cap (O)\ (A \ne A')$, $Y = XO \cap (O)\ (X \ne Y)$. Ta có:
$$\widehat{KTD} = \widehat{AXY}\ (\text{do } \text{sđ}\ \wideparen{AY} = \text{sđ}\ \wideparen{A'X}) = \widehat{XAA'} = \widehat{KDH}\ (\text{do } DK \parallel XA;\ DH \parallel XY)$$
nên $\triangle TKD \sim \triangle DKH$, suy ra:
$$\frac{TK}{TD'} = \frac{TK}{TD} = \frac{KD}{KH} = \frac{KD'}{KH}.$$
Do đó $\triangle TKD' \sim \triangle D'KH$, điều này kéo theo $\widehat{D'TK} = \widehat{HD'K}$. Ta có:
$$\widehat{D'TD} = \widehat{D'TK} + \widehat{KTD} = \widehat{HD'K} + \widehat{HDK} = 180^\circ - \widehat{D'HD},$$
hay tứ giác $D'TDH$ nội tiếp. Theo bài toán 1 thì $D'$ thuộc $SA$. Từ đây suy ra $\widehat{TSD'} = \widehat{TSA} = \widehat{TXA} = \widehat{TDD'}$, dẫn đến tứ giác $TSDD'$ nội tiếp. Vậy tứ giác $HTSD$ nội tiếp.

**Nhận xét 2.** Từ quá trình chứng minh trên ta nhận thấy tâm của đường tròn ngoại tiếp $HTSD$ nằm trên $EF$.

## Bài toán 5

*Cho tam giác $ABC$ nội tiếp đường tròn $(O)$. Đường tròn $(I)$ nội tiếp tam giác, tiếp xúc với $BC, CA, AB$ lần lượt tại $D, E, F$. Gọi $D'$ là điểm đối xứng của $D$ qua đường thẳng $EF$; $A'$ là điểm đối xứng của $A$ qua $IO$; $P$ là giao điểm khác $A$ của $AD'$ và $(O)$. Chứng minh rằng $P, D, A'$ thẳng hàng.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/559/figures/fig-08-5.svg' | relative_url }}" alt="Hình vẽ giải Bài toán 5">
</figure>

Gọi $X, Y, Z, X'$ lần lượt là giao điểm của $AI, BI, CI, A'I$ với $(O)$ ($X \ne A,\ Y \ne B,\ Z \ne C,\ X' \ne A'$); $L$ là giao điểm của $AD'$ và $BC$. Theo kết quả bài toán 1 thì ta có $O, I, L$ thẳng hàng. Ta có:
$$(AA'; BC) = I(AA'; BC) = (XX'; YZ) = X(XX'; YZ).$$
Mặt khác nhận thấy $XX \perp ID;\ XX' \perp OI;\ XY \perp IC;\ XZ \perp IB$ (trong đó kí hiệu $XX$ là tiếp tuyến của $(O)$ tại $X$) nên:
$$X(XX'; YZ) = I(DL; CB) = P(DL; CB) = (A''A; CB) = (AA''; BC),$$
với $A''$ là giao điểm của $PD$ và $(O)$ ($A'' \ne P$). Từ đây suy ra $(AA'; BC) = (AA''; BC)$, do đó $P, D, A'$ thẳng hàng. Kết thúc chứng minh.

Cuối cùng là hai bài toán của tác giả xin gửi đến bạn đọc như bài tập để luyện tập.

## Bài tập tự luyện

**Bài toán 6.** Cho tam giác $ABC$ nội tiếp đường tròn $(O)$, ngoại tiếp đường tròn $(I)$, phân giác trong $AT$. Đường tròn $(I)$ tiếp xúc với $BC, CA, AB$ lần lượt tại $D, E, F$. Gọi $X$ là giao điểm của $AO$ và $BC$; $P, Q$ là các giao điểm của $IO$ và $(O)$; $Y$ là hình chiếu của $A$ trên $BC$. Chứng minh rằng $P, Q, X, Y$ cùng thuộc một đường tròn khi và chỉ khi $AFTE$ là hình thoi.

**Bài toán 7.** Cho tam giác $ABC\ (AB < AC)$ nhọn, nội tiếp đường tròn $(O)$, ngoại tiếp đường tròn $(I)$. Đường tròn $(I)$ tiếp xúc với $BC, CA, AB$ lần lượt tại $D, E, F$. Gọi $D'$ là điểm đối xứng của $D$ qua đường thẳng $EF$; $P$ là giao điểm khác $A$ của $AD'$ và $(O)$; $H$ là trực tâm của tam giác $IBC$; $T$ là điểm trên $(O)$ sao cho $\widehat{ATI} = 90^\circ$; $Q$ là giao điểm của $AI$ và $(O)\ (Q \ne A)$. Đường thẳng $TH$ cắt lại $(O)$ tại $M$. Chứng minh rằng $PQMT$ là tứ giác điều hòa (tứ giác nội tiếp có tích các cặp cạnh đối bằng nhau).

## Tài liệu tham khảo

1. Tạp chí Pi, tập 6, số 7, 8 tháng 8, số 11 tháng 11, năm 2022.
2. Art of Problem Solving — `https://www.artofproblemsolving.com`.
