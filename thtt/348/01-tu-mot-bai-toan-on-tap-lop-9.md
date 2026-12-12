---
layout: thtt_article
title: "Từ một bài toán ôn tập lớp 9"
slug: "01-tu-mot-bai-toan-on-tap-lop-9"
section: "Dành cho Trung học cơ sở"
author: "Đặng Văn Biểu (GV THCS Đông Dư, Gia Lâm, Hà Nội)"
issue: 348
month: "06"
year: 2006
magazine_pages: "1–2"
pages: "1–2"
lang: vi
permalink: /thtt/348/01-tu-mot-bai-toan-on-tap-lop-9/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/348/photos/banner-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học cơ sở">
</figure>

Từ một bài toán quen thuộc trong đề cương ôn tập học kì I lớp 9 (trường THCS Láng Thượng, Ba Đình, Hà Nội), ta có thể mở rộng thành bài toán quỹ tích và tổng quát hóa cho hai đường tròn (bản chất là khái niệm trục đẳng phương).

### Bài toán 1
*Từ điểm $A$ nằm ngoài đường tròn $(O)$ kẻ hai tiếp tuyến $AB, AC$ ($B, C$ là tiếp điểm). Gọi $D, E$ lần lượt là trung điểm của $AB, AC$. Trên đường thẳng $DE$ lấy điểm $M$ bất kì, kẻ tiếp tuyến $MF$ tới $(O)$ ($F$ là tiếp điểm). Chứng minh $MF = MA$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/348/figures/thcs-hinh-1.svg' | relative_url }}" alt="Hình 1 — Đường thẳng DE và tiếp tuyến MF của đường tròn (O)">
  <figcaption>Hình 1</figcaption>
</figure>

**Lời giải.** Gọi $I, H$ lần lượt là giao điểm của $OA$ với $DE$ và $BC$. Chú ý $PB = PT < AP$ (h. 1) nên đường thẳng $DE$ không cắt $(O)$, do đó mọi $M \in DE$ đều nằm ngoài $(O)$. Ta có (nếu $M \equiv I$ coi $MI = 0$):

$$MF^2 = MO^2 - OF^2 = MI^2 + OI^2 - OB^2. \qquad (1)$$

Mặt khác:

$$IO^2 = (IH + HO)^2 = IH^2 + HO^2 + 2IH\cdot HO = IH^2 + HO^2 + AH\cdot OH, \qquad (2)$$

$$OB^2 = OH\cdot OA = OH(OH + HA) = OH^2 + OH\cdot HA. \qquad (3)$$

Từ $(1), (2), (3)$ suy ra:

$$MF^2 = MI^2 + IH^2 + HO^2 + AH\cdot OH - HO^2 - AH\cdot OH = MI^2 + IH^2 = MI^2 + IA^2 = MA^2.$$

Vậy $MF = MA$.

### Bài toán 2
*Cho đường tròn $(O)$ và điểm $A$ nằm ngoài $(O)$. Tìm tập hợp điểm $M$ sao cho tiếp tuyến $MF$ kẻ từ $M$ đến $(O)$ luôn thỏa mãn $MF = MA$.*

**Lời giải.**  
a) *Phần thuận:* Giả sử $M$ thỏa mãn $MF = MA$. Kẻ hai tiếp tuyến $AB, AC$, gọi $H = BC \cap OA$ và $I$ là hình chiếu của $M$ trên $OA$. Vì $MF = MA$ nên $I$ nằm giữa $A$ và $H$. Tương tự bài toán 1:

$$MF^2 = MI^2 + IH^2 + OH(IH - IA), \qquad MA^2 = MI^2 + IA^2.$$

Do $MF^2 = MA^2$ nên $(IA - IH)(AH + OH) = 0 \iff IA = IH$, tức $M$ nằm trên đường trung trực của $AH$.  
b) *Phần đảo:* Như lời giải bài toán 1.  
c) *Kết luận:* Quỹ tích điểm $M$ là đường trung trực của đoạn $AH$ (chính là đường thẳng $DE$).

---

Tổng quát hóa bằng cách xem điểm $A$ như đường tròn suy biến $(O')$:

### Bài toán 3
*Cho hai đường tròn $(O; R)$ và $(O'; r)$ ở ngoài nhau. Kẻ hai tiếp tuyến chung ngoài $BB'$ và $CC'$ ($B, C \in (O)$; $B', C' \in (O')$). Gọi $D, E$ là trung điểm của $BB'$ và $CC'$. Từ $M \in DE$ kẻ các tiếp tuyến $MF, MG$ lần lượt tới $(O), (O')$. Chứng minh $MF = MG$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/348/figures/thcs-hinh-2.svg' | relative_url }}" alt="Hình 2 — Hai đường tròn ngoài nhau và đường thẳng DE nối trung điểm tiếp tuyến chung ngoài">
  <figcaption>Hình 2</figcaption>
</figure>

**Lời giải.** Nếu $R = r$ bài toán hiển nhiên đúng. Xét $R > r$, đặt $O'O = a$. Gọi $N = BB' \cap CC'$, $H = OO' \cap BC$, $K = OO' \cap B'C'$, $I = DE \cap OO'$. Dựng hình chữ nhật $VTPQ$ (h. 2), vì $B'S = VS < VQ = TP = PB$ nên $DE$ không cắt cả hai đường tròn.

Ta có $\dfrac{NO'}{NO} = \dfrac{r}{R} \Rightarrow NO' = \dfrac{ra}{R - r}$, $NO = \dfrac{Ra}{R - r}$. Trong hai tam giác vuông $NO'C'$ và $NOC$:

$$O'K = \frac{r(R - r)}{a}, \qquad OH = \frac{R(R - r)}{a} \implies NK = NO' - O'K,\quad NH = NO - OH,$$

suy ra $2IH = KH = NH - NK = a - \dfrac{(R - r)^2}{a}$. Do đó:

$$\begin{aligned}
MF^2 &= MI^2 + IH^2 + HO^2 + 2OH\cdot HI - R^2 \\
&= MI^2 + \frac{[a^2 - (R - r)^2]^2}{4a^2} + \frac{R^2(R - r)^2}{a^2} + \frac{R(R - r)[a^2 - (R - r)^2]}{a^2} - R^2 \\
&= MI^2 + \frac{(a + R + r)(a - R - r)(a - R + r)(a + R - r)}{4a^2} = MI^2 + X. \qquad (4)
\end{aligned}$$

Hoàn toàn tương tự ta cũng thu được $MG^2 = MI^2 + X$ $(5)$. Từ $(4)$ và $(5)$ suy ra $MF = MG$.

### Bài toán 4 (Bạn đọc tự giải)
*Cho hai đường tròn $(O)$ và $(O')$ ở ngoài nhau, vẽ hai tiếp tuyến chung trong $BB'$ và $CC'$. Gọi $D, E$ là trung điểm $BB'$ và $CC'$, $M \in DE$. Kẻ tiếp tuyến $MF, MG$ tới $(O), (O')$. Chứng minh $MF = MG$.*

### Bài toán 5 (Bạn đọc tự giải)
*Cho hai đường tròn $(O)$ và $(O')$ ở ngoài nhau. Tìm tập hợp điểm $M$ sao cho hai đoạn tiếp tuyến $MF, MG$ kẻ từ $M$ đến $(O), (O')$ bằng nhau.*

*(Các dự đoán trong bài được kiểm chứng bằng phần mềm hình học động Cabri Geometry II Plus).*
