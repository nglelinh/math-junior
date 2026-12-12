---
layout: thtt_article
title: "Khai thác hai bài toán hình học trong kỳ thi IMO 2015"
slug: 09-khai-thac-hai-bai-toan-hinh-hoc-trong-ky-thi-imo-2015
section: "Bạn đọc tìm tòi"
author: "Lê Viết Ân (TP. Hồ Chí Minh)"
issue: 507
month: "09"
year: 2019
magazine_pages: "35–38"
pages: [39, 40, 41, 42]
lang: vi
permalink: /thtt/507/09-khai-thac-hai-bai-toan-hinh-hoc-trong-ky-thi-imo-2015/
---

<figure class="thtt-fig">
<img src="{{ '/public/thtt/507/photos/header-ban-doc-tim-toi.webp' | relative_url }}" alt="Mục Bạn đọc tìm tòi">
</figure>

Bài viết sẽ xoay quanh việc khai thác hai bài hình học trong kỳ thi IMO năm 2015. Kỳ thi IMO năm 2015 có hai bài toán hình học phẳng với nội dung như sau:

**Bài toán 1** *(Ngày thi thứ nhất)*. *Cho tam giác nhọn $ABC,\; AB > AC$ có đường tròn ngoại tiếp $(\Gamma)$, trực tâm $H$ và chân đường cao $F$ hạ từ $A$. $M$ là trung điểm của $BC$. $Q$ là điểm trên $(\Gamma)$ thỏa mãn $\widehat{HQA} = 90^\circ$, và $K$ là điểm trên $(\Gamma)$ thỏa mãn $\widehat{HKQ} = 90^\circ$. Giả sử $A, B, C, K$ và $Q$ là các điểm phân biệt, và chúng nằm trên $(\Gamma)$ theo đúng thứ tự đó. Chứng minh rằng đường tròn ngoại tiếp của các tam giác $KHQ$ và $FKM$ tiếp xúc với nhau.*

**Bài toán 2** *(Ngày thi thứ hai)*. *Tam giác $ABC$ nội tiếp đường tròn $(\Omega)$ có tâm $O$. Một đường tròn $(\Gamma)$ với tâm $A$ cắt các cạnh $BC$ tại $D$ và $E$ sao cho $B, D, E, C$ phân biệt và nằm trên đường thẳng $BC$ theo đúng thứ tự này. $F, G$ là giao điểm của $(\Omega)$ và $(\Gamma)$ sao cho $A, F, B, C$ và $G$ nằm trên $(\Omega)$ theo đúng thứ tự này. Gọi $K$ là giao điểm thứ hai của đường tròn ngoại tiếp tam giác $BDF$ và cạnh $AB$. Gọi $L$ là giao điểm thứ hai của đường tròn ngoại tiếp tam giác $CGE$ và cạnh $CA$. Giả sử hai đường thẳng $FK$ và $GL$ phân biệt và cắt nhau tại $X$. Chứng minh rằng $X$ nằm trên đường thẳng $AO$.*

Trong bài viết này, chúng tôi xin chia thành hai phần, mỗi phần khai thác một bài toán.

## Phần 1

Bài toán 1 là một bài toán tương đối khó và trên diễn đàn *aops.com* có khá nhiều lời giải. Có rất nhiều hướng tổng quát cho bài toán này. Chú ý rằng giả thiết trực tâm của tam giác thường được mở rộng bởi giả thiết điểm $H$ nằm trong tam giác sao cho $\widehat{BHC} = 180^\circ - \widehat{BAC}$ hoặc $\widehat{HBA} = \widehat{HCA}$. Trong bài viết này, chúng tôi xin giới thiệu một hướng tổng quát cho bài toán này.

**Bài toán 3.** *Cho tam giác $ABC,\; AB > AC$ có đường tròn ngoại tiếp $(\Gamma)$. Điểm $H$ nằm trong tam giác sao cho $\widehat{HBA} = \widehat{HCA}$. $Q$ là điểm trên $(\Gamma)$ thỏa mãn $\widehat{HQA} = 90^\circ$, $K$ là điểm trên $(\Gamma)$ thỏa mãn $\widehat{HKQ} = 90^\circ$. Giả sử $A, B, C, K$ và $Q$ là các điểm phân biệt, và chúng nằm trên $(\Gamma)$ theo đúng thứ tự đó. Trên đường thẳng $BC$ lấy điểm $M$ sao cho giao điểm của hai đường thẳng $KM$ và $QH$ nằm trên trung trực của $BC$. Gọi $F$ là giao điểm của $AH$ và $BC$. Chứng minh rằng đường tròn ngoại tiếp của các tam giác $KHQ$ và $FKM$ tiếp xúc với nhau.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/507/figures/hinh-12-imo2015-h1.svg' | relative_url }}" alt="Hình 1 minh họa lời giải Bài toán 3">
<figcaption>Hình 1.</figcaption>
</figure>

**Lời giải.** Gọi $D = CA \cap BH,\; E = AB \cap CH$ thì ta có bốn điểm $B, C, D, E$ cùng nằm trên một đường tròn, gọi đường tròn đó là $(O)$. Gọi $L = DE \cap BC$. Theo một kết quả về điểm Miquel của tứ giác toàn phần và định lí Brocard cho tứ giác nội tiếp, ta có $OH \perp AL$ tại $Q$ và $Q$ là điểm Miquel của tứ giác toàn phần $ABCEDL$. Theo giả thiết thì giao điểm của hai đường thẳng $KM$ và $QH$ nằm trên trung trực của $BC$ nên ba điểm $O, K, M$ thẳng hàng.

Nếu gọi $X$ là điểm Miquel của tứ giác toàn phần $ABDCHE$ thì ta có $HX \perp AO$ tại $X$. Chú ý rằng $OB = OE$ nên $AO$ là một phân giác của $\widehat{BOE}$ nên ta có $\overline{OA} \cdot \overline{OX} = \overline{OB}^2 = \overline{OE}^2$.

Từ $\widehat{AQH} = \widehat{AXH} = 90^\circ$ ta thấy bốn điểm $A, Q, H, X$ cùng nằm trên đường tròn đường kính $AH$ nên $\overline{OH} \cdot \overline{OQ} = \overline{OA} \cdot \overline{OX}$. Đường thẳng $OK$ cắt đường tròn $(KQH)$ lần nữa tại $N$ thì $\overline{OK} \cdot \overline{ON} = \overline{OH} \cdot \overline{OQ}$.

Gọi $f$ là phép nghịch đảo tâm $O$ với phương tích $OB^2$. Khi đó qua phép nghịch đảo này $f : A \mapsto X,\; Q \mapsto H,\; K \mapsto N,\; B \mapsto B,\; C \mapsto C$ nên đường tròn $(ABCKQ)$ biến thành đường tròn $(XBCHN)$, do đó $N \in (HBC)$.

Giả sử $KQ$ cắt $BC$ tại $G$ và cắt đường tròn $(FKM)$ lần nữa tại $P$. Theo định lý về tâm đẳng phương thì ba đường thẳng $KQ, BC, HN$ đồng quy, suy ra $G \in HN$. Kẻ $HH' \perp PM$ tại $H'$ thì khi đó $HH'$ là trục đẳng phương của hai đường tròn $(HKPH')$ và $(HFMH')$, $FM$ là trục đẳng phương của hai đường tròn $(HFMH')$ và $(FKMP)$, $KP \equiv KQ$ là trục đẳng phương của hai đường tròn $(FKMP)$ và $(HKPH')$ nên $HH', KQ, BC$ đồng quy, suy ra $HN \perp PM$ tại $H'$. Mặt khác $N \in (KQH)$ nên $QN \perp HN$, do đó $QN \parallel PM$. Từ đây suy ra đường tròn $(KMP)$ và đường tròn $(KQN)$ tiếp xúc với nhau tại $K$ và ta có điều phải chứng minh.

*Nhận xét.* Trong lời giải trên, ta thấy phép nghịch đảo $f$ tâm $O$ phương tích $OB^2$ biến đường tròn $(\Gamma)$ thành đường tròn $(HBC)$ nên $O$ là tâm vị tự của hai đường tròn này. Hơn nữa $BC$ còn là trục đẳng phương của hai đường tròn này. Chính những điều này gợi ý cho chúng ta đề xuất bài toán sau:

**Bài toán 4.** *Cho hai đường tròn $(\Gamma)$ tâm $O$ và $(\Omega)$ tâm $O'$ có trục đẳng phương $d$ và $V$ là tâm vị tự trong của hai đường tròn. Điểm $A$ nằm trên $(\Gamma)$ và điểm $B$ nằm trên $(\Omega)$ sao cho ba điểm $A, B, V$ thẳng hàng và $OA, O'B$ không song song với nhau. Lấy điểm $C$ trên $(\Gamma)$ sao cho $\widehat{ACB} = 90^\circ$. $CV$ cắt $d$ tại $K$. Kẻ $BH \perp d$ tại $H$. Chứng minh rằng đường tròn ngoại tiếp các tam giác $ABC$ và $CKH$ tiếp xúc với nhau.*

Lời giải bài toán này có thể làm hoàn toàn tương tự như đối với bài toán 3, bạn đọc tự giải coi như một bài tập.

## Phần 2

Bài toán 2 là một bài toán dễ và cũng có nhiều lời giải. Ở bài viết này chúng tôi trình bày một mở rộng và một số hướng khai thác cho bài toán này.

**Bài toán 5.** *Tam giác $ABC$ nội tiếp đường tròn $(\Omega)$ có tâm $O$. Một đường tròn $(\Gamma)$ với tâm nằm trên đoạn $AO$ cắt các cạnh $BC$ tại $D$ và $E$ sao cho $B, D, E, C$ phân biệt và nằm trên đường thẳng $BC$ theo đúng thứ tự này. Giả sử $F, G$ là giao điểm của $(\Omega)$ và $(\Gamma)$ sao cho $A, F, B, C$ và $G$ nằm trên $(\Omega)$ theo đúng thứ tự này. Gọi $K$ là giao điểm thứ hai của đường tròn ngoại tiếp tam giác $BDF$ và cạnh $AB$. Gọi $L$ là giao điểm thứ hai của đường tròn ngoại tiếp tam giác $CGE$ và cạnh $CA$. Giả sử hai đường thẳng $FK$ và $GL$ phân biệt và cắt nhau tại $X$. Chứng minh rằng $X$ nằm trên đường thẳng $AO$.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/507/figures/hinh-13-imo2015-h2.svg' | relative_url }}" alt="Hình 2 minh họa lời giải Bài toán 5">
<figcaption>Hình 2.</figcaption>
</figure>

**Lời giải.** Dễ thấy $AO$ là đường trung trực của $FG$ nên chỉ cần chứng minh $XF = XG$. Thật vậy, ta có:

$$\begin{aligned}
(FB, FD) &\equiv (FB, FG) + (FG, FD) \\
&\equiv (CB, CG) + (EG, ED) \quad (\text{vì } (B, C, F, G) \text{ và } (D, E, F, G) \text{ đồng viên}) \\
&\equiv (CB, CG) + (EG, CB) \quad (\text{vì } B, C, D, E \text{ thẳng hàng}) \\
&\equiv (GE, GC) \pmod{\pi} \qquad (*).
\end{aligned}$$

Từ đó: $XF = XG \Leftrightarrow F, G$ đối xứng nhau qua $AX$ (vì $AF = AG$)

$$\begin{aligned}
&\Leftrightarrow (FX, FA) \equiv (GA, GX) \pmod{\pi} \\
&\Leftrightarrow (FK, FA) \equiv (GA, GL) \pmod{\pi} \quad (\text{vì } K \in FX,\; L \in GX) \\
&\Leftrightarrow (FK, FD) + (FD, FB) + (FB, FA) \equiv (GA, GC) + (GC, GE) + (GE, GL) \pmod{\pi} \\
&\Leftrightarrow (FK, FD) + (FB, FA) \equiv (GA, GC) + (GE, GL) \pmod{\pi} \quad (\text{vì } (*)) \\
&\Leftrightarrow (BK, BD) + (CA, CB) \equiv (BA, BC) + (CE, CL) \pmod{\pi}
\end{aligned}$$

(vì các bộ điểm $(B, D, F, K)$, $(C, E, G, L)$ và $(A, B, C, F, G)$ cùng nằm trên một đường tròn). Đẳng thức cuối cùng này đúng vì $(BK, BD) \equiv (BA, BC) \pmod{\pi}$ và $(CE, CL) \equiv (CA, CB) \pmod{\pi}$ nên ta có đpcm.

*Nhận xét.* Đây là một mở rộng đơn giản, tuy nhiên cấu hình của nó có tính gợi mở rất nhiều. Chẳng hạn chúng ta có thể thay thế các điểm $D, E$ nằm trên $BC$ bằng các điểm $D, E$ nằm trên đường tròn $(\omega)$ đi qua $B, C$. Tức là ta có bài toán sau đây.

**Bài toán 6.** *Tam giác $ABC$ nội tiếp đường tròn $(\Omega)$ có tâm $O$ và một đường tròn $(\omega)$ đi qua $B, C$. Một đường tròn $(\Gamma)$ với tâm nằm trên đoạn $AO$ cắt $(\omega)$ tại $D$ và $E$ sao cho $B, D, E, C$ phân biệt và nằm trên $(\omega)$ theo đúng thứ tự này. Giả sử $F, G$ là giao điểm của $(\Omega)$ và $(\Gamma)$ sao cho $A, F, B, C$ và $G$ nằm trên $(\Omega)$ theo đúng thứ tự này. Gọi $K$ là giao điểm thứ hai của đường tròn ngoại tiếp tam giác $BDF$ và cạnh $AB$. Gọi $L$ là giao điểm thứ hai của đường tròn ngoại tiếp tam giác $CGE$ và cạnh $CA$. Giả sử hai đường thẳng $FK$ và $GL$ phân biệt và cắt nhau tại $X$. Chứng minh rằng $X$ nằm trên đường thẳng $AO$.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/507/figures/hinh-14-imo2015-h3.svg' | relative_url }}" alt="Hình 3 minh họa lời giải Bài toán 6">
<figcaption>Hình 3.</figcaption>
</figure>

**Lời giải.** Giả sử $(BDF) \cap BC = \{B, Y\}$, $(CGE) \cap BC = \{C, Z\}$. Ta sẽ chứng minh $F, G, Y, Z$ cùng nằm trên một đường tròn có tâm nằm trên $OA$ thì khi đó theo bài toán 5, ta sẽ suy ra điều cần chứng minh. Thật vậy, trước hết các đường thẳng $BC, DE, FG$ là ba trục đẳng phương của các cặp đường tròn trong ba đường tròn $(\Gamma), (\Omega), (\omega)$ nên chúng đồng quy hoặc đôi một song song. Ở đây ta xét trường hợp chúng đồng quy tại $P$ và bỏ qua trường hợp đơn giản còn lại.

Ta có:

$$\begin{aligned}
(DE, DY) &\equiv (DE, DF) + (DF, DY) \equiv (GE, GF) + (BF, BY) \\
&\equiv (GE, GC) + (GC, GF) + (BF, BC) \\
&\equiv (ZE, ZC) + (GC, GF) + (GF, GC) \equiv (ZE, ZY) \pmod{\pi},
\end{aligned}$$

suy ra bốn điểm $F, G, Z, Y$ cùng nằm trên một đường tròn *(qua phép biến đổi góc định hướng tương ứng $D, E, Z, Y$ và tiếp theo dùng phương tích)*. Từ đó $\overline{PY} \cdot \overline{PZ} = \overline{PD} \cdot \overline{PE} = \overline{PF} \cdot \overline{PG}$, suy ra bốn điểm $F, G, Y, Z$ cùng nằm trên một đường tròn có tâm nằm trên đường trung trực của $FG$, tức là tâm nằm trên $AO$. Từ đây ta có điều phải chứng minh.

Từ bài toán này, chúng tôi đề xuất một bài toán tương tự như sau:

**Bài toán 7.** *Tam giác $ABC$ nội tiếp đường tròn $(\Omega)$ có tâm $O$ và một đường tròn $(\omega)$ đi qua $B, C$. Một đường tròn $(\Gamma)$ với tâm nằm trên đoạn $AO$ cắt $(\omega)$ tại $P$ và $Q$ sao cho $B, P, Q, C$ phân biệt và nằm trên $(\omega)$ theo đúng thứ tự này. Lấy các điểm $D, E$ trên cạnh $BC$ sao cho $\widehat{BPD} = \widehat{CQE}$. Giả sử $F, G$ là giao điểm của $(\Omega)$ và $(\Gamma)$ sao cho $A, F, B, C$ và $G$ nằm trên $(\Omega)$ theo đúng thứ tự này. Gọi $K$ là giao điểm thứ hai của đường tròn ngoại tiếp tam giác $BDF$ và cạnh $AB$. Gọi $L$ là giao điểm thứ hai của đường tròn ngoại tiếp tam giác $CGE$ và cạnh $CA$. Giả sử hai đường thẳng $FK$ và $GL$ phân biệt và cắt nhau tại $X$. Chứng minh rằng $X$ nằm trên đường thẳng $AO$.*

Các bạn hãy giải bài toán này và hãy tập sáng tạo ra nhiều bài toán hay khác.

*Kết luận.* Hai bài toán hình IMO này tuy không quá khó nhưng còn nhiều ý để khai thác và mở rộng. Vì khuôn khổ bài viết, xin tạm dừng tại đây và xin dành lại cho bạn đọc khai thác tiếp. Chúc các bạn thành công. Cuối cùng, tác giả xin chân thành cảm ơn thầy *Nguyễn Minh Hà* đã cho tác giả nhiều những nhận xét quan trọng rất hay cho bài viết này.

## Tài liệu tham khảo

1. Trang web `aops.com` (IMO 2015 Problem 3 & Problem 4).
2. Các trang web: `http://www.imo2015.org/`, `http://diendantoanhoc.net/`.
3. *Tài liệu giáo khoa chuyên toán hình học 10*, Đoàn Quỳnh (chủ biên), NXBGD Việt Nam, 2011.
4. Tạp chí *Toán học và Tuổi trẻ*.
