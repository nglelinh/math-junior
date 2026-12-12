---
layout: thtt_article
title: "Một số bài toán về tính chất của đa giác"
slug: 01-mot-so-bai-toan-ve-tinh-chat-cua-da-giac
section: "Dành cho Trung học Cơ sở"
author: "Vũ Hữu Chín (GV THCS Hồng Bàng, Hồng Bàng, TP. Hải Phòng)"
issue: 490
month: "04"
year: 2018
magazine_pages: "1–7"
pages: [3, 4, 5, 6, 7, 8, 9]
lang: vi
permalink: /thtt/490/01-mot-so-bai-toan-ve-tinh-chat-cua-da-giac/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/490/photos/header-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học Cơ sở">
</figure>

## 1. Các định nghĩa và tính chất cơ bản
- **Định nghĩa:** Đa giác $A_1 A_2 \dots A_n$ ($n \ge 3$) gồm $n$ đoạn thẳng mà bất kì hai đoạn nào có điểm chung cũng không cùng nằm trên một đường thẳng. Đa giác lồi luôn nằm về một phía của đường thẳng chứa bất kì cạnh nào của nó. Đa giác đều có tất cả các cạnh bằng nhau và các góc bằng nhau.
- **Tính chất:** Tổng các góc trong của đa giác $n$ cạnh là $(n - 2) \cdot 180^\circ$; mỗi góc trong của đa giác đều $n$ cạnh là $\dfrac{(n - 2)\cdot 180^\circ}{n}$; tổng các góc ngoài bằng $360^\circ$; số đường chéo là $\dfrac{n(n - 3)}{2}$.

## Dạng 1. Các bài toán tính số cạnh, góc của đa giác

**Bài toán 1.1.** Tính số cạnh của một đa giác biết: a) Tổng các góc trong bằng tổng các góc ngoài; b) Số đường chéo gấp đôi số cạnh; c) Tổng các góc trong trừ đi một góc bằng $2570^\circ$.  
*Lời giải.* a) $(n - 2)\cdot 180^\circ = 360^\circ \Leftrightarrow n = 4$. b) $\dfrac{n(n - 3)}{2} = 2n \Leftrightarrow n = 7$. c) $0^\circ < (n - 2)\cdot 180^\circ - 2570^\circ < 180^\circ \Leftrightarrow 16\dfrac{5}{18} < n < 17\dfrac{5}{18} \Rightarrow n = 17$.

**Bài toán 1.2.** Cho hai đa giác đều $D_1, D_2$ ($m, n$ cạnh). Tìm $m, n$ biết tỉ số mỗi góc trong là: a) $5 : 7$; b) $2 : 3$.  
*Lời giải.* a) $\dfrac{(n - 2)m}{(m - 2)n} = \dfrac{5}{7} \Leftrightarrow (m + 5)(7 - n) = 35$. Với $m + 5 > 7$ ta được $m = 30, n = 6$.  
b) $\dfrac{(n - 2)m}{(m - 2)n} = \dfrac{2}{3} \Leftrightarrow (m + 4)(6 - n) = 24$, cho các cặp $(n; m) \in \{(3; 4), (4; 8), (5; 20)\}$.

**Bài toán 1.3.** Tìm $n \in \mathbb{N}$ sao cho mặt phẳng có thể phủ kín bởi các đa giác đều bằng nhau có $n$ cạnh.  
*Lời giải.* Cần $360^\circ : \dfrac{(n - 2)\cdot 180^\circ}{n} \in \mathbb{Z}^+ \Leftrightarrow 2 + \dfrac{4}{n - 2} \in \mathbb{Z}^+ \Leftrightarrow n - 2 \in \{1; 2; 4\} \Leftrightarrow n \in \{3; 4; 6\}$.

**Bài toán 1.4.** Lục giác $ABCDEF$ có số đo các góc (theo độ) là số nguyên và $\widehat{A} - \widehat{B} = \widehat{B} - \widehat{C} = \widehat{C} - \widehat{D} = \widehat{D} - \widehat{E} = \widehat{E} - \widehat{F} = \alpha$. Tìm GTLN của $\widehat{A}$.  
*Lời giải.* $6\widehat{A} - 15\alpha = 720^\circ \Leftrightarrow 2\widehat{A} = 5\alpha + 240^\circ \Rightarrow 5 \mid \widehat{A}$. Do $\widehat{A} < 180^\circ$ nên $\widehat{A} \le 175^\circ$ (đạt được khi $\alpha = 22^\circ$).

**Bài toán 1.5.** Có bao nhiêu giá trị $n \ge 3$ để mỗi góc trong đa giác đều $n$ cạnh là số tự nhiên?  
*Lời giải.* $180 - \dfrac{360}{n} \in \mathbb{N} \Leftrightarrow n \mid 360 = 2^3 \cdot 3^2 \cdot 5$. Số ước dương của $360$ là $24$, loại $n = 1, 2$, còn $22$ giá trị.

## Dạng 2. Các bài toán tính toán, chứng minh đối với lục giác

**Bài toán 2.1.** Cho lục giác đều $ABCDEF$. Gọi $H, I, K$ là trung điểm $BC, DE, AF$. a) Chứng minh $\triangle HIK$ đều. b) Cho $AB = 2\text{ cm}$, tính $S_{\triangle HIK}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/490/figures/hinh-01-01.svg' | relative_url }}" alt="Hình minh họa Bài toán 2.1">
</figure>

*Lời giải.* a) $\triangle HBA = \triangle HCD \Rightarrow HA = HD$, $\widehat{HAK} = \widehat{HDI} \Rightarrow \triangle HAK = \triangle HDI \Rightarrow HK = HI$. Tương tự $HI = IK \Rightarrow \triangle HIK$ đều. b) Với $a = 2\text{ cm}$, $HI = \dfrac{3a}{2} = 3\text{ cm}$, $S_{\triangle HIK} = \dfrac{9\sqrt{3}a^2}{16} = \dfrac{9\sqrt{3}}{4}\text{ cm}^2$.

**Bài toán 2.2.** Lục giác đều $ABCDEF$ tâm $O$, $M, N$ là trung điểm $CD, DE$, $I = AM \cap BN$. Tính $\widehat{AIB}$ và $\widehat{OID}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/490/figures/hinh-01-02.svg' | relative_url }}" alt="Hình minh họa Bài toán 2.2">
</figure>

*Lời giải.* a) $\triangle ADM = \triangle BEN \Rightarrow \widehat{DAM} = \widehat{EBN} \Rightarrow \widehat{AIB} = \widehat{AOB} = 60^\circ$. b) Hạ $OG \perp AM, OH \perp BN$ suy ra $OG = OH \Rightarrow OI$ là phân giác $\widehat{AIN}$. Tương tự $ID$ là phân giác $\widehat{MIN}$, suy ra $\widehat{OID} = 90^\circ$.

**Bài toán 2.3.** Lục giác $ABCDEF$ có $\widehat{A} = \widehat{C} = \widehat{E}$ và $AB = BC, CD = DE, EF = FA$. Chứng minh tồn tại điểm $I$ cách đều $6$ cạnh.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/490/figures/hinh-01-03.svg' | relative_url }}" alt="Hình minh họa Bài toán 2.3">
</figure>

*Lời giải.* Gọi $I$ là tâm ngoại tiếp $\triangle ACE$. Do $AB = BC$ nên $B$ thuộc trung trực $AC$, suy ra $\widehat{IBA} = \widehat{IBC}$, nên $I$ cách đều $AB, BC$ (tương tự với $CD, DE$ và $EF, FA$). Lại từ $\widehat{A} = \widehat{C} = \widehat{E}$ và các tam giác cân $IAC, ICE, IAE$ suy ra $\widehat{IAF} = \widehat{ICD} = \widehat{IAB} = \widehat{ICB} = \widehat{IEF} = \widehat{IED}$, nên $I$ cách đều cả $6$ cạnh.

**Bài toán 2.4.** Lục giác $ABCDEF$ có $\widehat{B} = \widehat{D} = \widehat{F}$, $AB = BC, CD = DE, EF = FA$. $K$ đối xứng với $F$ qua $AE$. Chứng minh $BCDK$ là hình bình hành.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/490/figures/hinh-01-04.svg' | relative_url }}" alt="Hình minh họa Bài toán 2.4">
</figure>

*Lời giải.* $\triangle ABC \sim \triangle AFE = \triangle AKE \Rightarrow \dfrac{AC}{AE} = \dfrac{AB}{AK}$ và $\widehat{BAK} = \widehat{CAE} \Rightarrow \triangle BAK \sim \triangle CAE$. Tương tự $\triangle DKE \sim \triangle CAE \Rightarrow \triangle BAK \sim \triangle DKE$ với tỉ số $\dfrac{AK}{KE} = 1$, suy ra $BC = DK$. Tương tự $CD = BK$, nên $BCDK$ là hình bình hành.

**Bài toán 2.5.** Lục giác $ABCDEF$ có các cạnh đối song song và khoảng cách giữa các cặp cạnh đối bằng nhau. a) Cho $\widehat{FAB} = \widehat{CDE} = 90^\circ$, tính góc giữa $BE$ và $CF$. b) Chứng minh trung trực của $AD, BE, CF$ đồng quy.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/490/figures/hinh-01-05.svg' | relative_url }}" alt="Hình minh họa Bài toán 2.5">
</figure>

*Lời giải.* a) Kéo dài $AB, DE, AF, CD$ tạo hình vuông $AIDK$; các đường chéo chính là phân giác các góc của lục giác. Trong $\triangle IBC$ vuông tại $I$, $BP, CP$ là phân giác ngoài nên $\widehat{BPC} = 45^\circ$. b) $IP$ là phân giác trong $\widehat{BIC}$ đồng thời là trung trực của $AD$ và chứa đường cao $\triangle PQR$ (tạo bởi $AD, BE, CF$). Tương tự trung trực của $BE, CF$ chứa hai đường cao còn lại của $\triangle PQR$, nên đồng quy.

**Bài toán 2.6.** Cho lục giác $ABCDEF$. Gọi $M, S, N, Q, P, R$ thứ tự là trung điểm $AB, BC, CD, DE, EF, FA$. Chứng minh trọng tâm của hai tam giác $MNP$ và $SQR$ là trùng nhau.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/490/figures/hinh-01-06.svg' | relative_url }}" alt="Hình minh họa Bài toán 2.6">
</figure>

*Lời giải.* Gọi $PI$ là đường trung tuyến của $\triangle MNP$, $SK$ là đường trung tuyến của $\triangle SQR$, $O$ là trung điểm $AD$. Ta có $OM$ là đường trung bình $\triangle ABD$, $SN$ là đường trung bình $\triangle BCD$, suy ra $OM = SN, OM \parallel SN \Rightarrow OMSN$ là hình bình hành $\Rightarrow S, I, O$ thẳng hàng, $SI = OI$. Chứng minh tương tự $ORPQ$ là hình bình hành và $P, O, K$ thẳng hàng, $PK = OK$. Xét $\triangle OPS$ có $SK, PI$ là đường trung tuyến cắt nhau tại $G$, suy ra $GI = \dfrac{1}{3}PI, GK = \dfrac{1}{3}SK$. Do đó $G$ đồng thời là trọng tâm $\triangle MNP$ và $\triangle SRQ$.

*Nhận xét.* Đối với lục giác bất kì, trọng tâm của hai tam giác thỏa mãn bài toán luôn trùng nhau.

**Bài toán 2.7.** Chứng minh nếu một lục giác lồi có các đường chéo chính nối các cặp đỉnh đối diện chia lục giác thành hai phần có diện tích bằng nhau thì ba đường chéo đó đồng quy.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/490/figures/hinh-01-07.svg' | relative_url }}" alt="Hình minh họa Bài toán 2.7">
</figure>

*Lời giải.* Gọi lục giác $ABCDEF$ có các đường chéo chính là $AD, BE, CF$. Gọi $H = AD \cap CF$. Ta có $S_{ADEF} = S_{CDEF} = \dfrac{1}{2} S_{ABCDEF} \Rightarrow S_{ADF} = S_{CDF} \Rightarrow AC \parallel DF$. Chứng minh tương tự $BF \parallel CE, AE \parallel BD$. Gọi $I, K$ thứ tự là trung điểm của $DF, AC$, ta có $K, H, I$ thẳng hàng và
$$\frac{HI}{HK} = \frac{FI}{CK} = \frac{FD}{AC}. \tag{1}$$
Do $K, I$ lần lượt là trung điểm $AC, FD$ nên $S_{KIDC} = \dfrac{1}{2}S_{ACDF}$, $S_{EID} = \dfrac{1}{2}S_{DEF}$, $S_{BKC} = \dfrac{1}{2}S_{ABC} \Rightarrow S_{KIDC} + S_{EID} + S_{KBC} = \dfrac{1}{2}S_{ABCDEF}$. Mà $S_{BCDE} = \dfrac{1}{2}S_{ABCDEF}$ nên $S_{BCDE} = S_{KIDC} + S_{EID} + S_{KBC}$. Gọi $H' = BE \cap KI$ thì $S_{BKH'} = S_{EIH'}$, suy ra $BI \parallel EK$, mà $KC \parallel IF, BF \parallel CE \Rightarrow \triangle EKC \sim \triangle BIF \Rightarrow \dfrac{BI}{KE} = \dfrac{IF}{KC} = \dfrac{FD}{AC}$, mặt khác $BI \parallel KE$ nên
$$\frac{BI}{KE} = \frac{H'I}{H'K} \Rightarrow \frac{FD}{AC} = \frac{H'I}{H'K}. \tag{2}$$
Từ (1) và (2) suy ra $\dfrac{HI}{HK} = \dfrac{H'I}{H'K} \Rightarrow H \equiv H'$. Vậy $AD, BE, CF$ đồng quy.

**Bài toán 2.8.** Chứng minh trong một lục giác lồi, nếu mỗi một trong ba đoạn thẳng nối trung điểm của các cặp cạnh đối diện chia lục giác thành hai phần có diện tích bằng nhau thì ba đoạn thẳng đó đồng quy.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/490/figures/hinh-01-08.svg' | relative_url }}" alt="Hình minh họa Bài toán 2.8">
</figure>

*Lời giải.* Giả sử lục giác là $ABCDEF$. Gọi $A_1, B_1, C_1, D_1, E_1, F_1$ thứ tự là trung điểm của $AB, BC, CD, DE, EF, FA$. Gọi $O = B_1E_1 \cap C_1F_1$. Đặt $S_{AOA_1} = S_{BOA_1} = a$, $S_{BOB_1} = S_{COB_1} = b$, $S_{COC_1} = S_{DOC_1} = c$, $S_{DOD_1} = S_{EOD_1} = d$, $S_{EOE_1} = S_{FOE_1} = e$, $S_{FOF_1} = S_{AOF_1} = f$. Do $B_1E_1$ và $C_1F_1$ chia diện tích lục giác thành hai phần bằng nhau nên $S_{F_1OE_1F} = S_{CB_1OC_1} \Rightarrow e + f = b + c \Rightarrow 2(e + f) = 2(b + c) \Rightarrow S_{AOEF} = S_{BODC} \Rightarrow S_{AOEF} + a + d = S_{BODC} + a + d \Rightarrow S_{A_1OD_1DCB} = S_{A_1OD_1EFA} = \dfrac{1}{2}S_{ABCDEF} \Rightarrow S_{A_1OD_1} = 0$, nên $O$ thuộc đoạn thẳng $A_1D_1$. Vậy $A_1D_1, B_1E_1, C_1F_1$ đồng quy.

**Bài toán 2.9.** Nối một điểm $P$ nằm trong một lục giác đều có cạnh $1$ với các đỉnh của lục giác đó, ta được sáu tam giác. Chứng minh rằng trong số sáu tam giác ấy tồn tại hai tam giác mà mỗi cạnh không nhỏ hơn $1$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/490/figures/hinh-01-09.svg' | relative_url }}" alt="Hình minh họa Bài toán 2.9">
</figure>

*Lời giải.* Gọi $O$ là tâm lục giác đều $ABCDEF$. Nếu $P \equiv O$ thì bài toán được chứng minh. Xét $P$ không trùng $O$; giả sử $O$ nằm trong (hoặc trên biên) $\triangle PAB$. Ta có $\widehat{PAB} \ge 60^\circ, \widehat{PBA} \ge 60^\circ$ nên $\widehat{APB} \le 60^\circ$, do đó $PA \ge AB = 1, PB \ge AB = 1$, suy ra $\triangle PAB$ có các cạnh không nhỏ hơn $1$. Xét hai tam giác $PAF, PBC$, có $PC + PF \ge CF = 2$, nên trong hai đoạn thẳng $PC, PF$ tồn tại một đoạn không nhỏ hơn $1$, giả sử $PC \ge 1$. Thế thì $\triangle PBC$ có các cạnh không nhỏ hơn $1$. Vậy tồn tại hai tam giác thỏa mãn đề bài.

**Bài toán 2.10.** Trong lục giác lồi $ABCDEF$ các đường chéo $AD, BE, CF$ đều có độ dài lớn hơn $2$. Chứng minh rằng tìm được một cạnh của lục giác có độ dài lớn hơn $1$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/490/figures/hinh-01-10.svg' | relative_url }}" alt="Hình minh họa Bài toán 2.10">
</figure>

*Lời giải.* Xét $\triangle ACE$, trong tam giác tồn tại một góc lớn hơn hoặc bằng $60^\circ$, giả sử $\widehat{CAE} \ge 60^\circ$. Tia $AD$ nằm giữa hai tia $AC, AE$, mà $\widehat{DAC} + \widehat{DAE} \ge 60^\circ$ nên $\widehat{DAC} \ge 30^\circ$ hoặc $\widehat{DAE} \ge 30^\circ$. Giả sử $\widehat{DAC} \ge 30^\circ$, kẻ $DH \perp AC$ thì $DH \ge \dfrac{AD}{2} > \dfrac{2}{2} = 1$. Vì $CD > DH > 1$ nên $CD > 1$. Vậy tồn tại một cạnh của lục giác lớn hơn $1$.

## DẠNG 3. CÁC BÀI TOÁN TÍNH TOÁN, CHỨNG MINH ĐỐI VỚI NGŨ GIÁC, ĐA GIÁC 7 CẠNH, 8 CẠNH, ...

**Bài toán 3.1.** Cho ngũ giác đều $ABCDE$ có các đường chéo $AC$ và $BE$ cắt nhau ở $K$. Chứng minh rằng $CKED$ là hình thoi.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/490/figures/hinh-01-11.svg' | relative_url }}" alt="Hình minh họa Bài toán 3.1">
</figure>

*Lời giải.* Số đo góc của ngũ giác đều bằng $\dfrac{(5 - 2)\cdot 180^\circ}{5} = 108^\circ$. $\triangle ABC$ cân ở $B$, $\widehat{ABC} = 108^\circ$ nên $\widehat{A_1} = \widehat{C_1} = 36^\circ$. Do đó $\widehat{A_2} = \widehat{C_2} = 108^\circ - 36^\circ = 72^\circ$. Ta có $\widehat{C_2} + \widehat{D} = 72^\circ + 108^\circ = 180^\circ$, suy ra $AC \parallel DE$. Tương tự $BE \parallel CD \Rightarrow CKED$ là hình bình hành. Mà $CD = DE$ nên $CKED$ là hình thoi.

**Bài toán 3.2.** Chứng minh rằng ngũ giác có năm cạnh bằng nhau và ba góc liên tiếp bằng nhau là ngũ giác đều.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/490/figures/hinh-01-12.svg' | relative_url }}" alt="Hình minh họa Bài toán 3.2">
</figure>

*Lời giải.* Xét ngũ giác $ABCDE$ có $AB = BC = CD = DE = EA$ và $\widehat{A} = \widehat{B} = \widehat{C}$. Xét tứ giác $ABCD$ có $\widehat{B} = \widehat{C}, AB = BC = CD \Rightarrow \triangle BAC = \triangle CBD$. Gọi $K = AC \cap BD$ thì $\triangle KBC$ cân tại $K$, suy ra $\triangle KAD$ cân tại $K$, nên $\widehat{KDA} = \widehat{KBC}$. Từ đó $AD \parallel BC$ nên $ABCD$ là hình thang cân, do đó $\widehat{BAD} = \widehat{CDA} \Rightarrow \widehat{BAE} = \widehat{CDE}$. Chứng minh tương tự với tứ giác $ABCE$, ta được $\widehat{BCD} = \widehat{AED}$. Vậy ngũ giác $ABCDE$ có các góc bằng nhau và các cạnh bằng nhau nên là ngũ giác đều.

**Bài toán 3.3.** Chứng minh rằng trong đa giác đều $9$ cạnh, hiệu giữa đường chéo lớn nhất và đường chéo nhỏ nhất bằng cạnh của nó.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/490/figures/hinh-01-13.svg' | relative_url }}" alt="Hình minh họa Bài toán 3.3">
</figure>

*Lời giải.* Giả sử đa giác đều $9$ cạnh là $ABCDEFGMN$, đường chéo lớn nhất là $AE$, đường chéo nhỏ nhất là $BD$. Dễ chứng minh $ABDE$ là hình thang cân. Kẻ $BH \perp AE, DK \perp AE$ thì $BDKH$ là hình chữ nhật. Vì $\widehat{ABC} = 140^\circ$ nên $\widehat{ABH} = 30^\circ$. Ta có $AH = EK = \dfrac{AB}{2}$. Vậy
$$AE - BD = AE - HK = AH + KE = AB.$$

**Bài toán 3.4.** Một bát giác lồi có các góc bằng nhau, độ dài các cạnh là các số nguyên. Chứng minh rằng các cạnh đối của bát giác bằng nhau.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/490/figures/hinh-01-14.svg' | relative_url }}" alt="Hình minh họa Bài toán 3.4">
</figure>

*Lời giải.* Gọi bát giác đã cho là $ABCDEFGH$, kí hiệu độ dài các cạnh $a, b, c, d, e, f, g, h$ theo hình vẽ. Mỗi góc trong của bát giác bằng $\dfrac{(8 - 2)\cdot 180^\circ}{8} = 135^\circ$, các góc ngoài bằng $45^\circ$. Kéo dài các cạnh $AB, CD, EF, GH$ tạo thành hình chữ nhật $IKMN$. Ta có các cạnh đối của bát giác song song. Do $IK = MN$ nên
$$\frac{h}{\sqrt{2}} + a + \frac{b}{\sqrt{2}} = \frac{f}{\sqrt{2}} + e + \frac{d}{\sqrt{2}} \Rightarrow e - a = \frac{h + b - f - d}{\sqrt{2}}.$$
Vì $h, b, f, d$ là các số nguyên dương và $e - a$ là số nguyên suy ra $e - a = 0 \Rightarrow a = e$. Chứng minh tương tự có $c = g, b = f, d = h$.

**Bài toán 3.5.** Kẻ tất cả các đường chéo của một đa giác lồi $7$ cạnh. Biết rằng không có ba đường chéo nào đồng quy. Có bao nhiêu giao điểm của hai đường chéo nằm trong đa giác?

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/490/figures/hinh-01-15.svg' | relative_url }}" alt="Hình minh họa Bài toán 3.5">
</figure>

*Lời giải.* Mỗi giao điểm của hai đường chéo tương ứng duy nhất với một tứ giác lồi có các đỉnh là các đỉnh của đa giác (điểm $M$ ứng với tứ giác $ABCD$, điểm $N$ ứng với tứ giác $ABCE$, điểm $P$ ứng với tứ giác $ABDE$). Số tứ giác tạo thành bằng $C_7^4 = \dfrac{7 \cdot 6 \cdot 5 \cdot 4}{4!} = 35$. Vậy số giao điểm là $35$ giao điểm.

## BÀI TẬP

1. Một đa giác lồi có nhiều nhất là bao nhiêu góc nhọn?
2. Gọi $x, y$ lần lượt là số đo mỗi góc trong đa giác đều $T_1, T_2$. Tìm số cạnh của $T_1, T_2$, biết $5x - 7y = 0$.
3. Chứng minh rằng trong một lục giác lồi, trung bình cộng của các cạnh nhỏ hơn trung bình cộng của các đường chéo.
4. Cho lục giác đều có cạnh bằng $1$ và một điểm $M$ nằm trong lục giác. Nối $M$ với các đỉnh của lục giác, ta được sáu tam giác.
   a) Chứng minh tổng chu vi của sáu tam giác ấy lớn hơn hoặc bằng $18$.
   b) Điểm $M$ ở vị trí nào thì tổng các khoảng cách từ $M$ đến các đỉnh của lục giác có giá trị nhỏ nhất?
5. Cho lục giác lồi. Chứng minh rằng tồn tại hai đường chéo của lục giác hoặc song song hoặc tạo với nhau một góc không quá $20^\circ$.
6. Chứng minh rằng trong một ngũ giác lồi, chu vi nhỏ hơn tổng các đường chéo.
7. Cho đa giác lồi $7$ cạnh. Kẻ tất cả các đường chéo của đa giác. Biết rằng không có ba đường chéo nào đồng quy. Hỏi các đường chéo chia đa giác thành bao nhiêu phần?
8. Cho một đa giác lồi $P$ có $2008$ cạnh. Hãy tính:
   a) Số các đường chéo của đa giác $P$.
   b) Số các tứ giác lồi có đỉnh là các đỉnh của đa giác $P$.
   c) Biết rằng ba đường chéo của đa giác $P$ không cùng đi qua một đỉnh thì không đồng quy, hãy tính số giao điểm (không phải là đỉnh) của các đường chéo của đa giác $P$.
