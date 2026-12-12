---
layout: thtt_article
title: "Nhiều cách giải cho một bài toán (Bài toán 69 & Bài toán 71)"
slug: "11-nhieu-cach-giai-cho-mot-bai-toan-69"
section: "Nhiều cách giải cho một bài toán"
author: "Nguyễn Hữu Văn – Lê Mai – Đào Văn Nam"
issue: 549
month: 3
year: 2023
magazine_pages: "44–45"
pages: "44–45"
lang: vi
permalink: /thtt/549/11-nhieu-cach-giai-cho-mot-bai-toan-69/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/549/photos/sec-nhieu-cach-giai.webp' | relative_url }}" alt="Chuyên mục Nhiều cách giải cho một bài toán">
</figure>

### Giải bài toán 69

**BÀI TOÁN 69.** *Cho hình chóp $S.ABC$ có đáy $ABC$ là tam giác vuông tại $B$, $AB = a$, $BC = 2a$. Cạnh bên $SA$ vuông góc với mặt phẳng đáy và $SA = a$. Gọi $M$ là trung điểm của $SC$. Tính côsin góc tạo bởi hai mặt phẳng $(MAB)$ và $(SAB)$.*

**Lời giải.** Gọi $\varphi = \widehat{((MAB), (SAB))}$.

**Cách 1.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/549/figures/fig-11-1.svg' | relative_url }}" alt="Hình vẽ Cách 1 Bài toán 69: Hình chóp S.ABC với trung điểm I, N">
</figure>

$(MAB) \cap (SAB) = AB$. Gọi $I$, $N$ lần lượt là trung điểm của $AB$ và $SB \Rightarrow IN \parallel SA$. Mà $SA \perp (ABC) \Rightarrow IN \perp (ABC) \Rightarrow NI \perp AB$ (1).

Ta có $\begin{cases} BC \perp AB \\ BC \perp SA \end{cases} \Rightarrow BC \perp (SAB)$. Lại có $MN \parallel BC \Rightarrow MN \perp (SAB) \Rightarrow MN \perp AB$ (2).

Từ (1), (2) suy ra $AB \perp (MNI) \Rightarrow MI \perp AB$ (3). Từ (1), (3) suy ra:
$$\widehat{((MAB), (SAB))} = (MI, NI) = \widehat{MIN}.$$
Ta có $NI = \dfrac{1}{2}SA = \dfrac{a}{2}$ và $MN = \dfrac{1}{2}BC = a \Rightarrow MI = \sqrt{NI^2 + NM^2} = \dfrac{a\sqrt{5} }{2}$.

Vậy $\cos\varphi = \cos\widehat{MIN} = \dfrac{NI}{MI} = \dfrac{1}{\sqrt{5} }$.

*Nhận xét:* Để chứng minh $MI \perp AB$ ta có thể lập luận: các tam giác $SAC$ và $SBC$ lần lượt vuông tại $A$ và $B$, có $M$ là trung điểm $SC \Rightarrow AM = BM = \dfrac{SC}{2} \Rightarrow \triangle MAB$ cân đỉnh $M \Rightarrow MI \perp AB$.

**Cách 2.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/549/figures/fig-11-2.svg' | relative_url }}" alt="Hình vẽ Cách 2, 3, 4 Bài toán 69: Kẻ MH vuông góc AC">
</figure>

Ta có $\sin\varphi = \dfrac{d(S, (MAB))}{d(S, AB)}$ với $d(S, AB) = SA = a$. Kẻ $MH \perp AC$ ($H \in AC$). Tam giác $MAB$ cân đỉnh $M$ suy ra:
$$S_{\triangle MAB} = \frac{1}{2}AB \cdot MI = \frac{1}{2}AB \cdot \sqrt{MH^2 + HI^2} = \frac{a^2\sqrt{5} }{4}.$$
Lại có $\dfrac{V_{SABM} }{V_{SABC} } = \dfrac{SM}{SC} = \dfrac{1}{2} \Rightarrow V_{SABM} = \dfrac{1}{2}V_{SABC} = \dfrac{1}{2}\cdot\dfrac{1}{3}\cdot SA\cdot\dfrac{1}{2}\cdot AB\cdot BC = \dfrac{a^3}{6} \Rightarrow d(S, (MAB)) = \dfrac{3V_{SABM} }{S_{\triangle MAB} } = \dfrac{2a}{\sqrt{5} }$.

Vậy $\sin\varphi = \dfrac{\frac{2a}{\sqrt{5} }}{a} = \dfrac{2}{\sqrt{5} } \Rightarrow \cos\varphi = \dfrac{1}{\sqrt{5} }$.

**Cách 3** *(sử dụng các kết quả ở 2 cách trên, hình cách 2).* Ta có:
$$\sin\varphi = \frac{3V_{SABM} \cdot AB}{2S_{SAB} \cdot S_{ABM} },$$
với $V_{SABM} = \dfrac{a^3}{6}$, $AB = a$, $S_{\triangle SAB} = \dfrac{a^2}{2}$, $S_{ABM} = \dfrac{a^2\sqrt{5} }{4} \Rightarrow \sin\varphi = \dfrac{2}{\sqrt{5} } \Rightarrow \cos\varphi = \dfrac{1}{\sqrt{5} }$.

**Cách 4** *(hình cách 2).* Gọi $\alpha = \widehat{((MAB), (ABC))}$. Theo cách 2, dễ nhận ra $\alpha = (IM, IH) = \widehat{MIH}$.

Ta có $\widehat{((SAB), (ABC))} = 90^\circ \Rightarrow \varphi = 90^\circ - \alpha \Rightarrow \cos\varphi = \sin\alpha = \dfrac{MH}{MI} = \dfrac{1}{\sqrt{5} }$.

**Cách 5.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/549/figures/fig-11-3.svg' | relative_url }}" alt="Hình vẽ Cách 5 Bài toán 69: Dựng hình lăng trụ đứng ABC.SB1C1">
</figure>

Dựng hình lăng trụ đứng $ABC.SB_1C_1$, ta có $(MAB) \equiv (C_1AB)$ và $(SAB) \equiv (SABB_1)$. Vậy $\varphi = \widehat{((C_1AB), (SABB_1))}$.

Vì $\begin{cases} BC \perp AB \\ BB_1 \perp AB \end{cases} \Rightarrow AB \perp (BCC_1B_1) \Rightarrow BC_1 \perp AB \Rightarrow \varphi = (BB_1, BC_1) = \widehat{B_1BC_1}$.

Ta có $BB_1 = SA = a$, $B_1C_1 = BC = 2a \Rightarrow BC_1 = a\sqrt{5}$. Vậy $\cos\varphi = \cos\widehat{B_1BC_1} = \dfrac{BB_1}{BC_1} = \dfrac{1}{\sqrt{5} }$.

**Cách 6.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/549/figures/fig-11-4.svg' | relative_url }}" alt="Hình vẽ Cách 6 Bài toán 69: Hình chiếu của tam giác MAB lên mặt phẳng (SAB)">
</figure>

Gọi $N$ là trung điểm của $SB$. Theo cách 1, ta có $MN \perp (SAB)$. Vậy $\triangle ABN$ là hình chiếu của $\triangle MAB$ trên $(SAB) \Rightarrow \cos\varphi = \dfrac{S_{\triangle ABN} }{S_{\triangle ABM} }$.

$S_{\triangle ABN} = \dfrac{1}{2}S_{\triangle SAB} = \dfrac{a^2}{4}$, $S_{\triangle ABM} = \dfrac{a^2\sqrt{5} }{4} \Rightarrow \cos\varphi = \dfrac{1}{\sqrt{5} }$.

**Cách 7.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/549/figures/fig-11-5.svg' | relative_url }}" alt="Hình vẽ Cách 7 Bài toán 69: Mặt phẳng (MDE) song song với (SAB)">
</figure>

Gọi $D$, $E$ lần lượt là trung điểm của $AC$ và $BC \Rightarrow (MDE) \parallel (SAB) \Rightarrow \widehat{((MAB), (SAB))} = \widehat{((MAB), (MDE))} = \varphi$.

Vì $M \in (MAB)$, $M \in (MDE)$, $AB \parallel DE$ nên giao tuyến của hai mặt phẳng $(MAB)$ và $(MDE)$ là đường thẳng $d$ đi qua $M$ và song song với $AB$, $DE$.

Ta có $\begin{cases} MI \perp d \\ MD \perp d \end{cases} \Rightarrow \varphi = (MI, MD) = \widehat{IMD} \Rightarrow \tan\varphi = \dfrac{ID}{MD} = \dfrac{a}{\frac{a}{2} } = 2 \Rightarrow \cos\varphi = \dfrac{1}{\sqrt{5} }$.

**Cách 8.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/549/figures/fig-11-6.svg' | relative_url }}" alt="Hình vẽ Cách 8 Bài toán 69: Gắn hệ trục tọa độ Oxyz">
</figure>

Dựng hình chữ nhật $ABCD$. Dựng hệ trục tọa độ như hình vẽ. Ta có:
$$A(0; 0; 0),\quad B(a; 0; 0),\quad D(0; 2a; 0),\quad S(0; 0; a) \Rightarrow C(a; 2a; 0) \Rightarrow M\left(\frac{a}{2}; a; \frac{a}{2}\right).$$
Gọi $\overrightarrow{n_1}$, $\overrightarrow{n_2}$ lần lượt là các vectơ pháp tuyến của hai mặt phẳng $(SAB)$ và $(ABM)$:
$$\overrightarrow{n_1} = \overrightarrow{BC} = (0; 2a; 0),\qquad \overrightarrow{n_2} = \left[\overrightarrow{AB}, \overrightarrow{AM}\right] = \left(0; \frac{a^2}{2}; a^2\right).$$
Suy ra $\cos\varphi = \left|\cos(\overrightarrow{n_1}, \overrightarrow{n_2})\right| = \dfrac{|\overrightarrow{n_1} \cdot \overrightarrow{n_2}|}{|\overrightarrow{n_1}| \cdot |\overrightarrow{n_2}|} = \dfrac{1}{\sqrt{5} }$.

— **Nguyễn Hữu Văn** *(GV THPT Quỳ Châu, Nghệ An)*

*Nhận xét:* Hoan nghênh bạn Phan Đại Hoàng (THPT chuyên Phan Bội Châu, Nghệ An) và bạn Nguyễn Hùng Cường (Bình Định) đã đóng góp lời giải. — **Lê Mai (Hà Nội)**

---

### Đề bài toán 71

*Mời các bạn gửi lời giải BÀI TOÁN 71 dưới đây về Tòa soạn Tạp chí TH&TT trước ngày 30.4.2023.*

**BÀI TOÁN 71.** Cho $m$ số thực dương $a_1, a_2, \dots, a_m$, $m \in \mathbb{N}$, $m \ge 2$ và $S = a_1 + a_2 + \dots + a_m$. Chứng minh rằng
$$\frac{a_1}{S - a_1} + \frac{a_2}{S - a_2} + \dots + \frac{a_m}{S - a_m} \ge \frac{m}{m - 1}.$$
— **Đào Văn Nam** *(GV THPT Phương Nam, Định Công, Hà Nội)*
