---
layout: thtt_article
title: "Giúp bạn tự ôn thi: Hướng dẫn giải Đề ôn luyện số 4"
slug: "04-huong-dan-giai-de-on-luyen-so-4"
section: "Chuẩn bị thi vào Đại học"
author: "Nguyễn Thanh Giang (GV THPT chuyên Hưng Yên)"
issue: 336
month: "06"
year: 2005
magazine_pages: "5–7"
pages: "5–7"
lang: vi
permalink: /thtt/336/04-huong-dan-giai-de-on-luyen-so-4/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/336/photos/banner-dai-hoc.webp' | relative_url }}" alt="Chuyên mục Chuẩn bị thi vào Đại học">
</figure>

*(Đề đã đăng trên THTT số 335, tháng 5 năm 2005)*

**Câu I.**
1) Bạn đọc tự giải.
2) Giả sử $(d)$ có PT: $y = ax + b$. Gọi $x_1, x_2, x_3$ lần lượt là hoành độ các điểm $A, B, C$ thuộc $(d)$. Tiếp tuyến với đồ thị $(C)$ của hàm số tại $A$ có PT:
$$y = (3x_1^2 - 3)(x - x_1) + x_1^3 - 3x_1 + 2. \tag{$d_1$}$$
PT hoành độ giao điểm của $(d_1)$ và $(C)$ là:
$$x^3 - 3x + 2 = (3x_1^2 - 3)(x - x_1) + x_1^3 - 3x_1 + 2 \Leftrightarrow (x - x_1)^2(x + 2x_1) = 0$$
$\Rightarrow (d_1)$ cắt $(C)$ lần nữa tại điểm $A'$ có hoành độ $x'_1 = -2x_1$. Tương tự hoành độ $B', C'$ lần lượt là $x'_2 = -2x_2$; $x'_3 = -2x_3$.
$A, B, C$ có hoành độ $x_i$ thỏa mãn phương trình $ax_i + b = x_i^3 - 3x_i + 2$ ($i = 1, 2, 3$) $(*)$, mà $x_i = -\dfrac{x'_i}{2}$ ($i = 1, 2, 3$), do đó từ $(*)$ suy ra:
$$(x'_i)^3 - 3x'_i + 2 = (9 + 4a)x'_i + 18 - 8b \quad \text{hay} \quad y'_i = (4a + 9)x'_i + (18 - 8b) \quad (\text{vì } A', B', C' \in (C)).$$
Tọa độ $(x'_i, y'_i)$ ($i = 1, 2, 3$) của các điểm $A', B', C'$ thỏa mãn phương trình $y = (4a + 9)x + (18 - 8b)$ $(d')$ nên $A', B', C'$ thuộc đường thẳng $(d')$ (đpcm).

**Câu II.**
1) ĐK: $|x|, |y| \le 1$.
$$\begin{cases} \sqrt{1 - y^2} = 1 - x \\ \sqrt{1 - x^2} = \sqrt{3} - y \end{cases} \Leftrightarrow \begin{cases} x^2 - 2x + y^2 = 0 \\ x^2 - 2\sqrt{3}y + y^2 = -2 \end{cases} \Leftrightarrow \begin{cases} x = \sqrt{3}y - 1 \\ 4y^2 - 4\sqrt{3}y + 3 = 0 \end{cases} \Leftrightarrow \begin{cases} x = \sqrt{3}y - 1 \\ (2y - \sqrt{3})^2 = 0. \end{cases}$$
Vậy hệ có nghiệm $(x; y) = \left(\dfrac{1}{2}; \dfrac{\sqrt{3}}{2}\right)$. *(Có thể giải nhờ phương pháp lượng giác bằng cách đặt $x = \cos\alpha, y = \cos\gamma$ với $\alpha, \gamma \in [0, \pi]$.)*

2) ĐK: $0 < x \notin \left\{\dfrac{1}{4}; \dfrac{1}{16}; 2\right\}$. Dễ thấy $x = 1$ là một nghiệm của bất PT đã cho. Với $x \ne 1$, đặt $\log_x 2 = t$. BPT đang xét trở thành:
$$\frac{10}{1 + 2t} + \frac{21}{1 + 4t} \ge \frac{6}{1 - t} \Leftrightarrow \frac{(2t - 1)(13t + 5)}{(1 + 2t)(1 + 4t)(1 - t)} \le 0$$
$$\Leftrightarrow \begin{bmatrix} -\dfrac{1}{2} < t \le -\dfrac{5}{13} \\ -\dfrac{1}{4} < t \le \dfrac{1}{2} \\ t > 1 \end{bmatrix} \Leftrightarrow \begin{bmatrix} -\dfrac{13}{5} \le \log_2 x < -2 \\ \log_2 x \ge 2 \text{ hoặc } \log_2 x < -4 \\ 0 < \log_2 x < 1 \end{bmatrix} \Leftrightarrow \begin{bmatrix} \dfrac{1}{4\sqrt[5]{8}} \le x < \dfrac{1}{4} \\ x \ge 4 \\ 0 < x < \dfrac{1}{16} \\ 1 < x < 2. \end{bmatrix}$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/336/figures/dai-hoc-bpt-dau.svg' | relative_url }}" alt="Trục xét dấu bất phương trình Câu II.2">
</figure>

Vậy BPT có tập nghiệm hợp của các khoảng trên và $x = 1$.

**Câu III.**
1) Kí hiệu $S$ là diện tích tam giác $ABC$, ta có $S = \dfrac{1}{2}bc\sin A = \dfrac{bc\sqrt{15}}{16}$. Do $S = \dfrac{a^2\sqrt{15}}{4}$ nên $bc = 4a^2 \quad (1)$.
Lại có $a^2 = b^2 + c^2 - 2bc\cos A = (b + c)^2 - \dfrac{15}{4}bc \Rightarrow a^2 = (b + c)^2 - 15a^2 \Rightarrow b + c = 4a \quad (2)$.
Từ (1) và (2) có $\dfrac{b + c}{bc} = \dfrac{1}{a} \Leftrightarrow \dfrac{1}{b} + \dfrac{1}{c} = \dfrac{1}{a}$. Nhân $2S$ vào hai vế suy ra $h_b + h_c = h_a$.

2) Hàm số $y = f(x) = \sin\dfrac{x}{2}\left(1 + 6\cos\dfrac{x}{2}\right) = \sin\dfrac{x}{2} + 3\sin x$ tuần hoàn chu kì $4\pi$. Xét $x \in [0, 4\pi]$, có:
$$y' = \frac{1}{2}\cos\frac{x}{2} + 3\cos x = 0 \Leftrightarrow 12\cos^2\frac{x}{2} + \cos\frac{x}{2} - 6 = 0 \Leftrightarrow \begin{bmatrix} \cos\dfrac{x}{2} = \dfrac{2}{3} \\ \cos\dfrac{x}{2} = -\dfrac{3}{4}. \end{bmatrix}$$
Suy ra $\max_{\mathbb{R}} y = \max\left\{\dfrac{5\sqrt{5}}{3}; \dfrac{7\sqrt{7}}{8}; 0\right\} = \dfrac{5\sqrt{5}}{3}$. Giá trị lớn nhất đạt được khi $\sin\dfrac{x}{2} = \dfrac{\sqrt{5}}{3}$ và $\cos\dfrac{x}{2} = \dfrac{2}{3} > 0$, tức $x = 2\alpha_0 + k4\pi$ ($k \in \mathbb{Z}$, với $\sin\alpha_0 = \dfrac{\sqrt{5}}{3}, 0 < \alpha_0 < \dfrac{\pi}{2}$).

**Câu IV.**
1) Có các véctơ pháp tuyến $\vec{n}_1 = (2, -1)$ và $\vec{n}_2 = (1, 2)$ nên $\vec{n}_1 \cdot \vec{n}_2 = 0$, suy ra $(d_1) \perp (d_2)$. Gọi $I$ là giao điểm của $(d_1)$ và $(d_2)$ thì $I(1; 3)$. Đường thẳng $(t)$ qua gốc tọa độ $O$ tạo với $(d_1), (d_2)$ tam giác cân đỉnh $I \Leftrightarrow (t)$ vuông góc với phân giác của góc tạo bởi $(d_1)$ và $(d_2)$.
PT phân giác góc tạo bởi $(d_1)$ và $(d_2)$:
$$\frac{|2x - y + 1|}{\sqrt{5}} = \frac{|x + 2y - 7|}{\sqrt{5}} \Leftrightarrow \begin{bmatrix} x - 3y + 8 = 0 & (\Delta_1) \\ 3x + y - 6 = 0 & (\Delta_2). \end{bmatrix}$$
- **TH1:** $(t_1) \perp (\Delta_1)$ và qua $O$: $3x + y = 0 \Rightarrow y = -3x$. Giao với $(d_1)$ tại $A\left(-\dfrac{1}{5}; \dfrac{3}{5}\right) \Rightarrow S_{IAB} = \dfrac{1}{2}IA^2 = \dfrac{18}{5}$ (đvdt).
- **TH2:** $(t_2) \perp (\Delta_2)$ và qua $O$: $x - 3y = 0 \Rightarrow y = \dfrac{1}{3}x$. Giao với $(d_1)$ tại $A_1\left(-\dfrac{3}{5}; -\dfrac{1}{5}\right) \Rightarrow S_{IA_1B_1} = \dfrac{1}{2}IA_1^2 = \dfrac{32}{5}$ (đvdt).

2) **Cách 1 (PP tổng hợp):** Chú ý $\triangle ABC, \triangle A_1B_1C_1$ là các tam giác đều cạnh bằng $a$. Dựng mặt phẳng qua $DE$ song song với $A_1F$ là $(ADE)$ thì $d(A_1F, DE) = d(A_1F, (ADE))$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/336/figures/dai-hoc-lang-tru.svg' | relative_url }}" alt="Hình lăng trụ tam giác Câu IV.2">
</figure>

Kẻ $EJ \perp A_1F$ thì $J$ là trung điểm của $A_1F$ (1). Kẻ $JI \perp A_1A$ trong $\text{mp}(AA_1F)$ thì $IJ \perp A_1F$ và $I$ là trung điểm của $AD$ (2). Từ (1), (2) có $\text{mp}(EIJ) \perp A_1F$. Trong $\text{mp}(EIJ)$ kẻ $JK \perp IE$ ta có $JK = d(A_1F, (ADE))$.
Ta có $JE = B_1C_1/4 = a/4$; $JI = a$. Trong $\triangle AIE$ có $IE = \sqrt{AE^2 - AI^2} = \sqrt{AA_1^2 + A_1E^2 - AD^2/4} = \dfrac{a\sqrt{17}}{4}$.
Trong $\triangle JIE$ có $JK = \dfrac{IJ \cdot JE}{IE} = \dfrac{a\sqrt{17}}{17}$.

**Cách 2 (PP tọa độ):** Chọn hệ trục $Oxyz$ sao cho $O \equiv A_1$, các trục như hình vẽ và đơn vị trên mỗi trục bằng $a$:
$$A_1(0;0;0),\; F\left(0;\frac{\sqrt{3}}{2};0\right),\; D\left(0;\frac{\sqrt{3}}{2};1\right),\; E\left(\frac{1}{4};\frac{\sqrt{3}}{4};0\right).$$
$$\overrightarrow{ED} = \left(-\frac{1}{4};\frac{\sqrt{3}}{4};1\right),\; \overrightarrow{A_1F} = \left(0;\frac{\sqrt{3}}{2};0\right),\; \overrightarrow{A_1E} = \left(\frac{1}{4};\frac{\sqrt{3}}{4};0\right),\; [\overrightarrow{ED}; \overrightarrow{A_1F}] = \left(-\frac{\sqrt{3}}{2}; 0; -\frac{\sqrt{3}}{8}\right).$$
$$d(A_1F; DE) = \frac{|[\overrightarrow{ED}; \overrightarrow{A_1F}] \cdot \overrightarrow{A_1E}|}{|[\overrightarrow{ED}; \overrightarrow{A_1F}]|} = \frac{\sqrt{17}}{17}.$$
Vậy khoảng cách giữa $A_1F$ và $DE$ là $\dfrac{a\sqrt{17}}{17}$.

**Câu V.**
$$I = \int_0^{\pi/2}\frac{dx}{(1 + \cos x)e^x} - \int_0^{\pi/2}\frac{\sin x\,dx}{(1 + \cos x)e^x} = I_1 - I_2.$$
Xét $I_1 = \displaystyle\int_0^{\pi/2}\frac{dx}{2e^x\cos^2(x/2)}$. Đặt $u = e^{-x} \Rightarrow du = -e^{-x}dx$ và $dv = \dfrac{dx}{2\cos^2(x/2)} \Rightarrow v = \operatorname{tg}(x/2)$:
$$\Rightarrow I_1 = \left.\frac{\operatorname{tg}(x/2)}{e^x}\right|_0^{\pi/2} + \int_0^{\pi/2}\frac{\operatorname{tg}(x/2)\,dx}{e^x}.$$
Mặt khác $I_2 = \displaystyle\int_0^{\pi/2}\frac{2\sin(x/2)\cos(x/2)}{2e^x\cos^2(x/2)}\,dx = \int_0^{\pi/2}\frac{\operatorname{tg}(x/2)}{e^x}\,dx$.
Do đó $I = I_1 - I_2 = \left.\dfrac{\operatorname{tg}(x/2)}{e^x}\right|_0^{\pi/2} = \dfrac{1}{e^{\pi/2}}$.
