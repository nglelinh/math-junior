---
layout: thtt_article
title: "Giải toán hình học không gian bằng phương pháp tọa độ"
slug: "05-giai-toan-hinh-hoc-khong-gian-bang-phuong-phap-toa-do"
section: "Chuẩn bị thi vào đại học"
author: "Phùng Hồng Kổn (GV Trường THPT Phan Đình Phùng, Hà Nội)"
issue: 394
month: "04"
year: 2010
magazine_pages: "6–8"
pages: "6–8"
lang: vi
permalink: /thtt/394/05-giai-toan-hinh-hoc-khong-gian-bang-phuong-phap-toa-do/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/394/photos/header-dh.webp' | relative_url }}" alt="Chuẩn bị cho kì thi tốt nghiệp THPT và thi vào Đại học">
</figure>

Trong các đề thi tuyển sinh Đại học, Cao đẳng thường có một câu về Hình học không gian. Thực tế cho thấy nhiều thí sinh gặp khó khăn trong việc xác định các mối quan hệ giữa đường thẳng và đường thẳng, đường thẳng và mặt phẳng; xác định khoảng cách giữa điểm và mặt phẳng, điểm và đường thẳng, đặc biệt là khoảng cách giữa hai đường thẳng chéo nhau. Sử dụng phương pháp tọa độ là một giải pháp tốt để khắc phục khó khăn đó, nhất là với những học sinh giỏi đại số nhưng lại ngại Hình học không gian. Xin giới thiệu một số bài toán Hình học không gian được giải bằng phương pháp tọa độ, giúp các bạn ôn thi có hiệu quả.

**Bài toán 1.** *Cho hình lập phương $ABCD.A'B'C'D'$ cạnh bằng $a$.*
*a) Tính theo $a$ khoảng cách giữa $A'B$ và $B'D$.*
*b) Gọi $M, N, P$ lần lượt là trung điểm của các cạnh $BB', CD, A'D'$. Tính góc giữa $MP$ và $C'N$.*
*(Đề thi tuyển sinh Đại học, Cao đẳng khối B năm 2002)*

**Hướng dẫn.** a) Lập hệ trục tọa độ như Hình 1. Ta có tọa độ các điểm $A(0;0;0)$; $A'(0;0;a)$; $B(a;0;0)$; $B'(a;0;a)$; $D(0;a;0)$; $M\left(a;0;\dfrac{a}{2}\right)$; $N\left(\dfrac{a}{2};a;0\right)$; $P\left(0;\dfrac{a}{2};a\right)$.

Tính được $d_{(A'B, B'D)} = \dfrac{\left|\left[\overrightarrow{A'B}, \overrightarrow{B'D}\right]\cdot\overrightarrow{A'B'}\right|}{\left|\left[\overrightarrow{A'B}, \overrightarrow{B'D}\right]\right|} = \dfrac{a}{\sqrt{6}}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/394/figures/05-hinh-1.svg' | relative_url }}" alt="Hình 1 — Hệ trục tọa độ cho Bài toán 1">
  <figcaption>Hình 1</figcaption>
</figure>

b) $\cos(MP, C'N) = \left|\cos(\overrightarrow{MP}, \overrightarrow{C'N})\right| = 0$ (nên góc giữa $MP$ và $C'N$ bằng $90^\circ$).

---

**Bài toán 2.** *Cho hình lập phương $ABCD.A'B'C'D'$ cạnh bằng $a$. Các điểm $I$ và $J$ lần lượt thuộc $AD'$ và $BD$ sao cho $AI = DJ = m \; (0 < m < a\sqrt{2})$.*
*a) Chứng minh $IJ$ song song với mặt phẳng $(A'BCD')$.*
*b) Tìm $m$ để độ dài đoạn thẳng $IJ$ nhỏ nhất, khi đó hãy chứng minh $IJ$ là đường vuông góc chung của $AD'$ và $BD$.*

**Hướng dẫn.** a) Lập hệ trục tọa độ như Hình 2.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/394/figures/05-hinh-2.svg' | relative_url }}" alt="Hình 2 — Hệ trục tọa độ cho Bài toán 2">
  <figcaption>Hình 2</figcaption>
</figure>

Ta có $I\left(0; \dfrac{m}{\sqrt{2}}; \dfrac{m}{\sqrt{2}}\right)$; $J\left(\dfrac{m}{\sqrt{2}}; \dfrac{a\sqrt{2}-m}{\sqrt{2}}; 0\right) \Rightarrow \overrightarrow{IJ}\left(\dfrac{m}{\sqrt{2}}; \dfrac{a\sqrt{2}-2m}{\sqrt{2}}; \dfrac{-m}{\sqrt{2}}\right)$. Vì $\vec{n} = \vec{n}_{(A'BCD')} = (1; 0; 1)$ suy ra $\vec{n}\cdot\overrightarrow{IJ} = 0 \Rightarrow IJ \parallel \text{mp}(A'BCD')$.

b) Ta có $IJ^2 = 3m^2 - 2a\sqrt{2}m + a^2 = 3\left(m - \dfrac{a\sqrt{2}}{3}\right)^2 + \dfrac{a^2}{3} \ge \dfrac{a^2}{3}$. Ta thấy $IJ$ nhỏ nhất khi $m = \dfrac{a\sqrt{2}}{3}$, khi đó $\overrightarrow{IJ}\cdot\overrightarrow{AD'} = 0; \; \overrightarrow{IJ}\cdot\overrightarrow{BD} = 0 \Rightarrow$ đpcm.

---

**Bài toán 3.** *Cho hình chóp $S.ABCD$ có đáy là hình vuông cạnh $a$, mặt bên $(SAD)$ là tam giác đều và nằm trong mặt phẳng vuông góc với đáy. Gọi $M, N, P$ lần lượt là trung điểm các cạnh $SB, BC, CD$. Chứng minh $AM$ vuông góc với $BP$ và tính thể tích khối tứ diện $CMNP$.*
*(Đề thi tuyển sinh Đại học, Cao đẳng khối A năm 2007)*

**Hướng dẫn.** Gọi $H$ là trung điểm $AD$ thì $SH$ vuông góc với mặt phẳng $(ABCD)$. Lập hệ trục tọa độ gốc $O \equiv H$, trục $Ox$ chứa $HD$, trục $Oy$ chứa $HN$, trục $Oz$ chứa $HS$ (Hình 3). Khi đó

$$N(0; a; 0); \quad P\left(\frac{a}{2}; \frac{a}{2}; 0\right); \quad M\left(\frac{-a}{4}; \frac{a}{2}; \frac{a\sqrt{3}}{4}\right).$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/394/figures/05-hinh-3.svg' | relative_url }}" alt="Hình 3 — Hệ trục tọa độ cho Bài toán 3">
  <figcaption>Hình 3</figcaption>
</figure>

Tính $\overrightarrow{AM}\cdot\overrightarrow{BP} = 0$ để suy ra $AM \perp BP$, và

$$V_{CMNP} = \frac{1}{6}\left|\left[\overrightarrow{CM}, \overrightarrow{CN}\right]\cdot\overrightarrow{CP}\right| = \frac{a^3\sqrt{3}}{96}.$$

---

**Bài toán 4.** *Cho hình chóp $S.ABCD$ có đáy là hình vuông cạnh $a$, $SA$ vuông góc với đáy $ABCD$. Gọi $I$ là trung điểm $BC$, $J$ là điểm thuộc cạnh $DC$ sao cho $DJ = x$. Tìm $x$ để:*
*a) Hai mặt phẳng $(SAI)$ và $(SIJ)$ vuông góc với nhau.*
*b) Góc giữa hai mặt phẳng $(SAI)$ và $(SAJ)$ có số đo bằng $60^\circ$.*

**Hướng dẫn.** Lập hệ trục tọa độ gốc $O \equiv A$, trục $Ox$ chứa $AB$, trục $Oy$ chứa $AD$, trục $Oz$ chứa $AS$ (Hình 4).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/394/figures/05-hinh-4.svg' | relative_url }}" alt="Hình 4 — Hệ trục tọa độ cho Bài toán 4">
  <figcaption>Hình 4</figcaption>
</figure>

a) Từ $SA \perp \text{mp}(ABCD) \Rightarrow SA \perp IJ \Rightarrow \text{mp}(SAI) \perp \text{mp}(SIJ) \Rightarrow AI \perp IJ \Rightarrow \overrightarrow{AI}\cdot\overrightarrow{IJ} = 0 \Rightarrow x = \dfrac{3a}{4}$.

b) Để góc giữa hai mặt phẳng $(SAI)$ và $(SAJ)$ có số đo bằng $60^\circ$ thì $\cos(AI, AJ) = \dfrac{1}{2}$. Suy ra $x = \dfrac{a(\sqrt{13}-2)}{3}$.

---

**Bài toán 5.** *Cho hình chóp $S.ABC$ có đáy là tam giác vuông cân $ABC$ đỉnh $A$, $BC = a$, $SB = a$ và vuông góc với đáy. Gọi $M, N$ lần lượt là trung điểm của các cạnh $SA$ và $BC$. Tính:*
*a) Độ dài đoạn thẳng $MN$.*
*b) $\cos\left(\widehat{BA, MN}\right)$.*
*c) Khoảng cách giữa hai đường thẳng $MN$ và $AB$.*

**Hướng dẫn.** Lập hệ trục tọa độ gốc $O \equiv B$, trục $Oy$ chứa $BC$, trục $Oz$ chứa $BS$ (Hình 5). Ta có $M\left(\dfrac{a}{4}; \dfrac{a}{4}; \dfrac{a}{2}\right)$; $N\left(0; \dfrac{a}{2}; 0\right)$; $B(0; 0; 0)$; $A\left(\dfrac{a}{2}; \dfrac{a}{2}; 0\right)$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/394/figures/05-hinh-5.svg' | relative_url }}" alt="Hình 5 — Hệ trục tọa độ cho Bài toán 5">
  <figcaption>Hình 5</figcaption>
</figure>

a) $MN = \dfrac{a\sqrt{6}}{4}$.

b) $\cos(BA, MN) = \dfrac{\sqrt{3}}{3}$.

c) $d_{(BA, MN)} = \dfrac{\left|\left[\overrightarrow{MN}, \overrightarrow{BA}\right]\cdot\overrightarrow{BM}\right|}{\left|\left[\overrightarrow{MN}, \overrightarrow{BA}\right]\right|} = \dfrac{a\sqrt{2}}{4}$.

---

**Bài toán 6.** *Cho hình lập phương $ABCD.A'B'C'D'$ cạnh $a$. Gọi $I, J$ lần lượt là trung điểm của các cạnh $A'D'$ và $BB'$.*
*a) Chứng minh $IJ$ vuông góc với $AC'$.*
*b) Tính diện tích tam giác $IJC$.*

**Hướng dẫn.** a) Lập hệ trục tọa độ gốc $O \equiv A$, trục $Ox$ chứa $AB$, trục $Oy$ chứa $AD$, trục $Oz$ chứa $AA'$ (Hình 6).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/394/figures/05-hinh-6.svg' | relative_url }}" alt="Hình 6 — Hệ trục tọa độ cho Bài toán 6">
  <figcaption>Hình 6</figcaption>
</figure>

Ta có $I\left(0; \dfrac{a}{2}; a\right)$; $J\left(a; 0; \dfrac{a}{2}\right)$. Chứng minh $\overrightarrow{IJ}\cdot\overrightarrow{AC'} = 0 \Rightarrow IJ \perp AC'$.

b) $S_{IJC} = \dfrac{1}{2}\left|\left[\overrightarrow{IJ}, \overrightarrow{IC}\right]\right| = \dfrac{a^2\sqrt{10}}{4}$.

---

**Bài toán 7.** *Cho hình chóp tứ giác đều $S.ABCD$ đáy là hình vuông cạnh $a$, cạnh bên cũng bằng $a$. Gọi $M, N$ lần lượt là trung điểm các cạnh $SA$ và $BC$. Tính:*
*a) Độ dài đoạn thẳng $MN$.*
*b) Góc giữa $MN$ và $AB$.*
*c) Khoảng cách giữa $MN$ và $SC$.*

**Hướng dẫn.** a) Lập hệ trục tọa độ gốc $O$, trục $Ox$ vuông góc với $AB$, trục $Oy$ vuông góc với $BC$, trục $Oz$ chứa $OS$ (Hình 7).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/394/figures/05-hinh-7.svg' | relative_url }}" alt="Hình 7 — Hệ trục tọa độ cho Bài toán 7">
  <figcaption>Hình 7</figcaption>
</figure>

Ta có $A\left(\dfrac{a}{2}; \dfrac{-a}{2}; 0\right)$; $B\left(\dfrac{a}{2}; \dfrac{a}{2}; 0\right)$; $C\left(\dfrac{-a}{2}; \dfrac{a}{2}; 0\right)$; $S\left(0; 0; \dfrac{a\sqrt{2}}{2}\right)$; $M\left(\dfrac{a}{4}; \dfrac{-a}{4}; \dfrac{a\sqrt{2}}{4}\right)$; $N\left(0; \dfrac{a}{2}; 0\right)$. Từ đó có $MN = \dfrac{a\sqrt{3}}{2}$.

b) $\cos\left(\widehat{MN, AB}\right) = \dfrac{\sqrt{3}}{2} \Rightarrow (MN, AB) = 60^\circ$.

c) $d_{(MN, SC)} = \dfrac{\left|\left[\overrightarrow{MN}, \overrightarrow{SC}\right]\cdot\overrightarrow{NC}\right|}{\left|\left[\overrightarrow{MN}, \overrightarrow{SC}\right]\right|} = \dfrac{a\sqrt{2}(6-\sqrt{2})}{8\sqrt{6-2\sqrt{2}}}$.

### Bài tập tự luyện

- **Bài 1.** Cho lăng trụ $ABC.A'B'C'$ có độ dài cạnh bên bằng $2a$, đáy $ABC$ là tam giác vuông tại $A$, $AB = a, AC = a\sqrt{3}$ và hình chiếu vuông góc của đỉnh $A'$ trên mặt phẳng $(ABC)$ là trung điểm của cạnh $BC$. Tính theo $a$ thể tích khối chóp $A'.ABC$ và tính côsin của góc giữa hai đường thẳng $AA', B'C'$. *(Đề thi tuyển sinh Đại học, Cao đẳng khối A năm 2008)*
- **Bài 2.** Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình vuông cạnh $2a$, $SA = a, SB = a\sqrt{3}$ và mặt phẳng $(SAB)$ vuông góc với mặt phẳng đáy. Gọi $M, N$ lần lượt là trung điểm của các cạnh $AB, BC$. Tính theo $a$ thể tích của khối chóp $S.BMDN$ và tính côsin của góc giữa hai đường thẳng $SM, DN$. *(Đề thi tuyển sinh Đại học, Cao đẳng khối B năm 2008)*
- **Bài 3.** Cho lăng trụ đứng $ABC.A'B'C'$ có đáy $ABC$ là tam giác vuông, $AB = BC = a$, cạnh bên $AA' = a\sqrt{2}$. Gọi $M$ là trung điểm của cạnh $BC$. Tính theo $a$ thể tích của khối lăng trụ $ABC.A'B'C'$ và khoảng cách giữa hai đường thẳng $AM, B'C$. *(Đề thi tuyển sinh Đại học, Cao đẳng khối B năm 2008)*
