---
layout: thtt_article
title: "Về một bài toán dự tuyển IMO 1976"
slug: "07-ve-mot-bai-toan-du-tuyen-imo-1976"
section: "Bạn đọc tìm tòi"
author: "Nguyễn Minh Hà (GV THPT chuyên ĐHSP Hà Nội)"
issue: 440
month: "02"
year: 2014
magazine_pages: "11–14"
pages: "11–14"
lang: vi
permalink: /thtt/440/07-ve-mot-bai-toan-du-tuyen-imo-1976/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/440/photos/header-ban-doc-tim-toi.webp' | relative_url }}" alt="Bạn đọc tìm tòi">
</figure>

Trong kì thi IMO 1976 có một bài toán dự tuyển khá hay:

**Bài toán 1.** *Các đường phân giác $AA', BB', CC'$ của tam giác $ABC$ đồng quy tại $I$. Chứng minh rằng nếu bán kính đường tròn nội tiếp của **bốn** trong sáu tam giác $IAB', IAC', IBC', IBA', ICA', ICB'$ bằng nhau thì tam giác $ABC$ đều.*

Liệu có thể thay "bốn" bởi "ba" hay không? Một cách tự nhiên, bài toán sau được đặt ra.

**Bài toán 2.** *Các đường phân giác $AA', BB', CC'$ của tam giác $ABC$ đồng quy tại $I$. Chứng minh rằng nếu bán kính đường tròn nội tiếp của **ba** trong sáu tam giác $IAB', IAC', IBC', IBA', ICA', ICB'$ bằng nhau thì tam giác $ABC$ đều.*

Để thuận tiện, ta kí hiệu $r(XYZ)$, $d(X, \Delta)$ và $(X, r)$ theo thứ tự chỉ bán kính đường tròn nội tiếp tam giác $XYZ$, khoảng cách từ điểm $X$ tới đường thẳng $\Delta$ và đường tròn tâm $X$ bán kính $r$.

## Lời giải Bài toán 2

**Bổ đề 1.** *Các đường phân giác $BB', CC'$ của tam giác $ABC$ cắt nhau tại $I$. Nếu $r(IAC') = r(IAB')$ thì $AB = AC$.*

**Chứng minh.** Gọi $I_1, I_2$ theo thứ tự là tâm đường tròn nội tiếp các tam giác $IAC', IAB'$; $H_1, H_2$ theo thứ tự là hình chiếu của $I_1, I_2$ trên $AB, AC$ (h. 1).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/440/figures/fig-07-hinh-1.svg' | relative_url }}" alt="Hình 1 — Bổ đề 1">
  <figcaption>Hình 1</figcaption>
</figure>

Ta có $I_1 H_1 = r(IAC') = r(IAB') = I_2 H_2$; $\widehat{I_1 A H_1} = \dfrac{1}{2}\widehat{IAB} = \dfrac{1}{2}\widehat{IAC} = \widehat{I_2 A H_2}$. Do đó $\triangle A I_1 H_1 = \triangle A I_2 H_2 \Rightarrow A I_1 = A I_2$.

Kết hợp với $\widehat{I A I_1} = \dfrac{1}{2}\widehat{IAB} = \dfrac{1}{2}\widehat{IAC} = \widehat{I A I_2}$, suy ra $\triangle I A I_1 = \triangle I A I_2$. Do đó $\widehat{AIC'} = 2\widehat{A I I_1} = 2\widehat{A I I_2} = \widehat{AIB'}$. Vậy

$$\widehat{ACB} = 2\widehat{ACI} = 2(\widehat{AIC'} - \widehat{IAC}) = 2(\widehat{AIB'} - \widehat{IAB}) = 2\widehat{ABI} = \widehat{ABC}.$$

Từ đó suy ra $AB = AC$ (đpcm). $\blacksquare$

**Bổ đề 2.** *Các đường phân giác $BB', CC'$ của tam giác $ABC$ cắt nhau tại $I$. Nếu $r(IBC') = r(ICB')$ thì $AB = AC$.*

**Chứng minh.** Gọi $I_1, I_2$ theo thứ tự là tâm đường tròn nội tiếp các tam giác $IBC', ICB'$; $H_1, H_2$ theo thứ tự là hình chiếu của $I_1, I_2$ trên $BB', CC'$; $K_1, K_2$ theo thứ tự là giao điểm của $I_1 I_2$ với $AB, AC$ (h. 2).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/440/figures/fig-07-hinh-2.svg' | relative_url }}" alt="Hình 2 — Bổ đề 2">
  <figcaption>Hình 2</figcaption>
</figure>

Ta có $I_1 H_1 = r(IBC') = r(ICB') = I_2 H_2$; $\widehat{I_1 I H_1} = \widehat{I_1 I C'} = \widehat{I_2 I H_2}$. Do đó $\triangle I I_1 H_1 = \triangle I I_2 H_2 \Rightarrow I I_1 = I I_2$.

Kết hợp với $d(I_1, AB) = r(IBC') = r(ICB') = d(I_2, AC)$; $d(I, AB) = d(I, AC)$, theo định lí Thales ta có

$$K_1 I = \frac{I_1 I}{\dfrac{I_1 I}{K_1 I}} = \frac{I_1 I}{1 - \dfrac{K_1 I_1}{K_1 I}} = \frac{I_1 I}{1 - \dfrac{d(I_1, AB)}{d(I, AB)}} = \frac{I_2 I}{1 - \dfrac{d(I_2, AC)}{d(I, AC)}} = \frac{I_2 I}{1 - \dfrac{K_2 I_2}{K_2 I}} = K_2 I.$$

Từ $\widehat{I A K_1} = \widehat{I A K_2}$, suy ra $\widehat{A K_1 I} = \widehat{A K_2 I}$. Kết hợp với $\widehat{K_1 I B} = \widehat{I_1 I H_1} = \widehat{I_2 I H_2} = \widehat{K_2 I C}$, ta có

$$\widehat{ABC} = 2\widehat{K_1 B I} = 2(\widehat{A K_1 I} - \widehat{K_1 I B}) = 2(\widehat{A K_2 I} - \widehat{K_2 I C}) = 2\widehat{K_2 C I} = \widehat{ACB} \quad (\text{đpcm}). \quad \blacksquare$$

**Bổ đề 3.** *Nếu $r, h_a$ theo thứ tự là bán kính đường tròn nội tiếp và độ dài đường cao hạ từ $A$ của tam giác $ABC$ thì $\tan\dfrac{B}{2}\tan\dfrac{C}{2} = 1 - \dfrac{2r}{h_a}$.*

**Chứng minh.** Vì $r = 4R\sin\dfrac{A}{2}\sin\dfrac{B}{2}\sin\dfrac{C}{2}$ và $h_a = 2R\sin B\sin C$, ta có

$$1 - \frac{2r}{h_a} = 1 - \frac{2 \cdot 4R\sin\dfrac{A}{2}\sin\dfrac{B}{2}\sin\dfrac{C}{2}}{2R\sin B\sin C} = 1 - \frac{\sin\dfrac{A}{2}}{\cos\dfrac{B}{2}\cos\dfrac{C}{2}} = \frac{\cos\dfrac{B}{2}\cos\dfrac{C}{2} - \cos\dfrac{B + C}{2}}{\cos\dfrac{B}{2}\cos\dfrac{C}{2}} = \tan\frac{B}{2}\tan\frac{C}{2}. \quad \blacksquare$$

**Bổ đề 4.** *Các đường phân giác $BB', CC'$ của tam giác $ABC$ cắt nhau tại $I$. Khi đó*

$$r(IBA') = r(ICA') \Leftrightarrow \left[\begin{array}{l} B = C \\ \sin\dfrac{B}{2} + \sin\dfrac{C}{2} = 1. \end{array}\right.$$

**Chứng minh.** (h. 3) Dễ thấy $\widehat{IA'B} = \dfrac{A}{2} + C$; $\widehat{IA'C} = \dfrac{A}{2} + B$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/440/figures/fig-07-hinh-3.svg' | relative_url }}" alt="Hình 3 — Bổ đề 4 và 5">
  <figcaption>Hình 3</figcaption>
</figure>

Từ Bổ đề 3, chú ý $\dfrac{A + B + C}{2} = \dfrac{\pi}{2}$, các điều kiện sau tương đương:

1) $r(IBA') = r(ICA')$.
2) $\tan\dfrac{B}{4}\tan\left(\dfrac{A}{4} + \dfrac{C}{2}\right) = \tan\dfrac{C}{4}\tan\left(\dfrac{A}{4} + \dfrac{B}{2}\right)$.
3) $\sin\dfrac{B}{4}\cos\dfrac{C}{4}\sin\left(\dfrac{A}{4} + \dfrac{C}{2}\right)\cos\left(\dfrac{A}{4} + \dfrac{B}{2}\right) = \sin\dfrac{C}{4}\cos\dfrac{B}{4}\sin\left(\dfrac{A}{4} + \dfrac{B}{2}\right)\cos\left(\dfrac{A}{4} + \dfrac{C}{2}\right)$.
4) $\left(\sin\dfrac{B + C}{4} + \sin\dfrac{B - C}{4}\right)\left(1 - \sin\dfrac{B - C}{2}\right) = \left(\sin\dfrac{B + C}{4} - \sin\dfrac{B - C}{4}\right)\left(1 + \sin\dfrac{B - C}{2}\right)$.
5) $\sin\dfrac{B + C}{4}\sin\dfrac{B - C}{2} - \sin\dfrac{B - C}{4} = 0$.
6) $\sin\dfrac{B - C}{4}\left(2\sin\dfrac{B + C}{4}\cos\dfrac{B - C}{4} - 1\right) = 0 \Leftrightarrow \sin\dfrac{B - C}{4}\left(\sin\dfrac{B}{2} + \sin\dfrac{C}{2} - 1\right) = 0$.
7) $B = C$ hoặc $\sin\dfrac{B}{2} + \sin\dfrac{C}{2} = 1$ (đpcm). $\blacksquare$

**Bổ đề 5.** *Nếu $I$ là tâm đường tròn nội tiếp tam giác $ABC$ và $A'$ là giao điểm của $AI$ và $BC$ thì $\dfrac{IA'}{IA} = \dfrac{BC}{BA + CA}$.*

**Chứng minh.** (h. 3) Vì $\dfrac{IA'}{IA} = \dfrac{BA'}{BA} = \dfrac{CA'}{CA}$ nên $\dfrac{IA'}{IA} = \dfrac{BA' + CA'}{BA + CA} = \dfrac{BC}{BA + CA}$. $\blacksquare$

### Trở lại giải Bài toán 2

- **Trường hợp 1:** $r(IAC') = r(IAB') = r(IBA')$. Theo Bổ đề 1, $AB = AC$; theo Bổ đề 2, $CA = CB$. Vậy $\triangle ABC$ đều.

- **Trường hợp 2:** $r(IBA') = r(ICA') = r(ICB') = r_0$. Gọi $I_1, I_2, I_3$ là tâm nội tiếp của $IBA', ICA', ICB'$; $H_1, H_2$ là hình chiếu của $I_1, I_2$ trên $AA'$ (h. 4).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/440/figures/fig-07-hinh-4.svg' | relative_url }}" alt="Hình 4 — Trường hợp 2">
  <figcaption>Hình 4</figcaption>
</figure>

Vì $d(I_1, BC) = r_0 = d(I_2, BC)$ và $d(I_1, BB') = r_0 = d(I_3, BB')$ nên $I_1 I_2 \parallel BC$; $I_1 I_3 \parallel BB'$ (1). Vì $r(ICA') = r(ICB')$ nên theo Bổ đề 1, $CB = CA$. Kết hợp với $\widehat{ICA} = \widehat{ICB}$, ta có $I_2 I_3 \perp CI$; $AB \perp CI \Rightarrow I_2 I_3 \parallel AB$ (2).

Từ (1) và (2), do $\widehat{CBI} = \widehat{ABI}$ suy ra $\widehat{I_2 I_1 I_3} = \widehat{CBI} = \widehat{ABI} = \widehat{I_2 I_3 I_1}$, nên $\triangle I_1 I_2 I_3$ cân tại $I_2$. Vậy $2r_0 = I_2 I_3 = I_2 I_1 \ge I_1 H_1 + I_2 H_2 = r_0 + r_0 = 2r_0$, suy ra $I_2 I_1 \perp AA'$ (3). Từ (1) và (3) suy ra $BC \perp AA' \Rightarrow AB = AC$. Vậy $\triangle ABC$ đều.

- **Trường hợp 3:** $r(IBA') = r(ICA') = r(IAB')$. Theo Bổ đề 2, $A = B$; theo Bổ đề 4, $B = C$ hoặc $\sin\dfrac{B}{2} + \sin\dfrac{C}{2} = 1$.
  - Nếu $A = B$ và $B = C$ thì $\triangle ABC$ đều.
  - Nếu $A = B$ và $\sin\dfrac{B}{2} + \sin\dfrac{C}{2} = 1$, do $\dfrac{C}{2} = 90^\circ - A$ nên $\sin\dfrac{A}{2} = 1 - \cos A = 2\sin^2\dfrac{A}{2} \Rightarrow \sin\dfrac{A}{2} = \dfrac{1}{2} \Rightarrow A = B = C = 60^\circ$. Vậy $\triangle ABC$ đều.

- **Trường hợp 4:** $r(IAC') = r(IBA') = r(ICB') = r_0$. Gọi $I_1, I_2, I_3$ là tâm nội tiếp của $IAC', IBA', ICB'$; $M, N, P$ là giao điểm của $II_1, II_2, II_3$ với $AB, BC, CA$; $E, F$ là giao điểm của $MN, NP$ với $BI, MI$ (h. 5). Đặt $r(ABC) = r$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/440/figures/fig-07-hinh-5.svg' | relative_url }}" alt="Hình 5 — Trường hợp 4">
  <figcaption>Hình 5</figcaption>
</figure>

Vì $d(I_1, AA') = r_0 = d(I_2, AA')$ và tương tự, nên $I_1 I_2 \parallel AA'$; $I_2 I_3 \parallel BB'$; $I_3 I_1 \parallel CC'$ và $d(I, I_1 I_2) = d(I, I_2 I_3) = d(I, I_3 I_1) = r_0$ (1).

Mặt khác $\dfrac{I_1 M}{IM} = \dfrac{d(I_1, AB)}{d(I, AB)} = \dfrac{r(IAC')}{r(ABC)} = \dfrac{r(IBA')}{r(ABC)} = \dfrac{d(I_2, BC)}{d(I, BC)} = \dfrac{I_2 N}{IN}$, do đó $I_1 I_2 \parallel MN$. Tương tự $I_2 I_3 \parallel NP$; $I_3 I_1 \parallel PM$ (2). Từ (1) và (2) suy ra $MN \parallel AA'$; $NP \parallel BB'$; $PM \parallel CC'$ (3).

Ta có

$$d(I, MN) = \frac{IM}{II_1} r_0 = \frac{r_0}{1 - \dfrac{I_1 M}{IM}} = \frac{r_0}{1 - \dfrac{r_0}{r}} = \frac{rr_0}{r - r_0}.$$

Tương tự $d(I, NP) = d(I, PM) = \dfrac{rr_0}{r - r_0}$, nên $I$ là tâm đường tròn nội tiếp $\triangle MNP$ (4).

Từ (3) và (4), theo Bổ đề 5 suy ra

$$\frac{NP}{NM + PM} = \frac{IF}{IM} = \frac{EN}{EM} = \frac{IA'}{IA} = \frac{BC}{BA + CA} \Rightarrow \frac{NP}{BC} = \frac{NP + PM + MN}{BC + CA + AB}.$$

Tương tự cho hai cạnh còn lại, nên $\triangle MNP \backsim \triangle ABC \Rightarrow \widehat{M} = A, \widehat{N} = B, \widehat{P} = C$ (5). Mặt khác từ (3) suy ra $\widehat{M} = \widehat{AIC'} = \dfrac{A + C}{2}$, $\widehat{N} = \dfrac{B + A}{2}$, $\widehat{P} = \dfrac{C + B}{2}$ (6). Từ (5) và (6) suy ra $A = B = C$. Vậy $\triangle ABC$ đều. $\blacksquare$

*Lưu ý.* Có thể xem phép chứng minh trường hợp 2 trong TTT2, số 20, trang 19, 26 và phép chứng minh trường hợp 4 trong TH&amp;TT số 288, trang 16, 17.
