---
layout: thtt_article
title: "Bài toán khoảng cách từ điểm đến mặt phẳng"
slug: "04-bai-toan-khoang-cach-tu-diem-den-mat-phang"
section: "Chuẩn bị thi vào đại học"
author: "Lưu Văn Ngân (GV THPT chuyên Bắc Ninh)"
issue: 436
month: "10"
year: 2013
magazine_pages: "5–8"
pages: "5–8"
lang: vi
permalink: /thtt/436/04-bai-toan-khoang-cach-tu-diem-den-mat-phang/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/436/photos/header-daihoc.webp' | relative_url }}" alt="Chuẩn bị cho kì thi tốt nghiệp THPT và thi vào Đại học">
</figure>

Trong các kì thi tuyển sinh Đại học, Cao đẳng gần đây, khoảng cách từ một điểm đến một mặt phẳng là nội dung trọng tâm của hình học không gian — vừa được hỏi trực tiếp, vừa là bước trung gian để tính khoảng cách khác hoặc thể tích khối đa diện. Bài viết trình bày các phương pháp tính và ứng dụng của loại khoảng cách này.

## 1. Phương pháp trực tiếp

Để tìm $d(A; (P))$, ta dựng đường thẳng $d$ đi qua $A$ vuông góc với $(P)$ tại $H$; khi đó $d(A; (P)) = AH$.

- Nếu đã biết một đường thẳng $\Delta \perp (P)$, ta chỉ cần kẻ $d$ qua $A$ và song song với $\Delta$.
- Nếu chưa có sẵn $\Delta$, ta thực hiện ba bước:
  1. Chọn đường thẳng $a \subset (P)$, rồi dựng mặt phẳng $(Q)$ qua $A$ vuông góc với $a$ (suy ra $(Q) \perp (P)$).
  2. Xác định giao tuyến $b = (P) \cap (Q)$.
  3. Trong $(Q)$, hạ $AH \perp b$ ($H \in b$); khi đó $d(A; (P)) = AH$ (h.1).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/436/figures/fig-04-hinh-1.svg' | relative_url }}" alt="Hình 1 — Dựng hình chiếu vuông góc xuống mặt phẳng">
  <figcaption>Hình 1</figcaption>
</figure>

**Thí dụ 1.** *Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình thoi tâm $O$, cạnh $a$, đường chéo $AC = a$. Tam giác $SAB$ cân tại $S$ và nằm trong mặt phẳng vuông góc với đáy; góc giữa $SC$ và $(ABCD)$ bằng $60^\circ$. Gọi $I$ là trung điểm $AB$. Tính $d(I, (SBC))$ theo $a$.*

**Lời giải.** (h.2)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/436/figures/fig-04-hinh-2.svg' | relative_url }}" alt="Hình 2 — Thí dụ 1">
  <figcaption>Hình 2</figcaption>
</figure>

Vì $\triangle SAB$ cân tại $S$ nên $SI \perp AB$; lại có $(SAB) \perp (ABCD)$ nên $SI \perp (ABCD)$.

Gọi $E$ là trung điểm $BC$, $F$ là trung điểm $BE$. Do $\triangle ABC$ đều nên $AE \perp BC$, mà $IF \parallel AE \Rightarrow IF \perp BC$. Kết hợp $SI \perp BC$ suy ra $BC \perp (SIF)$.

Trong $(SIF)$, kẻ $IH \perp SF$ ($H \in SF$). Vì $IH \perp SF$ và $IH \perp BC$ nên $IH \perp (SBC)$, do đó $d(I, (SBC)) = IH$.

Góc giữa $SC$ và $(ABCD)$ là $\widehat{SCI} = 60^\circ$. Ta có $CI = \dfrac{a\sqrt{3}}{2} \Rightarrow SI = CI \tan 60^\circ = \dfrac{3a}{2}$; $AE = \dfrac{a\sqrt{3}}{2} \Rightarrow IF = \dfrac{AE}{2} = \dfrac{a\sqrt{3}}{4}$.

Trong tam giác vuông $SIF$:

$$\frac{1}{IH^2} = \frac{1}{IS^2} + \frac{1}{IF^2} = \frac{4}{9a^2} + \frac{16}{3a^2} = \frac{52}{9a^2} \Rightarrow d(I, (SBC)) = IH = \frac{3a\sqrt{13}}{26}. \quad \blacksquare$$

*Nhận xét.* Ta cũng có thể không cần xác định rõ vị trí $F$, chỉ dựng $IF \perp BC$ và dùng $\dfrac{1}{IF^2} = \dfrac{1}{IB^2} + \dfrac{1}{IC^2}$, suy ra $\dfrac{1}{IH^2} = \dfrac{1}{IS^2} + \dfrac{1}{IB^2} + \dfrac{1}{IC^2}$.

## 2. Phương pháp gián tiếp

### a. Sử dụng tỉ số khoảng cách

Cho hai điểm $A, B$ và mặt phẳng $(P)$. Nếu $I = AB \cap (P)$ thì

$$\frac{d(A, (P))}{d(B, (P))} = \frac{IA}{IB} \qquad \text{(h.3)}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/436/figures/fig-04-hinh-3.svg' | relative_url }}" alt="Hình 3 — Tỉ số khoảng cách">
  <figcaption>Hình 3</figcaption>
</figure>

**Thí dụ 2.** *Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình thang vuông tại $A$ và $D$; $AB = AD = 2a, \; CD = a$; góc giữa hai mặt phẳng $(SBC)$ và $(ABCD)$ bằng $60^\circ$. Gọi $I$ là trung điểm $AD$, hai mặt phẳng $(SBI)$ và $(SCI)$ cùng vuông góc với đáy. Tính theo $a$ khoảng cách từ $A$ đến $(SBC)$.*

**Lời giải.** (h.4)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/436/figures/fig-04-hinh-4.svg' | relative_url }}" alt="Hình 4 — Thí dụ 2">
  <figcaption>Hình 4</figcaption>
</figure>

Từ $(SBI) \perp (ABCD)$ và $(SCI) \perp (ABCD)$ suy ra $SI \perp (ABCD)$.

Trong $(ABCD)$, kẻ $IK \perp BC$ ($K \in BC$); trong $(SIK)$, kẻ $IH \perp SK$ ($H \in SK$). Khi đó $IH \perp (SBC) \Rightarrow d(I, (SBC)) = IH$.

Ta tính:

$$S_{IBC} = S_{ABCD} - S_{DIC} - S_{ABI} = 3a^2 - \frac{a^2}{2} - a^2 = \frac{3a^2}{2}, \qquad BC = \sqrt{(2a)^2 + a^2} = a\sqrt{5}$$

$$\Rightarrow IK = \frac{2S_{IBC}}{BC} = \frac{3a^2}{a\sqrt{5}} = \frac{3a\sqrt{5}}{5}.$$

Góc giữa $(SBC)$ và $(ABCD)$ là $\widehat{SKI} = 60^\circ \Rightarrow SI = IK \tan 60^\circ = \dfrac{3a\sqrt{15}}{5}$.

Suy ra

$$\frac{1}{IH^2} = \frac{1}{IS^2} + \frac{1}{IK^2} = \frac{5}{27a^2} + \frac{5}{9a^2} = \frac{20}{27a^2} \Rightarrow d(I, (SBC)) = IH = \frac{3a\sqrt{15}}{10}.$$

Trong $(ABCD)$, gọi $E = AD \cap BC$ thì $E = AI \cap (SBC)$. Ta có $\dfrac{d(A, (SBC))}{d(I, (SBC))} = \dfrac{EA}{EI} = \dfrac{4}{3}$, do đó

$$d(A, (SBC)) = \frac{4}{3} d(I, (SBC)) = \frac{2a\sqrt{15}}{5}. \quad \blacksquare$$

### b. Sử dụng tính chất song song

- Nếu $a \parallel (P)$ thì $d(A; (P)) = d(B; (P)), \; \forall A, B \in a$.
- Nếu $(P) \parallel (Q)$ thì $d(A; (Q)) = d(B; (Q)), \; \forall A, B \in (P)$.

**Thí dụ 3 (Khối B năm 2013).** *Cho hình chóp $S.ABCD$ có đáy là hình vuông cạnh $a$, $\triangle SAB$ đều và nằm trong mặt phẳng vuông góc với đáy. Tính $d(A, (SCD))$ theo $a$.*

**Lời giải.** (h.5)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/436/figures/fig-04-hinh-5.svg' | relative_url }}" alt="Hình 5 — Thí dụ 3">
  <figcaption>Hình 5</figcaption>
</figure>

Gọi $I, E$ lần lượt là trung điểm $AB, CD$. Ta có $SI \perp (ABCD)$. Trong $(SIE)$, kẻ $IH \perp SE$ ($H \in SE$) thì $IH \perp (SCD)$, nên $d(I, (SCD)) = IH$.

Với $SI = \dfrac{a\sqrt{3}}{2}, \; IE = a$, trong tam giác vuông $SIE$:

$$\frac{1}{IH^2} = \frac{1}{IS^2} + \frac{1}{IE^2} = \frac{4}{3a^2} + \frac{1}{a^2} = \frac{7}{3a^2} \Rightarrow d(I, (SCD)) = IH = \frac{a\sqrt{21}}{7}.$$

Vì $AB \parallel CD \Rightarrow AB \parallel (SCD)$, nên $d(A, (SCD)) = d(I, (SCD)) = \dfrac{a\sqrt{21}}{7}$. $\blacksquare$

### c. Tính gián tiếp theo thể tích

**Thí dụ 4 (Khối A – A₁ năm 2013).** *Cho hình chóp $S.ABC$ có đáy là tam giác vuông tại $A$, $\widehat{ABC} = 30^\circ$, $\triangle SBC$ đều cạnh $a$ và nằm trong mặt phẳng vuông góc với đáy. Tính $d(C, (SAB))$ theo $a$.*

**Lời giải.** (h.6)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/436/figures/fig-04-hinh-6.svg' | relative_url }}" alt="Hình 6 — Thí dụ 4">
  <figcaption>Hình 6</figcaption>
</figure>

Ta sử dụng công thức $d(C, (SAB)) = \dfrac{3V_{S.ABC}}{S_{SAB}}$. Gọi $H$ là trung điểm $BC$, ta có $SH \perp (ABC)$ và $SH = \dfrac{a\sqrt{3}}{2}$.

Vì $BC = a, \widehat{ABC} = 30^\circ$ nên $AC = \dfrac{a}{2}, \; AB = \dfrac{a\sqrt{3}}{2} \Rightarrow S_{ABC} = \dfrac{a^2\sqrt{3}}{8}$ và $V_{S.ABC} = \dfrac{1}{3} SH \cdot S_{ABC} = \dfrac{a^3}{16}$.

Gọi $K$ là trung điểm $AB$. Do $HA = HB = HC$ và $SH \perp (ABC)$ nên $SA = SB \Rightarrow SK \perp AB$. Ta tính:

$$SK = \sqrt{SB^2 - KB^2} = \sqrt{a^2 - \frac{3a^2}{16}} = \frac{a\sqrt{13}}{4} \Rightarrow S_{SAB} = \frac{1}{2} SK \cdot AB = \frac{a^2\sqrt{39}}{16}.$$

Do đó $d(C, (SAB)) = \dfrac{3V_{S.ABC}}{S_{SAB}} = \dfrac{a\sqrt{39}}{13}$. $\blacksquare$

### Bài tập

1. Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình thang vuông tại $A$ và $B$, $AD = 2AB = 2BC = 2a$. Hai mặt phẳng $(SAB)$ và $(SAC)$ cùng vuông góc với đáy, góc giữa $SC$ và $(ABCD)$ bằng $45^\circ$. Gọi $H$ là hình chiếu vuông góc của $A$ trên $SB$. Tính $d(H, (SCD))$ theo $a$.
2. Cho hình lăng trụ đứng $ABC.A'B'C'$ có $AC = a, BC = 2a, \widehat{ACB} = 120^\circ$, đường thẳng $A'C$ tạo với $(ABB'A')$ góc $30^\circ$. Gọi $G'$ là trọng tâm $\triangle A'B'C'$, tính $d(G', (AA'B))$ theo $a$.
3. Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình thang cân, $AD = 2AB = 2BC = 2CD = 2a$. $SA \perp (ABCD)$ và góc giữa $(SCD)$ và $(ABCD)$ bằng $60^\circ$. Tính $d(AD, (SBC))$ theo $a$.
4. Cho hình chóp $S.ABC$ có đáy $ABC$ là tam giác vuông cân tại $B$, $AB = BC = 2a$; hai mặt phẳng $(SAB), (SAC)$ cùng vuông góc với $(ABC)$. Gọi $M$ là trung điểm $AB$, mặt phẳng qua $SM$ song song với $BC$ cắt $AC$ tại $N$. Biết góc giữa $(SBC)$ và $(ABC)$ bằng $60^\circ$. Tính $d(AB, SN)$ theo $a$.
5. *(Khối A – A₁ năm 2012)* Cho hình chóp $S.ABC$ có đáy là tam giác đều cạnh $a$. Hình chiếu vuông góc của $S$ trên $(ABC)$ là điểm $H \in AB$ sao cho $HA = 2HB$. Góc giữa $SC$ và $(ABC)$ bằng $60^\circ$. Tính $d(SA, BC)$ theo $a$.
6. Cho hình lăng trụ đều $ABC.A'B'C'$ có tất cả các cạnh bằng $a$. Gọi $M, N$ lần lượt là trung điểm $AA', BB'$. Tính $d(B'M, (ACN))$ theo $a$.
