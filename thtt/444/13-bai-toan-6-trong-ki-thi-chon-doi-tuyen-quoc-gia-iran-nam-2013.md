---
layout: thtt_article
title: "Bài toán 6 trong kì thi chọn Đội tuyển Quốc gia Iran năm 2013"
slug: "13-bai-toan-6-trong-ki-thi-chon-doi-tuyen-quoc-gia-iran-nam-2013"
section: "Bạn đọc tìm tòi"
author: "Nguyễn Văn Linh (SV K50 TCNH ĐH Ngoại Thương, Hà Nội)"
issue: 444
month: "06"
year: 2014
magazine_pages: "28–31"
pages: "28–31"
lang: vi
permalink: /thtt/444/13-bai-toan-6-trong-ki-thi-chon-doi-tuyen-quoc-gia-iran-nam-2013/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/444/photos/header-timtoi.webp' | relative_url }}" alt="Bạn đọc tìm tòi">
</figure>

## I. Giới thiệu bài toán

Trong ngày thi thứ hai của kì thi chọn Đội tuyển Quốc gia Iran năm 2013 xuất hiện bài toán hình học sau:

*Cho $4$ điểm $A, B, C, D$ theo thứ tự cùng nằm trên đường thẳng $l$. Hai cung $\omega_1, \omega_2$ dựng trên dây $AB$ và $\omega_3, \omega_4$ dựng trên dây $CD$ sao cho $4$ cung này cùng nằm trên một nửa mặt phẳng bờ là đường thẳng $l$, đồng thời $\omega_1$ tiếp xúc với $\omega_3$ và $\omega_2$ tiếp xúc với $\omega_4$. Chứng minh rằng giao điểm của tiếp tuyến chung ngoài của các cặp cung $(\omega_2, \omega_3)$ và $(\omega_1, \omega_4)$ nằm trên $l$.*

Dưới đây trình bày 4 cách chứng minh cho bài toán này.

## II. Lời giải bài toán

### Các bổ đề

**Bổ đề 1 (Định lí Monge – D'Alembert).** *Cho ba đường tròn $C_1(O_1, R_1), C_2(O_2, R_2), C_3(O_3, R_3)$ phân biệt trên mặt phẳng. Khi đó tâm vị tự ngoài của các cặp $(C_1, C_2)$, $(C_2, C_3)$, $(C_3, C_1)$ cùng thuộc một đường thẳng. Hai tâm vị tự trong của hai trong ba cặp đường tròn trên và tâm vị tự ngoài của cặp còn lại cũng cùng thuộc một đường thẳng.*

**Bổ đề 2.** *Cho hai dây cung $\gamma_1$ và $\gamma_2$ cùng dựng trên dây $AC$ và cùng nằm trên một nửa mặt phẳng bờ $AC$. Gọi $C_1, C_2$ là hai đường tròn tiếp xúc với $\gamma_1$ và $\gamma_2$. Khi đó tâm vị tự ngoài của $C_1$ và $C_2$ nằm trên $AC$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/444/figures/fig-13-hinh-1.svg' | relative_url }}" alt="Hình 1 — Bổ đề 2">
  <figcaption>Hình 1</figcaption>
</figure>

*Chứng minh.* Gọi $(O_1, R_1), (O_2, R_2)$ là đường tròn chứa $\gamma_1, \gamma_2$; $I$ là tâm vị tự ngoài của $C_1, C_2$; $X, Y$ là tiếp điểm của $C_1, C_2$ với $\gamma_1$; $Z, T$ là tiếp điểm của $C_1, C_2$ với $\gamma_2$. Theo định lí Monge – D'Alembert, $I, X, Y$ thẳng hàng và $I, Z, T$ thẳng hàng. Phép nghịch đảo tâm $I$ biến $\gamma_1 \mapsto \gamma_2$ cho $\overline{IZ} \cdot \overline{IT} = \overline{IX} \cdot \overline{IY}$, nên $X, Y, Z, T$ đồng viên. Ba đường tròn $(O_1), (O_2), (XYTZ)$ có ba trục đẳng phương $AC, XY, ZT$ đồng quy, suy ra $I \in AC$.

**Bổ đề 3.** *Cho hai cung $\omega_1, \omega_2$ cùng nằm trên một nửa mặt phẳng bờ $l$ và cùng dựng trên dây $AB \subset l$. $C, D \in l$ nằm ngoài đoạn $AB$. Khi đó $4$ tiếp tuyến kẻ từ $C, D$ tới $\omega_1, \omega_2$ cắt nhau tạo thành một tứ giác ngoại tiếp.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/444/figures/fig-13-hinh-2.svg' | relative_url }}" alt="Hình 2 — Bổ đề 3">
  <figcaption>Hình 2</figcaption>
</figure>

*Chứng minh.* Gọi $X, Z \in \omega_1$ và $Y, T \in \omega_2$ là các tiếp điểm của tiếp tuyến từ $C, D$; $MNPQ$ là tứ giác tạo bởi $4$ tiếp tuyến. Do $C, D$ thuộc trục đẳng phương của $\omega_1, \omega_2$ nên $CX = CY$, $DZ = DT$. Suy ra $CM + DP = CX + XM + DT + TP = CY + MZ + DZ + PY = CP + DM$. Theo định lí Pitot, $MNPQ$ là tứ giác ngoại tiếp.

### Trở lại bài toán

Gọi $(O_1), (O_2), (O_3), (O_4)$ là các đường tròn chứa $\omega_1, \omega_2, \omega_3, \omega_4$; $P$ là tiếp điểm của $(O_1)$ và $(O_3)$, $Q$ là tiếp điểm của $(O_2)$ và $(O_4)$.

**Cách 1.** Qua $P$ kẻ tiếp tuyến chung trong của $(O_1)$ và $(O_3)$ cắt $l$ tại $X$. Vì $XP^2 = XA \cdot XB = XC \cdot XD$ nên $X$ thuộc trục đẳng phương của $(O_2)$ và $(O_4)$, tức $XQ$ là tiếp tuyến chung trong của $(O_2)$ và $(O_4)$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/444/figures/fig-13-hinh-3.svg' | relative_url }}" alt="Hình 3 — Cách 1">
  <figcaption>Hình 3</figcaption>
</figure>

Giả sử tiếp tuyến chung ngoài $ME$ của $\omega_2, \omega_3$ cắt $l$ tại $Y$; từ $Y$ kẻ tiếp tuyến $YN$ tới $\omega_1$ và $YF$ tới $\omega_4$. Áp dụng Bổ đề 3 cho $(O_1), (O_2)$ với $X, Y$, bốn đường thẳng $YM, YN, XP, XQ$ ngoại tiếp đường tròn $(I)$. Áp dụng Bổ đề 3 cho $(O_3), (O_4)$ với $X, Y$, $YF$ cũng tiếp xúc với đường tròn nội tiếp tam giác tạo bởi $XP, XQ, YM$, tức chính là $(I)$. Do đó $YN, YF$ cùng tiếp xúc với $(I)$, suy ra $Y, N, F$ thẳng hàng (đpcm).

**Cách 2.** Do $XP = XQ$, $YM = YN$, $YE = YF$, tồn tại các đường tròn $C_1$ tiếp xúc $(O_1), (O_3)$ tại $P$ và $(O_2), (O_4)$ tại $Q$; $C_2$ tiếp xúc $(O_2)$ tại $M$ và $(O_1)$ tại $N$; $C_3$ tiếp xúc $(O_3)$ tại $E$ và $(O_4)$ tại $F$.

Theo Bổ đề 2, $MQ \cap NP = G \in l$ là tâm vị tự ngoài của $C_1, C_2$, và $EP \cap FQ = H \in l$ là tâm vị tự ngoài của $C_1, C_3$. Theo Monge – D'Alembert cho $C_1, C_2, C_3$, $ME$ cắt $l$ tại tâm vị tự ngoài của $C_2, C_3$, tức $Y$ là tâm vị tự ngoài của $C_2, C_3$. Suy ra $Y, N, F$ thẳng hàng.

**Cách 3.** Với $C_1, C_2, C_3$ như Cách 2, theo Bổ đề 2 thì $M, N, P, Q$ đồng viên và $E, F, P, Q$ đồng viên. Áp dụng Monge – D'Alembert cho $C_1, (O_2), (O_3)$ suy ra $PQ$ cắt $EM$ tại tâm vị tự ngoài $T$ của $(O_2), (O_3)$, nên $\overline{TM} \cdot \overline{TE} = \overline{TP} \cdot \overline{TQ}$, suy ra $M, E, P, Q$ đồng viên. Do đó 6 điểm $M, N, E, F, P, Q$ cùng thuộc một đường tròn, tức $MNFE$ nội tiếp. Gọi $F' = YN \cap (Y, YE)$ thì $MNF'E$ là hình thang cân (nội tiếp), nên $F \equiv F'$, hay $Y, N, F$ thẳng hàng.

**Cách 4.** Sử dụng hai bổ đề sau:

- **Bổ đề 4.** *Cho hai đường tròn $(O_1), (O_2)$ không chứa nhau. $C_1, C_2$ là hai đường tròn tiếp xúc ngoài với $(O_1), (O_2)$ lần lượt tại $A, B$ và $C, D$. Khi đó $A, B, C, D$ đồng viên.* (Chứng minh bằng tâm vị tự ngoài $T$ của $(O_1), (O_2)$: $\overline{TA} \cdot \overline{TB} = \overline{TC} \cdot \overline{TD} = k$.)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/444/figures/fig-13-hinh-6.svg' | relative_url }}" alt="Hình 6 — Bổ đề 4">
  <figcaption>Hình 6</figcaption>
</figure>

- **Bổ đề 5 (Chuỗi đường tròn Apollonius – Bài toán 9 đường tròn).** *Cho ba đường tròn $(O_1), (O_2), (O_3)$. Dựng chuỗi xoay vòng $C_{12}$ tiếp xúc $(O_1), (O_2)$; $C_{23}$ tiếp xúc $C_{12}, (O_2), (O_3)$; ...; $C_{61}$ tiếp xúc $C_{56}, (O_3), (O_1)$. Khi đó chuỗi đóng kín: $C_{61}$ tiếp xúc với $C_{12}$.* (Chứng minh bằng cách áp dụng liên tiếp Bổ đề 4 suy ra $6$ tiếp điểm $P_1, \dots, P_6$ đồng viên trên $\omega$, từ đó $P_7 \equiv P_1$.)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/444/figures/fig-13-hinh-7.svg' | relative_url }}" alt="Hình 7 — Bổ đề 5 (Chuỗi đường tròn Apollonius)">
  <figcaption>Hình 7</figcaption>
</figure>

*Áp dụng vào bài toán:* Coi hai đường thẳng $YM, YN$ là hai đường tròn suy biến và xét cùng $C_1$. Áp dụng Bổ đề 5, chuỗi $6$ đường tròn $(O_2), C_2, (O_1), (O_3), C_3, (O'_4)$ đóng kín nên $(O'_4)$ tiếp xúc $C_1$ tại $P$ và tiếp xúc $YN$ tại $F'$. Vì $X, Y$ đều thuộc trục đẳng phương của $(O'_4)$ và $(O_3)$, trục đẳng phương này là $l$, suy ra $(O'_4)$ đi qua $C, D$, do đó $(O'_4) \equiv (O_4)$ (đpcm).

*(Kì sau đăng tiếp)*
