---
layout: thtt_article
title: "Sử dụng phần mềm Geogebra trong chứng minh một số định lý hình học bằng phương pháp biến đổi giữ nguyên diện tích"
slug: "su-dung-geogebra-chung-minh-dinh-ly-hinh-hoc-bien-doi-dien-tich"
section: "Diễn đàn dạy học toán"
author: "Nguyễn Hoàng Vũ (Hà Nội), Hà Minh Thu (SV Đại học Thủ đô Hà Nội)"
issue: 564
month: 6
year: 2024
magazine_pages: "12–18"
pages: "12–18"
lang: vi
permalink: /thtt/564/su-dung-geogebra-chung-minh-dinh-ly-hinh-hoc-bien-doi-dien-tich/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/564/photos/sec-dien-dan.webp' | relative_url }}" alt="Chuyên mục Diễn đàn dạy học toán">
</figure>

### 1. MỞ ĐẦU

Phương pháp biến đổi giữ nguyên diện tích là một phương pháp thú vị dùng để chứng minh các định lý toán học, tuy nhiên đây không phải là một phép biến đổi dễ hình dung. Hiện nay, việc ứng dụng công nghệ thông tin trong giảng dạy hình học động đã trở nên ngày càng phổ biến, cho phép minh họa trực quan nhiều phép biến hình khi chứng minh. Trong bài viết này chúng tôi trình bày về cách sử dụng phần mềm GeoGebra để minh họa trực quan cách chứng minh một số định lý hình học bằng phương pháp biến đổi diện tích.

### 2. PHÉP BIẾN ĐỔI GIỮ NGUYÊN DIỆN TÍCH

Phép biến đổi này có một số dạng khác nhau tương ứng với các mệnh đề dưới đây trong cuốn *Cơ sở* của Euclid.

#### 2.1. Euclid – Mệnh đề I.35
*Các hình bình hành có chung một đáy và nằm giữa hai đường thẳng song song thì có diện tích bằng nhau [1].*

Xét hai hình bình hành $ABCD$ và $BCEF$ có cạnh đáy $BC$ chung và nằm giữa cặp đường thẳng song song $AF$ và $BC$ *(h.1)*. Khi đó $S_{ABCD} = S_{BCEF}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/564/figures/fig-04-1.svg' | relative_url }}" alt="Hình 1 — Euclid Mệnh đề I.35: Hai hình bình hành ABCD và BCEF chung đáy BC">
  <figcaption>Hình 1</figcaption>
</figure>

**Chứng minh.** Dễ thấy hai hình bình hành $ABCD$ và $EFBC$ có chung đáy $BC$ và đường cao tương ứng với đáy này đều bằng nhau.

**Biểu diễn trực quan bằng GeoGebra:**
- *Bước 1:* Vẽ đoạn thẳng $BC$ và $d \parallel BC$.
- *Bước 2:* Dựng hai hình bình hành $ADCB$ và $EFCB$ với $A, D, E, F \in d$.
- *Bước 3:* Tạo tham số dịch chuyển `s = Slider(0, 1)`.
- *Bước 4:* Di chuyển $A, D$: `A' = Translate(A, s * Vector(A, E))`, `D' = Translate(D, s * Vector(A, E))`.
- *Bước 5:* Vẽ đa giác `Polygon(B, A', D', C)`. Khi thanh trượt $s$ thay đổi từ $0$ đến $1$, hình bình hành $A'BCD'$ trượt liên tục và luôn có diện tích bằng $S_{ABCD}$.

#### 2.2. Euclid – Mệnh đề I.37
*Các tam giác có chung đáy và nằm giữa hai đường thẳng song song thì có diện tích bằng nhau [1].*

Hai tam giác $ABC$ và $DBC$ có cạnh đáy $BC$ chung và nằm giữa cặp đường thẳng song song $AD$ và $BC$ *(h.3)*. Khi đó $S_{ABC} = S_{BCD}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/564/figures/fig-04-2.svg' | relative_url }}" alt="Hình 3 — Euclid Mệnh đề I.37: Hai tam giác ABC và DBC chung đáy BC">
  <figcaption>Hình 3</figcaption>
</figure>

**Biểu diễn trực quan bằng GeoGebra:** Vẽ $BC$ và $d \parallel BC$; chọn $A, D \in d$; tạo `s = Slider(0, 1)`; `A' = Translate(A, s * Vector(A, D))`; vẽ `Polygon(A', B, C)`.

#### 2.3. Euclid – Mệnh đề I.41
*Nếu hình bình hành có chung đáy với một tam giác, và các hình này cùng nằm giữa hai đường thẳng song song thì hình bình hành sẽ có diện tích gấp đôi diện tích hình tam giác [1].*

Cho hình bình hành $ABCD$ có chung đáy $BC$ với tam giác $EBC$, cùng nằm giữa $BC \parallel AE$ *(h.5)*. Khi đó $S_{ABCD} = 2S_{BCE}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/564/figures/fig-04-3.svg' | relative_url }}" alt="Hình 5 — Euclid Mệnh đề I.41: Hình bình hành ABCD và tam giác EBC">
  <figcaption>Hình 5</figcaption>
</figure>

**Biểu diễn trực quan bằng GeoGebra:** Vẽ $BC$ và $d \parallel BC$; dựng $ADCB$ với $A, D \in d$; tạo `s = Slider(0, 1)`; chọn $E \in d$, `A' = Translate(D, s * Vector(D, E))`; vẽ `Polygon(B, A', C)`.

### 3. CHỨNG MINH TRỰC QUAN MỘT SỐ ĐỊNH LÝ TRONG GEOGEBRA

#### 3.1. Định lý Pappus ([2], Chứng minh 77)
*Cho tam giác $ABC$ bất kì. Dựng các hình bình hành $ABDE$ và $ACFG$ bên ngoài tam giác $ABC$. $H$ là giao điểm của $DE$ và $FG$. Bên ngoài tam giác $ABC$ dựng hình bình hành $BCMN$ sao cho $CM$ song song và bằng với $AH$. Khi đó:*
$$S_{ABDE} + S_{ACFG} = S_{BCMN}.$$

Gọi giao điểm của $AH$ và $MN$ là $P$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/564/photos/photo-04-pappus.webp' | relative_url }}" alt="Minh họa định lý Pappus bằng GeoGebra với 3 thanh trượt s1, s2, s3">
  <figcaption>Minh họa định lý Pappus bằng GeoGebra</figcaption>
</figure>

**Chứng minh trực quan bằng GeoGebra:**
- *Bước 1:* Tạo thanh trượt `s1 = Slider(0, 1)` và tịnh tiến $E, D$ theo vectơ $\overrightarrow{EH}$: `E' = Translate(E, s1 * Vector(E, H))`, `D' = Translate(D, s1 * Vector(E, H))`.
- *Bước 2:* Tạo thanh trượt `s2 = Slider(0, 1)` và tịnh tiến $A, E'$ theo vectơ $\overrightarrow{AP}$: `A' = Translate(A, s2 * Vector(A, P))`, `E'' = Translate(E', s2 * Vector(A, P))`.
- *Bước 3:* Tạo thanh trượt `s3 = Slider(0, 1)` và tịnh tiến $B, D'$ theo vectơ $\overrightarrow{BN}$: `B' = Translate(B, s3 * Vector(B, N))`, `D'' = Translate(D', s3 * Vector(B, N))`.
- *Bước 4:* Vẽ hình bình hành `Polygon(A', B', D'', E'')`. Làm tương tự cho hình bình hành $ACFG$.

Lần lượt trượt $s_1, s_2, s_3$ từ $0$ đến $1$, hai hình bình hành $ABDE$ và $ACFG$ biến đổi bảo toàn diện tích và ghép khít thành hình bình hành $BCMN$.

#### 3.2. Chứng minh định lí Pythagore của Hazard
Để chứng minh định lí Pythagore, W. Hazard chứng minh định lí tổng quát sau [2]:

*Cho hình bình hành $ABCD$ nội tiếp hình bình hành $MNPQ$ với $A \in MN, B \in MQ, C \in QP, D \in PN$. Đường thẳng qua $A$ song song với $NP$ cắt $QC$ tại $E$. Đường thẳng qua $B$ song song với $QC$ cắt $NP$ tại $F$. $AE$ và $BF$ cắt nhau tại $I$. Khi đó:*
$$S_{ABCD} = S_{QEIB} + S_{IFNA}.$$

Trong trường hợp $MNPQ$ và $ABCD$ là hình vuông, công thức trên tương đương với định lí Pythagore.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/564/photos/photo-04-hazard.webp' | relative_url }}" alt="Minh họa chứng minh định lý Pythagore của Hazard bằng GeoGebra">
  <figcaption>Minh họa phép biến đổi diện tích của W. Hazard trong GeoGebra</figcaption>
</figure>

Kẻ đường thẳng qua $C$ song song với $MQ$ cắt $BF$ tại $J$ và $MN$ tại $G$; $CD$ cắt $MN$ tại $H$; $GF$ cắt $PQ$ tại $K$; $BF$ cắt $HK$ tại $L$. Trước hết, Hazard chứng minh $S_{ABCD} = S_{AILH}$ bằng hai thanh trượt $s_1$ (dịch $C, D$ theo $\overrightarrow{DH}$) và $s_2$ (dịch $B, C'$ theo $\overrightarrow{BI}$).

Về mặt suy luận hình học: $\triangle GFN \sim \triangle KFP \Rightarrow \dfrac{PK}{GN} = \dfrac{FP}{FN}$; $\triangle CDP \sim \triangle HDN \Rightarrow \dfrac{HN}{CP} = \dfrac{DN}{PD}$. Do $\triangle AMB = \triangle CPD$ nên $PD = BM = FN$ và $GN = CP$, suy ra $NH = PK \Rightarrow HNPK$ là hình bình hành $\Rightarrow HK \parallel AI$. Mặt khác $S_{CPFJ} = S_{CGK} - S_{PFK} - S_{JFG} = S_{GKH} - S_{LFK} - S_{FGN} = S_{FLHN}$, và $S_{BIEQ} = S_{JCPF}$, nên:
$$S_{BIEQ} + S_{IANF} = S_{CPFJ} + S_{IANF} = S_{FLHN} + S_{IANF} = S_{AILH} = S_{ABCD}.$$

#### 3.3. Quy tắc côsin trong tam giác
*Trong $\triangle ABC$ với $a = BC, b = AC, c = AB$ ta có $c^2 = a^2 + b^2 - 2ab\cos C$.*

**Vẽ hình:** Bên ngoài $\triangle ABC$ dựng các hình vuông $BCDE, ACFG$ và $ABMN$. $H$ là trực tâm $\triangle ABC$. Các đường cao $BM_1, CN_1, AK_1$ kéo dài cắt các cạnh hình vuông tại $M_2, N_2, K_2$. Các đường thẳng từ $D, G, M$ lần lượt song song với $AC, AB, BC$ cắt các đường cao kéo dài tại $I_1, I_2, I_3$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/564/figures/fig-04-4.svg' | relative_url }}" alt="Hình vuông dựng trên ba cạnh tam giác ABC và phân hoạch diện tích S1, S2, S3 cho định lý côsin">
  <figcaption>Phân hoạch diện tích chứng minh định lý côsin $c^2 = S_1 + S_3 = a^2 + b^2 - 2S_2$</figcaption>
</figure>

**Biến đổi diện tích hình chữ nhật $AM_1M_2G$ trong GeoGebra:**
- *Bước 1:* Tạo thanh trượt `s1 = Slider(0, 1)` dịch $M_1, M_2$ theo $\overrightarrow{M_1B}$: $M_1' \equiv B,\ M_2' \equiv I_2$.
- *Bước 2:* Tạo thanh trượt `s2 = Slider(0, pi/2)` quay $90^\circ$ theo chiều kim đồng hồ quanh $A$: $M_1'' \equiv N,\ M_2'' \equiv I_3,\ G' \equiv C$ (vì $\triangle AGI_2 = \triangle ACI_3 \Rightarrow AI_2 = AI_3$ và $AI_2 \perp AI_3$).
- *Bước 3:* Tạo thanh trượt `s3 = Slider(0, 1)` dịch $M_2'', G'$ theo $\overrightarrow{CN_1}$, thu được hình chữ nhật $AN_1N_2N$.

Chứng minh tương tự cho các cặp hình chữ nhật còn lại, ta được các cặp diện tích bằng nhau $S_1, S_2, S_3$. Do đó:
$$c^2 = S_1 + S_3 = a^2 + b^2 - 2S_2.$$
Mà $S_2 = CM_1 \cdot CF = (BC \cdot \cos C) \cdot AC = ab\cos C$, nên $c^2 = a^2 + b^2 - 2ab\cos C$.

### Kết luận
Bài viết trình bày khả năng sử dụng phần mềm hình học động GeoGebra trong dạy và học một số định lý hình học nhờ phương pháp giữ nguyên diện tích, giúp người học dễ dàng tiếp thu và cảm nhận vẻ đẹp của các định lý nổi tiếng.

### TÀI LIỆU THAM KHẢO
1. Euclid, *Cơ sở của Hình học*, NXB Tri thức, 2016.
2. Hazard, W. J. (1929). *Generalizations of The Theorem of Pythagoras and Euclid's Theorem of the Gnomon*. The American Mathematical Monthly, 36(1), 32–34.
