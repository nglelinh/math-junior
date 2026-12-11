---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 308)"
slug: "08-giai-bai-ky-truoc-308"
section: "Giải bài kì trước"
author: "Ban biên tập THTT"
issue: 312
month: "06"
year: 2003
magazine_pages: "14–22"
pages: "14–22"
lang: vi
permalink: /thtt/312/08-giai-bai-ky-truoc-308/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/312/photos/banner-giai-bai-ky-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kì trước">
</figure>

## Bài T1/308 (Lớp 6)

*Có $3$ cái chuông trong phòng thí nghiệm. Chuông thứ nhất cứ $8$ phút reo một lần. Chuông thứ hai cứ $12$ phút reo một lần. Chuông thứ ba cứ $16$ phút reo một lần. Cả ba cái cùng reo vào lúc $7$ giờ $30$ phút sáng.*
*a) Hỏi ba chuông lại cùng reo lần tiếp theo vào lúc nào?*
*b) Hỏi trong khoảng từ $7$ giờ $30$ phút đến $11$ giờ $30$ phút có bao nhiêu lần nghe thấy tiếng reo đồng thời của chỉ $2$ trong $3$ chuông.*

**Lời giải.**
a) Khoảng thời gian tính bằng phút để $3$ chuông cùng kêu lại là $\operatorname{BCNN}(8, 12, 16) = 2^4 \times 3 = 48$ phút. Lúc đó là $7$ giờ $30$ phút $+ 48$ phút $= 8$ giờ $18$ phút sáng.

b) Xét trong $48$ phút:
- Chuông 1 và chuông 2 cùng kêu sau $24$ phút và $48$ phút.
- Chuông 1 và chuông 3 cùng kêu sau $16$ phút, $32$ phút và $48$ phút.
- Chuông 2 và chuông 3 cùng kêu sau $48$ phút.

Loại thời điểm $48$ phút vì cả $3$ chuông cùng kêu. Vậy cứ mỗi $48$ phút có $3$ lần chỉ $2$ chuông cùng reo. Từ $7$ giờ $30$ đến $11$ giờ $30$ là $240 = 48 \times 5$ phút nên có $3 \times 5 = 15$ lần nghe thấy tiếng reo đồng thời của chỉ $2$ trong $3$ chuông.

*Nhận xét (Vũ Thanh Thành):* Nhiều bạn giải sai câu b). Bạn nhỏ tuổi nhất tham gia giải là Lê Tuấn Sĩ (lớp 5B, TH Tràng Sơn II, Đô Lương, Nghệ An).

## Bài T2/308 (Lớp 7)

*a) Trong hình vẽ dưới biết $\widehat{BEC} = 30^\circ$, $\widehat{ACD} = 70^\circ$, $\widehat{CDE} = 110^\circ$ và $\widehat{BAC} = \widehat{CED} = 50^\circ$. Tính số đo góc $ABE$ và giải thích cách làm.*
*b) Có tất cả bao nhiêu tam giác trên hình? Hãy liệt kê các tam giác đó.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/312/figures/giai-t2-308.svg' | relative_url }}" alt="Hình vẽ Bài T2/308">
</figure>

**Lời giải.**
a) $\widehat{DCE} = 180^\circ - (\widehat{CED} + \widehat{CDE}) = 180^\circ - (50^\circ + 110^\circ) = 20^\circ$.
$$\widehat{ACE} = \widehat{ACD} - \widehat{DCE} = 70^\circ - 20^\circ = 50^\circ \qquad (*)$$
$$\widehat{AQE} = \widehat{QCE} + \widehat{QEC} = 50^\circ + 30^\circ = 80^\circ \implies \widehat{ABE} = \widehat{AQE} - \widehat{BAQ} = 80^\circ - 50^\circ = 30^\circ.$$

b) Đếm theo thứ tự có tất cả $35$ tam giác:
$ABC, ABD, ABE, ABP, ABQ, ABR, ACD, ACE, ACN, ADE, ADR, AEP, AEQ, AEN, AQP, BCD, BCE, BCM, BCR, BCQ, BDE, BDP, BEM, BQR, CDE, CDM, CDN, CDR, CEQ, CRM, DEP, DEN, DEM, DMN, EPN$.

*Nhận xét (Hoàng Nguyễn):* Từ $(*)$ suy ra $\widehat{ACE} = \widehat{BAC} \implies AB \parallel CE \implies \widehat{ABE} = \widehat{BEC} = 30^\circ$.

## Bài T3/308

*Giải phương trình nghiệm nguyên $4(a - x)(x - b) + b - a = y^2$ $(1)$, trong đó $a, b$ là các số nguyên cho trước và $a > b$.*

**Lời giải.** Giả sử PT (1) có nghiệm nguyên $x, y$ (xét $y > 0$). Vì $a > b$ nên $4(a - x)(x - b) > 0 \implies b < x < a$. Đặt $a - x = m, x - b = n$ ($m, n \in \mathbb{N}^*$), (1) trở thành:
$$4mn - m - n = y^2 \iff (4m - 1)(4n - 1) = 4y^2 + 1. \qquad (3)$$
Vì tích các số dạng $4k + 1$ lại có dạng đó nên $4m - 1$ phải có ước số nguyên tố dạng $p = 4k + 3$. Từ (3) có $4y^2 \equiv -1 \pmod p$ $(4)$, suy ra $(y, p) = 1$. Theo định lí nhỏ Fermat:
$$(2y)^{p-1} \equiv 1 \pmod p \implies \left[(2y)^2\right]^{\frac{p-1}{2}} \equiv 1 \pmod p \implies (-1)^{2k+1} \equiv 1 \pmod p,$$
mâu thuẫn. Vậy phương trình vô nghiệm nguyên.

*Nhận xét (Việt Hải):* Nhiều bạn ở Phú Thọ, Vĩnh Phúc, Hà Nội, Hải Dương, Hải Phòng, Nam Định, Thanh Hóa, Nghệ An, Hà Tĩnh, Quảng Trị, Bình Định, Khánh Hòa có lời giải tốt.

## Bài T4/308

*Chứng minh rằng phương trình $(n + 1)x^{n+2} - 3(n + 2)x^{n+1} + a^{n+2} = 0$ vô nghiệm, trong đó $n$ là số nguyên dương chẵn và $a > 3$.*

**Lời giải.**
*Cách 1 (Trần Tấn Phong, THCS Lập Thạch, Vĩnh Phúc).* Nếu phương trình có nghiệm $x$ thì $x > 0$ (vì $n$ chẵn). Dễ thấy:
$$f(x) = (x - 3)\left[(n + 1)x^{n+1} - \sum_{i=1}^{n+1} 3^i x^{n+1-i}\right] + a^{n+2} - 3^{n+2} = a^{n+2} - 3^{n+2} + \sum_{i=1}^{n+1} x^{n+1-i}(x^i - 3^i)(x - 3) > 0$$
vì $a > 3$ và $(x^i - 3^i)(x - 3) \ge 0$. Do đó phương trình vô nghiệm.

*Cách 2.* Với $x > 0$, áp dụng BĐT Cô-si cho số $a^{n+2}$ và $n + 1$ số $x^{n+2}$:
$$(n + 1)x^{n+2} + a^{n+2} \ge (n + 2)\sqrt[n+2]{a^{n+2} x^{(n+1)(n+2)}} = (n + 2)ax^{n+1} > 3(n + 2)x^{n+1}$$
(vì $a > 3$). Vậy phương trình vô nghiệm.

*Nhận xét (Vũ Đình Hòa):* Rất nhiều bạn giải đúng bài toán này, chủ yếu theo cách 2.

## Bài T5/308

*Chứng minh rằng $\sqrt{\dfrac{a}{b}} + \sqrt{\dfrac{b}{a}} + \dfrac{3(\sqrt{a} + \sqrt{b})}{\sqrt{a + b}} > 6$.*

**Lời giải.** *(Nguyễn Hải Đăng, THCS Nguyễn Công Trứ, Xuân Lộc, Đồng Nai và nhiều bạn khác)*
Điều kiện $a, b > 0$. Áp dụng BĐT Cô-si cho 3 số dương:
$$\sqrt{\frac{a}{b}} + \sqrt{\frac{b}{a}} + \frac{3(\sqrt{a} + \sqrt{b})}{\sqrt{a + b}} = \frac{a + b}{\sqrt{ab}} + \frac{3\sqrt{a}}{\sqrt{a + b}} + \frac{3\sqrt{b}}{\sqrt{a + b}} \ge 3\sqrt[3]{\frac{a + b}{\sqrt{ab}} \cdot \frac{9\sqrt{ab}}{a + b}} = 3\sqrt[3]{9} > 3\sqrt[3]{8} = 6.$$

*Nhận xét (Nguyễn Xuân Bình):* Hầu hết các bạn đều có lời giải đúng, ngắn gọn.

## Bài T6/308

*Cho tam giác $ABC$. Trên các tia đối của tia $BA, CA$ lấy các điểm $E, F$ (khác $B, C$) theo thứ tự. $BF$ cắt $CE$ tại điểm $M$. Chứng minh rằng:*
$$\frac{MB}{MF} + \frac{MC}{ME} \ge 2\sqrt{\frac{AB \cdot AC}{AF \cdot AE}}.$$
*Đẳng thức xảy ra khi nào?*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/312/figures/giai-t6-308.svg' | relative_url }}" alt="Hình vẽ Bài T6/308">
</figure>

Ta có $\dfrac{MB}{MF} = \dfrac{S_{ABM}}{S_{AMF}}$ và $\dfrac{MC}{ME} = \dfrac{S_{AMC}}{S_{AME}}$. Áp dụng BĐT Cô-si:
$$\frac{MB}{MF} + \frac{MC}{ME} = \frac{S_{ABM}}{S_{AMF}} + \frac{S_{AMC}}{S_{AME}} \ge 2\sqrt{\frac{S_{ABM}}{S_{AME}} \cdot \frac{S_{AMC}}{S_{AMF}}} = 2\sqrt{\frac{AB}{AE} \cdot \frac{AC}{AF}}.$$
Đẳng thức xảy ra khi $\dfrac{MB}{MF} = \dfrac{MC}{ME} \iff BC \parallel EF$.

*Nhận xét (Vũ Kim Thủy):* Đa số các bạn dùng định lí Mê-nê-la-uýt giải bài này.

## Bài T7/308

*Cho tứ giác lồi $ABCD$ với $E$ là giao điểm của hai đường thẳng $AB, CD$ và $F$ là giao điểm của hai đường thẳng $AD, BC$. Hai đường chéo $AC, BD$ cắt nhau tại điểm $O$. Gọi $M, N, P, Q$ lần lượt là trung điểm của $AB, BC, CD, DA$. Gọi $H, K$ là giao điểm các đường thẳng $OF$ và $MP$, $OE$ và $NQ$ theo thứ tự. Chứng minh rằng $HK \parallel EF$.*

**Lời giải.** Sử dụng bổ đề (đường thẳng Gauss của tứ giác toàn phần): *Cho tứ giác lồi $ABCD$ với $E = AB \cap CD$, $F = AD \cap BC$; $I, J$ lần lượt là trung điểm của $AC, BD$. Khi đó $IJ$ đi qua trung điểm của $EF$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/312/figures/giai-t7-308.svg' | relative_url }}" alt="Hình vẽ Bài T7/308">
</figure>

Thật vậy, dựng các hình bình hành $ABRQ, CDQS$; khi đó $I, J, N$ lần lượt là trung điểm $SQ, QR, RS$. Ta có $S(EQJ) = \dfrac{1}{4}S(ABRQ)$, $S(EQI) = \dfrac{1}{4}S(CDQS)$, $S(QIJ) = \dfrac{1}{4}S(QRS)$, từ đó $S(EIJ) = \dfrac{1}{4}S(ABCD)$. Tương tự $S(FIJ) = \dfrac{1}{4}S(ABCD)$, suy ra $S(EIJ) = S(FIJ)$ nên $IJ$ đi qua trung điểm $EF$.

Trở lại bài toán: Áp dụng bổ đề trên cho tứ giác $FAOB$ và $EAOD$ ta thấy $H, K$ lần lượt là trung điểm của $OF$ và $OE$, do đó $HK \parallel EF$ (đpcm).

*Nhận xét (Hồ Quang Vinh):* Tất cả các lời giải gửi về đều áp dụng tính chất đường thẳng Gauss của tứ giác toàn phần.

## Bài T8/308

*Gọi $x, y, p$ là các số nguyên và $p > 1$ sao cho mỗi số $x^{2002}$ và $y^{2003}$ đều chia hết cho $p$. Chứng minh rằng $1 + x + y$ không chia hết cho $p$.*

**Lời giải.** *(Của đa số các bạn)* Vì $p > 1$ nên $p$ có ít nhất một ước nguyên tố $q$. Do $x^{2002} \vdots q$ và $y^{2003} \vdots q$ nên $x \vdots q$ và $y \vdots q$. Do đó $1 + x + y$ chia cho $q$ dư $1$, không chia hết cho $q$, suy ra không chia hết cho $p$.

*Nhận xét (Đặng Hùng Thắng):* Rất nhiều bạn có lời giải ngắn gọn, chính xác.

## Bài T9/308

*Cho các số dương $a_1, a_2, \dots, a_n$ và $b_1, b_2, \dots, b_n$. Chứng minh rằng:*
*a) $\dfrac{a_1^r}{b_1^{r-1}} + \dfrac{a_2^r}{b_2^{r-1}} + \dots + \dfrac{a_n^r}{b_n^{r-1}} \ge \dfrac{(a_1 + a_2 + \dots + a_n)^r}{(b_1 + b_2 + \dots + b_n)^{r-1}}$ trong đó $r$ là số hữu tỉ, $r > 1$;*
*b) $\dfrac{a_1^s}{b_1} + \dfrac{a_2^s}{b_2} + \dots + \dfrac{a_n^s}{b_n} \ge \dfrac{(a_1 + a_2 + \dots + a_n)^s}{n^{s-2}(b_1 + b_2 + \dots + b_n)}$ trong đó $s$ là số hữu tỉ, $s \ge 2$.*

**Lời giải.**
a) Đặt $A_i = \dfrac{a_i}{\sum a_k}$, $B_i = \dfrac{b_i}{\sum b_k}$. BĐT tương đương với $\displaystyle\sum_{i=1}^n \dfrac{A_i^r}{B_i^{r-1}} \ge 1$ $(1)$. Với $r = \dfrac{p}{q}$ ($p > q$, $p, q \in \mathbb{N}^*$), áp dụng BĐT Cô-si cho $q$ số $\dfrac{A_i^{p/q}}{B_i^{(p/q)-1}}$ và $(p - q)$ số $B_i$:
$$q \cdot \frac{A_i^{p/q}}{B_i^{(p/q)-1}} + (p - q)B_i \ge pA_i.$$
Cộng theo $i = 1, \dots, n$ được $q\sum \dfrac{A_i^r}{B_i^{r-1}} + (p - q) \ge p \implies$ (1) đúng. Dấu bằng khi $\dfrac{a_1}{b_1} = \dots = \dfrac{a_n}{b_n}$.

b) Đặt $C_i = nA_i, D_i = nB_i$, $s = \dfrac{p}{q}$ ($p \ge 2q$). BĐT tương đương với $\displaystyle\sum_{i=1}^n \dfrac{C_i^s}{D_i} \ge n$ $(2)$. Áp dụng Cô-si cho $q$ số $\dfrac{C_i^{p/q}}{D_i}$, $q$ số $D_i$ và $(p - 2q)$ số $1$:
$$q\cdot\frac{C_i^{p/q}}{D_i} + qD_i + (p - 2q) \ge pC_i.$$
Cộng theo $i = 1, \dots, n$ được $q\sum \dfrac{C_i^s}{D_i} + qn + (p - 2q)n \ge pn \implies$ (2) đúng. Với $s > 2$, dấu bằng khi $a_1 = \dots = a_n$ và $b_1 = \dots = b_n$.

*Nhận xét (Nguyễn Minh Đức):* Đây là bài toán BĐT cổ điển; tòa soạn nhận được hơn 100 lời giải đúng.

## Bài T10/308

*Xét dãy số $(v_n)$ ($n = 0, 1, 2, \dots$) xác định bởi $v_0 = 1$ và $v_n = \dfrac{-1}{3 + v_{n-1}}$ với mọi $n = 1, 2, 3, \dots$ Chứng minh rằng dãy này có giới hạn và tìm giới hạn đó.*

**Lời giải.** *(Của đa số các bạn)* Nếu dãy có giới hạn $v$ thì $v = \dfrac{-1}{3 + v} \implies v = \dfrac{-3 \pm \sqrt{5}}{2}$. Ta chứng minh quy nạp $v_n > \dfrac{-3 + \sqrt{5}}{2}$ với mọi $n$: đúng với $n = 0, 1$; nếu $v_k > \dfrac{-3 + \sqrt{5}}{2}$ thì $3 + v_k > \dfrac{3 + \sqrt{5}}{2} \implies v_{k+1} = -\dfrac{1}{3 + v_k} > -\dfrac{2}{3 + \sqrt{5}} = \dfrac{-3 + \sqrt{5}}{2}$.

Mặt khác $v_n - v_{n+1} = v_n + \dfrac{1}{3 + v_n} = \dfrac{v_n^2 + 3v_n + 1}{3 + v_n} > 0$, nên dãy $(v_n)$ giảm và bị chặn dưới. Suy ra dãy có giới hạn và $\lim_{n\to\infty} v_n = \dfrac{-3 + \sqrt{5}}{2}$.

*Nhận xét (Nguyễn Văn Mậu):* Bạn Hoàng Trọng Bái (Thanh Hóa) xây dựng công thức tường minh qua $w_0 = 1, w_{n+1} = \dfrac{w_n}{v_n} \implies w_{n+1} + 3w_n + w_{n-1} = 0$; bạn Vũ Ngọc Hải (Quảng Ninh) tổng quát hóa cho $v_{n+1} = -\dfrac{a}{b + cv_n}$.

## Bài T11/308

*Giả sử điểm $M$ nằm trong tam giác nhọn $ABC$ có độ dài các cạnh là $BC = a, CA = b, AB = c$. Gọi $D, E, F$ lần lượt là hình chiếu của $M$ trên các cạnh $BC, CA, AB$. Tìm giá trị lớn nhất của biểu thức $P = a \cdot ME \cdot MF + b \cdot MF \cdot MD + c \cdot MD \cdot ME$ và xác định vị trí của điểm $M$ khi đó.*

**Lời giải.** Trước hết chứng minh **Bổ đề (Định lí Ơ-le cho tam giác):** *Cho tam giác $ABC$ nội tiếp đường tròn $(O, R)$, $M$ là điểm bất kì; $D, E, F$ là hình chiếu của $M$ trên $BC, CA, AB$. Khi đó:*
$$S[DEF] = \frac{1}{4}\left(1 - \frac{OM^2}{R^2}\right)S[ABC]$$
*(trong đó $S[\cdot]$ chỉ diện tích có hướng).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/312/figures/giai-t11-308.svg' | relative_url }}" alt="Hình vẽ Bài T11/308 — Tam giác bàn đạp DEF và tam giác đối xứng A1B1C1">
</figure>

Gọi $A_1, B_1, C_1$ là các điểm đối xứng của $M$ qua $BC, CA, AB$. Ta có $S[DEF] = \dfrac{1}{4}S[A_1B_1C_1]$ $(1)$ và theo hệ thức Sa-lơ:
$$S[A_1B_1C_1] = S[AB_1C_1] + S[BC_1A_1] + S[CA_1B_1] + 2S[ABC].$$
Chú ý $AB_1 = AC_1 = AM$ và $(\overrightarrow{AB_1}, \overrightarrow{AC_1}) \equiv -2A \pmod{2\pi}$, nên $S[AB_1C_1] = -\dfrac{1}{2}AM^2\sin 2A$. Tương tự cho hai tam giác còn lại, suy ra:
$$S[A_1B_1C_1] = 2S[ABC] - \frac{1}{2}(AM^2\sin 2A + BM^2\sin 2B + CM^2\sin 2C). \qquad (2)$$
Từ $\sin 2A \cdot \overrightarrow{OA} + \sin 2B \cdot \overrightarrow{OB} + \sin 2C \cdot \overrightarrow{OC} = \vec{0}$ và hệ thức Ja-cô-bi:
$$AM^2\sin 2A + BM^2\sin 2B + CM^2\sin 2C = (R^2 + OM^2)(\sin 2A + \sin 2B + \sin 2C) = 2\left(1 + \frac{OM^2}{R^2}\right)S[ABC]. \qquad (3)$$
Từ (1), (2), (3) suy ra $S[DEF] = \dfrac{1}{4}\left(1 - \dfrac{OM^2}{R^2}\right)S[ABC]$.

Trở lại bài toán:
$$\begin{aligned}
P &= 4R\left(\frac{1}{2}ME \cdot MF\sin A + \frac{1}{2}MF \cdot MD\sin B + \frac{1}{2}MD \cdot ME\sin C\right) \\
&= 4R\left(S(MEF) + S(MFD) + S(MDE)\right) = 4R \cdot S(DEF) \\
&= R\left(1 - \frac{OM^2}{R^2}\right)S(ABC) \le R \cdot S(ABC) = \frac{abc}{4}.
\end{aligned}$$
Đẳng thức xảy ra $\iff OM = 0 \iff M \equiv O$. Vậy $P_{\max} = \dfrac{abc}{4}$ khi $M$ trùng tâm đường tròn ngoại tiếp $O$.

*Nhận xét (Nguyễn Minh Hà):* Nhờ bổ đề trên, có thể thay giả thiết tam giác nhọn bởi tam giác bất kì.

## Bài T12/308

*Gọi $S_A, S_B, S_C, S_D$ lần lượt là diện tích các mặt $BCD, CDA, DAB, ABC$ của một tứ diện $ABCD$ và gọi $R$ là bán kính mặt cầu ngoại tiếp tứ diện đó. Chứng minh rằng:*
$$R \ge \frac{T}{S_A + S_B + S_C + S_D} \qquad (*)$$
*trong đó $T^2 = AB^2 S_A S_B + AC^2 S_A S_C + AD^2 S_A S_D + BC^2 S_B S_C + BD^2 S_B S_D + CD^2 S_C S_D$. Đẳng thức xảy ra khi nào?*

**Lời giải.** *(Châu Văn Linh, 11T, THPT Bến Tre, tỉnh Bến Tre)*
Đổi kí hiệu $A, B, C, D \to A_1, A_2, A_3, A_4$ và $S_A, S_B, S_C, S_D \to S_1, S_2, S_3, S_4$. Gọi $I, O$ lần lượt là tâm mặt cầu nội tiếp và ngoại tiếp tứ diện, ta có:
$$\sum_{i=1}^4 S_i \overrightarrow{IA_i} = \vec{0} \iff \left(\sum_{i=1}^4 S_i\right)\overrightarrow{OI} = \sum_{i=1}^4 S_i \overrightarrow{OA_i} \quad (OA_i = R). \qquad (1)$$
BĐT $(*)$ tương đương với:
$$R^2\left(\sum_{i=1}^4 S_i\right)^2 \ge \sum_{1 \le i < j \le 4} A_iA_j^2 S_iS_j \iff R^2\sum_{i=1}^4 S_i^2 \ge \sum_{1 \le i < j \le 4}(A_iA_j^2 - 2R^2)S_iS_j.$$
Vì $A_iA_j^2 = (\overrightarrow{OA_j} - \overrightarrow{OA_i})^2 = 2R^2 - 2\overrightarrow{OA_i}\cdot\overrightarrow{OA_j}$, bất đẳng thức trên tương đương với:
$$\left(\sum_{i=1}^4 S_i\overrightarrow{OA_i}\right)^2 = \left(\sum_{i=1}^4 S_i\right)^2 OI^2 \ge 0 \quad (\text{luôn đúng}).$$
Đẳng thức xảy ra khi và chỉ khi $O \equiv I$, hay tứ diện $ABCD$ là **tứ diện gần đều**.

*Nhận xét (Nguyễn Đăng Phất):* Chú ý rằng $O \equiv I$ là tính chất đặc trưng của tứ diện gần đều (không nhất thiết là tứ diện đều!).

## Bài L1/308

*Một ô tô bắt đầu chuyển động đều từ điểm $A$ trên một đường thẳng. Đến thời điểm $8$ giờ, nó cách $A$ một khoảng $\overline{ac}$, đến $8$ giờ $30$ phút thì cách $A$ một khoảng $\overline{ca}$, và đến $9$ giờ thì cách $A$ một khoảng $\overline{abc}$, biết $a, b, c$ là các số nguyên từ $0$ đến $9$, đơn vị km. Hãy xác định vận tốc của ô tô và thời điểm xuất phát.*

**Lời giải.** Kí hiệu $t$ (giờ), $v$ (km/h) là thời điểm xuất phát và vận tốc của ô tô. Ta có:
$$(8 - t)v = \overline{ac}\;(1); \qquad (8{,}5 - t)v = \overline{ca}\;(2); \qquad (9 - t)v = \overline{abc}\;(3).$$
Từ (1) và (2) có $0{,}5v = 9(c - a) \implies c > a$ $(4)$. Từ (2) và (3) rút ra $0{,}5v = 99a + 10b - 9c$ $(5)$. Từ (4) và (5) được $54a + 5b = 9c$ $(6)$. Với $a, b, c \in \{0, \dots, 9\}$ tìm được hai bộ nghiệm:
- (I) $a = 0, b = 9, c = 5 \implies v = 90\text{ km/h}$ và $t = 7\text{h}56\text{min}40\text{s}$.
- (II) $a = 1, b = 0, c = 6 \implies v = 90\text{ km/h}$ và $t = 7\text{h}49\text{min}20\text{s}$.

*Nhận xét (Mai Anh):* Tòa soạn nhận được gần 300 bài giải, nhiều em THCS tìm đủ cả hai trường hợp.

## Bài L2/308

*Từ một cuộn dây đồng chất, tiết diện đều, làm bằng một hợp kim có điện trở suất lớn, người ta cắt ra hai đoạn dây dài $l_1 = 1\text{ m}$ và $l_2 = 3\text{ m}$, rồi mắc chúng song song với nhau vào một nguồn điện có suất điện động không đổi và điện trở trong không đáng kể. Gọi $2$ điểm nút là $A$ và $B$. Người ta đánh dấu điểm $M$ trên dây thứ nhất mà $MB = 0{,}2\text{ m}$, và điểm $N$ trên dây thứ hai mà $AN = 0{,}2\text{ m}$ rồi nối $M$ với $N$ bằng một đoạn dây thứ ba có chiều dài $l_x$ chưa biết, cũng được cắt ra từ cuộn dây nói trên.*
*a) Tính tỉ số cường độ dòng điện trong $2$ đoạn $AM$ và $NB$.*
*b) Tìm chiều dài $l_x$ để cho công suất tiêu thụ trên đoạn dây nối $MN$ đạt giá trị cực đại.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/312/figures/giai-l2-308.svg' | relative_url }}" alt="Sơ đồ mạch cầu Bài L2/308">
</figure>

a) Đặt $R_{MB} = R_{AN} = r$, suy ra $R_{AM} = 4r$, $R_{NB} = 14r$, $R_{MN} = x$. Ta có $I_1 + I_3 = I_2 + I_4$ $(1)$ và $4rI_1 + rI_2 = rI_3 + 14rI_4 \implies 4I_1 + I_2 = I_3 + 14I_4$ $(2)$. Từ (1) và (2) rút ra:
$$\frac{I_1}{I_4} = 3 \quad (\text{không phụ thuộc } x).$$

b) Ta có $I_3 = I_4 + I_x$; $E = U_{AN} + U_{NB} = (I_4 + I_x)r + 14rI_4$ $(3)$; $U_{AN} + U_{NM} = U_{AM} \implies (I_4 + I_x)r + I_x x = 3I_4 \cdot 4r$ $(4)$ (vì $I_1 = 3I_4$). Từ (3) và (4) tìm được:
$$I_x = \frac{\dfrac{11E}{15}}{x + \dfrac{26}{15}r} = \frac{E'}{x + r'},$$
với $E' = \dfrac{11E}{15}$, $r' = \dfrac{26}{15}r$. Công suất tiêu thụ trên $MN$ đạt cực đại khi $x = r' = \dfrac{26}{15}r$. Vì điện trở tỉ lệ với chiều dài nên:
$$l_x = \frac{26}{15} \cdot 0{,}2 \approx 0{,}35\text{ m}.$$

*Nhận xét (Mai Anh):* Nhiều bạn ở Bắc Ninh, Vĩnh Phúc, Phú Thọ, Hòa Bình, Ninh Bình, Nam Định, Bình Định, Hà Nội, Hưng Yên, Hải Dương, Bắc Giang, Nghệ An có lời giải và đáp số đúng.
