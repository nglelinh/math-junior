---
layout: thtt_article
title: "Về một bài toán hình học trong kì thi IMO 2012"
slug: "08-ve-mot-bai-toan-hinh-hoc-trong-ki-thi-imo-2012"
section: "Nhiều cách giải cho một bài toán"
author: "Hoàng Minh Quân (GV THPT Ngọc Tảo, Hà Nội)"
issue: 423
month: "09"
year: 2012
magazine_pages: "12–13"
pages: "12–13"
lang: vi
permalink: /thtt/423/08-ve-mot-bai-toan-hinh-hoc-trong-ki-thi-imo-2012/
---

Trong Kì thi IMO lần thứ 53 vừa diễn ra tháng 7/2012 ở Argentina có một bài toán hình học ở ngày thi thứ nhất với nội dung như sau.

**BÀI TOÁN (IMO 2012).** *Cho tam giác $ABC$ và điểm $J$ là tâm đường tròn bàng tiếp trong góc $A$ của tam giác. Đường tròn này tiếp xúc với $AB, AC, BC$ tại $K, L, M$ theo thứ tự. $LM$ cắt $BJ$ tại $F$, $KM$ cắt $CJ$ tại $G$. Gọi $S, T$ lần lượt là giao điểm của $AF, AG$ với $BC$. Chứng minh rằng $M$ là trung điểm của đoạn $ST$.*

Để giải bài toán này, chúng ta có nhiều ý tưởng tiếp cận khác nhau. Mỗi ý tưởng cho chúng ta một lời giải riêng. Sau đây chúng tôi xin trình bày một số lời giải cho bài toán này.

---

### Lời giải 1 *(Chứng minh trực tiếp, Hình 1)*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/423/figures/fig-06-imo2012-h1.svg' | relative_url }}" alt="Hình 1 — Bài toán hình học IMO 2012">
  <figcaption>Hình 1</figcaption>
</figure>

Ta có $CJ \perp ML$ nên

$$\widehat{JFL} = 90^\circ - \widehat{BJC} = 90^\circ - \left(90^\circ - \frac{\widehat{BAC}}{2}\right) = \frac{\widehat{BAC}}{2},$$

suy ra $\widehat{JFL} = \widehat{JAL}$.

Từ đó $AFJL$ là tứ giác nội tiếp, mà $JL \perp AL$ nên $JF \perp AF$.

Tam giác $SBA$ có $BF$ là đường phân giác đồng thời là đường cao (vì $JF \perp AF$) nên tam giác $SBA$ cân tại đỉnh $B$. Suy ra $BA = BS$.

Tương tự, tam giác $ATC$ cân tại đỉnh $C$. Suy ra $CA = CT$. *(Bản in gốc ghi nhầm $CA = CS$).*

Mặt khác, ta có $AK = AL$, $BK = BM$, $CL = CM$ (tính chất tiếp tuyến) nên $AB + BK = AC + CL$, suy ra $AB + BM = AC + CM$.

Do đó

$$SM = SB + BM = AB + BM = AC + CM = CT + CM = MT.$$

Tức là $M$ là trung điểm của đoạn $ST$. $\blacksquare$

---

### Lời giải 2

**Ý tưởng.** Do $JM \perp ST$ nên để chứng minh $M$ là trung điểm $ST$ ta cần chứng minh tam giác $JST$ cân ở $J$ *(Hình 1)*.

Chứng minh tứ giác $AFJL$ nội tiếp như Lời giải 1, mà $JL \perp AL$ nên $JF \perp AF$.

Từ đó $\widehat{SFJ} = \widehat{SMJ} = 90^\circ$, nên tứ giác $SFMJ$ nội tiếp, suy ra

$$\widehat{MSJ} = \widehat{JFM} = \widehat{JAL} = \frac{\widehat{BAC}}{2}.$$

Tương tự ta có $\widehat{MTJ} = \widehat{JAK} = \dfrac{\widehat{BAC}}{2}$.

Vậy $\widehat{MSJ} = \widehat{MTJ}$, mà $JM \perp ST$ nên tam giác $JST$ cân tại $J$. Suy ra $M$ là trung điểm của đoạn $ST$.

---

### Lời giải 3

**Ý tưởng.** Để chứng minh $M$ là trung điểm $ST$ ta chứng minh $MG$ là đường trung bình của tam giác $TAS$ *(Hình 1)*.

Ta vẫn có $\widehat{JGK} = \widehat{JAK} = \dfrac{\widehat{BAC}}{2}$, nên tứ giác $AKJG$ nội tiếp mà $JK \perp AK \Rightarrow JG \perp AG$.

Xét tam giác $TCA$ có $CG$ là đường phân giác đồng thời là đường cao nên tam giác $TCA$ cân tại đỉnh $C$. Từ đó ta có $GA = GT$.

Tương tự ta có tứ giác $AFJL$ nội tiếp, mà $JL \perp AL \Rightarrow JF \perp AF$. Mặt khác, dễ thấy $JF \perp GM$ nên $AF \parallel GM$.

Xét tam giác $AST$ có $GA = GT$, $AF \parallel GM$. Suy ra $MS = MT$ (đpcm).

---

### Lời giải 4

**Ý tưởng.** Dựa vào tính chất tiếp tuyến của đường tròn và định lí Menelaus *(Hình 2)*.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/423/figures/fig-07-imo2012-h2.svg' | relative_url }}" alt="Hình 2 — Bài toán hình học IMO 2012">
  <figcaption>Hình 2</figcaption>
</figure>

Ta có $JF \perp GM$ và $JG \perp FL$, suy ra tam giác $JFG$ nhận $M$ là trực tâm nên $JM \perp FG$. Mặt khác, đường tròn tâm $J$ tiếp xúc với cạnh $BC$ tại $M$ nên $JM \perp BC$, do đó $FG \parallel BC$.

Theo định lí Thales ta có

$$\frac{AG}{GT} = \frac{AF}{FS}. \tag{1}$$

Áp dụng định lí Menelaus cho tam giác $ABT$ với cát tuyến $GMK$ và tam giác $ASC$ với cát tuyến $FML$ ta có

$$\frac{AG}{GT} \cdot \frac{TM}{BM} \cdot \frac{BK}{AK} = 1; \qquad \frac{AF}{FS} \cdot \frac{SM}{CM} \cdot \frac{CL}{AL} = 1. \tag{2}$$

Từ (1) và (2) và $BM = BK$, $CM = CL$, $AK = AL$ ta suy ra $\dfrac{TM}{AK} = \dfrac{SM}{AL}$. Mà $AK = AL$ nên $TM = SM$. Vậy $M$ là trung điểm của đoạn $ST$. $\blacksquare$

---

### Lời giải 5

Vẫn là dựa vào ý tưởng chứng minh $MG$ là đường trung bình tam giác $TAS$ nhưng cách tiếp cận ban đầu dựa vào định lí đảo Pascal *(Hình 2)*.

Do $AJ$ là đường phân giác trong góc $\widehat{BAC}$ nên $\widehat{JGK} = \widehat{JAK} = \dfrac{\widehat{BAC}}{2}$. Suy ra tứ giác $AKJG$ nội tiếp được một đường tròn.

Xét lục giác $AFKJLG$ có $AK \cap FJ = B$, $FL \cap KG = M$, $AL \cap JG = C$, mà $B, M, C$ thẳng hàng, nên theo định lí Pascal đảo thì lục giác $AFKJLG$ nội tiếp trong một đường tròn.

Từ đó $\widehat{KAF} = \widehat{KGF} = \widehat{KJB} = \widehat{AKM} \Rightarrow MG \parallel AF \quad (1)$.

Tam giác $TCA$ có $CG$ là đường phân giác đồng thời là đường cao (vì $JG \perp AG$) nên tam giác $TCA$ cân tại đỉnh $C$. Vậy $G$ là trung điểm của $TA$ (2).

Từ (1) và (2) ta thấy $MG$ là đường trung bình tam giác $TAS$, do đó $M$ là trung điểm của đoạn $ST$. $\blacksquare$

---

### Sách mới: Tuyển chọn theo chuyên đề Toán học và Tuổi trẻ (Quyển 6)

Cuốn sách được biên soạn tiếp nối bộ **Tuyển chọn theo chuyên đề Toán học và Tuổi trẻ** (Quyển 1 đến Quyển 5) gồm các bài viết chọn lọc đã đăng trên Tạp chí THTT chủ yếu từ năm 2000 đến 2008. Sách gồm 5 chương:

- Chương 1. Giải một số dạng phương trình
- Chương 2. Một số cách chứng minh bất đẳng thức đại số
- Chương 3. Quan hệ giữa các yếu tố trong tam giác
- Chương 4. Chuyên đề về số $\pi$
- Chương 5. Cuộc sống với toán học

Sách dày 224 trang, khổ $19 \times 26{,}5\,\text{cm}$. Giá bìa: 45.000 đồng.
