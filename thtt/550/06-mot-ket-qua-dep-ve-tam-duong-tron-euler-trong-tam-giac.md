---
layout: thtt_article
title: "Một kết quả đẹp về tâm đường tròn Euler trong tam giác"
slug: "06-mot-ket-qua-dep-ve-tam-duong-tron-euler-trong-tam-giac"
section: "Bạn đọc tìm tòi"
author: "Nguyễn Đình Hà Dương (Đắk Nông), Vũ Hoàng Thiên An (Hà Nội)"
issue: 550
month: 4
year: 2023
magazine_pages: "19–21"
pages: "19–21"
lang: vi
permalink: /thtt/550/06-mot-ket-qua-dep-ve-tam-duong-tron-euler-trong-tam-giac/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/550/photos/sec-ban-doc-tim-toi.webp' | relative_url }}" alt="Chuyên mục Bạn đọc tìm tòi">
</figure>

**LTS.** Kết quả sau về tâm đường tròn Euler là một kết quả đẹp, được em *Nguyễn Đình Hà Dương*, học sinh Trường THPT chuyên Nguyễn Chí Thanh, **Đắk Nông** phát hiện và được em *Vũ Hoàng Thiên An*, học sinh Trường THPT chuyên Amsterdam, **Hà Nội** chứng minh với sự giúp đỡ của TS. *Nguyễn Minh Hà*, **Hà Nội**. Tạp chí **Toán học và Tuổi trẻ** xin giới thiệu với bạn đọc kết quả này.

### Định lí và phép chứng minh

**Định lí.** *Cho tam giác không đều $ABC$, $O$, $I$ theo thứ tự là tâm đường tròn ngoại tiếp và tâm đường tròn nội tiếp. $D$, $E$, $F$ theo thứ tự là điểm đối xứng của $O$ qua $AI$, $BI$, $CI$. Khi đó các tam giác $ABC$, $DEF$ có cùng tâm đường tròn Euler.*

**Chứng minh.** Ta cần có bốn bổ đề.

**Bổ đề 1.** *Cho tam giác $ABC$, $O$ là tâm đường tròn ngoại tiếp, $(I)$ là đường tròn nội tiếp. $X$, $Y$, $Z$ theo thứ tự là tiếp điểm của $(I)$ và $BC$, $CA$, $AB$. Khi đó $OI$ là đường thẳng Euler của tam giác $XYZ$.*

Phép chứng minh bổ đề 1 rất quen thuộc, không trình bày ở đây.

**Bổ đề 2.** *Cho tam giác không đều $ABC$, $(O)$ là đường tròn ngoại tiếp, $H$ là trực tâm. $P$ là điểm anti-Steiner của $OH$ đối với tam giác $ABC$. $S$ là một trong hai giao điểm của $OH$ và $(O)$. Các điểm $A_1$, $B_1$, $C_1$ thuộc $(O)$ sao cho $SA_1$, $SB_1$, $SC_1$ theo thứ tự song song với $BC$, $CA$, $AB$. $d$ là trung trực của $SP$. $T$ là điểm đối xứng của $O$ qua $A_1B_1$. Khi đó:*

1) *$AA_1 \parallel BB_1 \parallel CC_1 \parallel SP$.*

2) *Các tam giác $ABC$, $A_1B_1C_1$ bằng nhau ngược hướng.*

3) *$ST$ song song với $OC$.*

**Chứng minh Bổ đề 2.**

1) Gọi $P$ là điểm anti-Steiner của $OH$ đối với tam giác $ABC$ (điểm đồng quy của $3$ đường thẳng đối xứng với $OH$ qua $BC$, $CA$, $AB$; điểm này thuộc đường tròn $(O)$ theo Định lý Collings); $d$ là trung trực của $SP$; $X$ là điểm đối xứng của $P$ qua $BC$; $W$ là giao điểm thứ hai của $OH$ và $(O)$.

Vì $X$ là điểm đối xứng của $P$ qua $BC$ và $AC \perp HB$; $AB \perp HC$ nên
$$(XB, XC) \equiv (PC, PB) \equiv (AC, AB) \equiv (HB, HC) \pmod{\pi}.$$
Do đó $B, C, H, X$ cùng thuộc một đường tròn $(1)$.

Vậy:
$$\begin{aligned}
(SC_1, SP) &\equiv (AB, SB) + (SB, SP) \pmod{\pi} \quad (\text{vì } SC_1 \parallel AB) \\
&\equiv (AW, SW) + (CB, CP) \pmod{\pi} \quad (\text{vì } W \in (ABS); C \in (SBP)) \\
&\equiv (AW, AS) + (SA, SW) + (CB, CP) \pmod{\pi} \\
&\equiv \frac{\pi}{2} + (CA, CW) + (CB, CP) \pmod{\pi} \quad (\text{vì } AW \perp AS; C \in (SAW)) \\
&\equiv \frac{\pi}{2} + (CA, WA) + (AW, CW) + (CB, CP) \pmod{\pi} \\
&\equiv \frac{\pi}{2} + (CS, WS) + (AB, CB) + (CB, CP) \pmod{\pi} \quad (\text{vì } S \in (CAW); B \in (AWC)) \\
&\equiv (HA, BC) + (CS, WS) + (HC, HA) + (CB, CP) \pmod{\pi} \quad (\text{vì } HA \perp BC; AB \perp HC; CB \perp HA) \\
&\equiv (HC, BC) + (CS, WS) + (CB, CP) \pmod{\pi} \\
&\equiv (HX, BX) + (CS, WS) + (CB, CP) \pmod{\pi} \quad (\text{vì } (1)) \\
&\equiv (CS, BX) + (CB, CP) \pmod{\pi} \quad (\text{vì } HX \equiv WS) \\
&\equiv (CS, CB) + (BC, BX) + (CB, CP) \pmod{\pi} \\
&\equiv (PS, PB) + (BP, BC) + (CB, CP) \pmod{\pi} \quad (\text{vì } P \in (SCB) \text{ và } X, P \text{ đối xứng với nhau qua } BC) \\
&\equiv (SP, CP) \pmod{\pi} \\
&\equiv (SC_1, CC_1) \pmod{\pi} \quad (\text{vì } C_1 \in (SPC)).
\end{aligned}$$

Do đó $CC_1 \parallel SP$. Tương tự: $AA_1 \parallel SP$; $BB_1 \parallel SP$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/550/figures/fig-06-1.svg' | relative_url }}" alt="Hình vẽ minh họa Bổ đề 2">
</figure>

2) Theo phần 1, $A_1$, $B_1$, $C_1$ theo thứ tự là điểm đối xứng với $A$, $B$, $C$ qua $d$. Do đó các tam giác $ABC$, $A_1B_1C_1$ bằng nhau ngược hướng.

3) Gọi $H_1$ là trực tâm của tam giác $A_1B_1C_1$. $K$ là giao điểm của $ST$ và $A_1B_1$.

Theo phần 1, $(O)$, $O$, $S$, $A_1$, $B_1$, $C_1$, $H_1$ theo thứ tự là ảnh của $(O)$, $O$, $P$, $A$, $B$, $C$, $H$ qua phép đối xứng trục $d$ $(2)$.

Do đó $S$ là điểm anti-Steiner của $OH_1$ đối với tam giác $A_1B_1C_1$ $(3)$.

Từ đó, chú ý rằng $T$ là điểm đối xứng của $O$ qua $A_1B_1$, suy ra $K$, $O$, $H_1$ thẳng hàng.

Vậy:
$$\begin{aligned}
(ST, OC) &\equiv (ST, B_1A_1) + (B_1A_1, OC) \pmod{\pi} \\
&\equiv (B_1A_1, OH_1) + (OC_1, AB) \pmod{\pi} \quad (\text{vì } (2) \text{ và } (3)) \\
&\equiv (OH, BA) + (OC_1, AB) \pmod{\pi} \quad (\text{vì } (2)) \\
&\equiv (OS, SC_1) + (OC_1, SC_1) \pmod{\pi} \quad (\text{vì } OH \equiv OS; AB \parallel SC_1) \\
&\equiv (OS, SC_1) + (SC_1, OS) \pmod{\pi} \quad (\text{vì tam giác } OSC_1 \text{ cân tại } O) \\
&\equiv 0 \pmod{\pi}.
\end{aligned}$$
Do đó $ST \parallel OC$.

**Bổ đề 3.** *Cho tam giác $ABC$, $O$, $H$ theo thứ tự là tâm đường tròn ngoại tiếp và trực tâm. Khi đó $O$, $H$ là hai điểm đẳng giác của tam giác $ABC$.*

**Bổ đề 4.** *Cho tam giác $ABC$ với $O$, $H$, $N$ theo thứ tự là tâm đường tròn ngoại tiếp, trực tâm và tâm đường tròn Euler. $M$ là trung điểm của $BC$. $O'$ là điểm đối xứng của $O$ qua $BC$. Khi đó:*

1) *$\overrightarrow{AH} = 2\overrightarrow{OM} = \overrightarrow{OO'}$.*

2) *$N$ là trung điểm của $AO'$.*

Phép chứng minh các bổ đề 3, 4 rất đơn giản, không trình bày ở đây.

#### Trở lại chứng minh định lí trên

Vì tam giác $ABC$ không đều nên nó phải không cân tại một đỉnh nào đó. Không mất tính tổng quát giả sử tam giác $ABC$ không cân tại đỉnh $B$.

Gọi $X$, $Y$, $Z$ theo thứ tự là tiếp điểm của $(I)$ và $BC$, $CA$, $AB$; $r$ là bán kính của $(I)$; $U$, $V$, $W$ theo thứ tự là ảnh của $X$, $Y$, $Z$ qua phép vị tự $V_I^{\frac{OI}{r} }$; $T$ là điểm đối xứng của $I$ qua $FD$; $M$ là trung điểm của $AC$; $H$ là trực tâm của tam giác $ABC$; $N$ là giao điểm thứ hai của $BI$ và $(O)$.

Vì $D$, $E$, $F$ theo thứ tự là điểm đối xứng của $O$ qua $AI$, $BI$, $CI$ nên $IO = ID = IE = IF$. Do đó $O$, $D$, $E$, $F$ cùng thuộc đường tròn $(I, IO)$ $(1)$.

Theo bổ đề 1, $OI$ là đường thẳng Euler của tam giác $XYZ$ $(2)$.

Vì $OD$, $OE$, $OF$ theo thứ tự vuông góc với $AI$, $BI$, $CI$ nên $OD$, $OE$, $OF$ theo thứ tự song song với $YZ$, $ZX$, $XY$.

Do đó $OD$, $OE$, $OF$ theo thứ tự song song với $VW$, $WU$, $UV$ $(3)$.

Từ $(1)$, $(2)$ và $(3)$, áp dụng phần 3 của bổ đề 2 cho tam giác $UVW$, suy ra $TO \parallel IV$.

Từ đó, chú ý rằng $IV \equiv IY \perp AC$, suy ra $TO \perp AC$.

Kết hợp với $OA = OC$, suy ra $TA = TC$.

Dễ thấy $IT$ là trung trực của $DF$, do đó $TD = TF$.

Dễ thấy $AD = AO = CO = CF$. Vậy các tam giác $TAD$, $TCF$ bằng nhau.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/550/figures/fig-06-2.svg' | relative_url }}" alt="Hình vẽ chứng minh Định lí chính">
</figure>

Nếu các tam giác $TAD$, $TCF$ bằng nhau ngược hướng thì $AC$ và $DF$ có chung đường trung trực. Từ đó, chú ý rằng $IT$ là trung trực của $DF$, suy ra $IT$ là trung trực của $AC$. Kết hợp với $IA = IC$, suy ra $\widehat{IAC} = \widehat{ICA}$. Do đó $\widehat{BAC} = \widehat{BCA}$. Điều đó có nghĩa là tam giác $ABC$ cân tại $B$, mâu thuẫn.

Vậy các tam giác $TAD$, $TCF$ bằng nhau cùng hướng $(4)$.

Từ $(3)$, áp dụng phần 2 của bổ đề 2 cho tam giác $UVW$, suy ra các tam giác $DEF$, $UVW$ bằng nhau ngược hướng $(5)$. Vậy:
$$\begin{aligned}
(TA, TC) &\equiv (TD, TF) \pmod{\pi} \quad (\text{vì } (4)) \\
&\equiv (IF, ID) \pmod{\pi} \quad (\text{vì } T, I \text{ đối xứng với nhau qua } DF) \\
&\equiv (IU, IW) \pmod{\pi} \quad (\text{vì } I \text{ là tâm đường tròn ngoại tiếp của các tam giác } DEF, UVW \text{ và } (5)) \\
&\equiv (IX, IZ) \pmod{\pi} \quad (\text{vì } IU \equiv IX; IW \equiv IZ) \\
&\equiv (BX, BZ) \pmod{\pi} \quad (\text{vì } IX \perp BX; IZ \perp BZ) \\
&\equiv (BC, BA) \pmod{\pi} \quad (\text{vì } BX \equiv BC; BZ \equiv BA) \\
&\equiv (NC, NA) \pmod{\pi} \quad (\text{vì } N \in (BCA)) \\
&\equiv -(NA, NC) \pmod{\pi}.
\end{aligned}$$

Từ đó, chú ý rằng $TA = TC$; $NA = NC$ và $T$, $N$ thuộc hai nửa mặt phẳng bờ $AC$ khác nhau, suy ra tứ giác $ATCN$ là hình thoi.

Do đó $M$ là trung điểm của $TN$ và $TN \perp AC$.

Chú ý rằng $E$, $O$ đối xứng với nhau qua $BI$, theo bổ đề 3, ta có:
$$(BE, BI) \equiv (BI, BO) \equiv (BH, BI) \pmod{\pi}.$$
Do đó $B$, $H$, $E$ thẳng hàng.

Dễ thấy tứ giác $BONE$ là hình thoi.

Vậy, theo phần 1 của bổ đề 4, ta có:
$$\overrightarrow{HE} = \overrightarrow{HB} + \overrightarrow{BE} = 2\overrightarrow{MO} + \overrightarrow{ON} = \overrightarrow{MO} + (\overrightarrow{MO} + \overrightarrow{ON}) = \overrightarrow{MO} + \overrightarrow{MN} = \overrightarrow{MO} + \overrightarrow{TM} = \overrightarrow{TO}.$$

Do đó tứ giác $OTHE$ là hình bình hành. Điều đó có nghĩa là $OH$ và $TE$ có cùng trung điểm.

Vậy theo phần 2 của bổ đề 4, các tam giác $DEF$ và $ABC$ có cùng tâm đường tròn Euler.
