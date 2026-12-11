---
layout: thtt_article
title: "Đề thi tuyển sinh khối A năm 1994 trường ĐHTH Hà Nội"
slug: "06-de-thi-tuyen-sinh-khoi-a-1994-dhth-ha-noi"
section: "Dành cho các bạn chuẩn bị thi vào Đại học"
author: "Nguyễn Văn Mậu"
issue: 215
month: "5"
year: 1995
magazine_pages: "16–Bìa 3"
pages: "16–Bìa 3"
lang: vi
permalink: /thtt/215/06-de-thi-tuyen-sinh-khoi-a-1994-dhth-ha-noi/
---

*(Thời gian làm bài: 180 phút)*

## ĐỀ THI

### Phần bắt buộc

**Câu I.** Cho hàm số $y = \dfrac{x^2 + 2x + 2}{x + 1}$.
1. Khảo sát sự biến thiên và vẽ đồ thị $(C)$ của hàm số.
2. Giả sử đường thẳng $y = \dfrac{1}{2}x + m$ cắt đồ thị $(C)$ tại hai điểm $A, B$. Tìm quỹ tích trung điểm $I$ của đoạn $AB$ khi $m$ thay đổi.

**Câu II.**
1. Giải phương trình lượng giác:
   $$\sqrt{\cos 2x} + \sqrt{1 + \sin 2x} = \sqrt{\frac{\sin^3 x + \cos^3 x}{2}}.$$
2. Cho $\triangle ABC$ có 3 góc nhọn. $M$ là một điểm thuộc miền trong của tam giác. Gọi $x, y, z$ lần lượt là các khoảng cách từ $M$ đến các cạnh $BC, AC, AB$. Chứng minh rằng:
   $$\sqrt{x} + \sqrt{y} + \sqrt{z} \le \sqrt{\frac{a^2 + b^2 + c^2}{2R}},$$
   trong đó $a, b, c$ là 3 cạnh còn $R$ là bán kính vòng tròn ngoại tiếp của tam giác $ABC$. Khi nào đạt dấu bằng?

**Câu III.**
1. Xác định các giá trị $a, b$ để các phương trình sau tương đương với nhau:
   $$x^2 - 2(a - b)x + 2a^2 - b^2 = 0,$$
   $$x^2 + 2(a + b)x + a^2 + 2b^2 = 0.$$
2. Giải phương trình $2x^{\log_2 x} + 2x^{-3\log_8 x} - 5 = 0$.

### Phần tự chọn *(thí sinh chọn 1 trong 2 câu dưới đây)*

**Câu IVa.**
1. Cho $f(x)$ liên tục và $f(a + b - x) = f(x)$. Chứng minh rằng:
   $$\int_a^b x f(x)\,dx = \frac{a + b}{2} \int_a^b f(x)\,dx.$$
   Áp dụng để tính $I = \displaystyle\int_0^\pi x\sin^3 x\,dx$.
2. Trong không gian với hệ tọa độ Đề các vuông góc $Oxyz$ cho hai đường thẳng với phương trình tham số:
   $$(d_1): \begin{cases} x = 2t + 1, \\ y = t + 2, \\ z = 3t - 3; \end{cases} \qquad (d_2): \begin{cases} x = s + 2, \\ y = 2s - 3, \\ z = 3s + 1. \end{cases}$$
   a) Chứng tỏ rằng $(d_1), (d_2)$ là hai đường thẳng chéo nhau.
   b) Tính khoảng cách giữa $(d_1)$ và $(d_2)$.

**Câu IVb.**
1. Trong mặt phẳng $(P)$ cho $\triangle ABC$. Tìm quỹ tích các điểm $M$ trong $(P)$ sao cho diện tích $\triangle MAB$ = diện tích $\triangle MAC$.
2. Một thiết diện chia thể tích hình lập phương thành hai phần bằng nhau. Chứng minh rằng thiết diện đó đi qua tâm của hình lập phương.
3. Tính $\displaystyle\lim_{x \to 0} \frac{\sin(\sin x)}{x}$.

---

## ĐÁP ÁN

### Phần bắt buộc

#### Câu I
$$y = \frac{x^2 + 2x + 2}{x + 1} = x + 1 + \frac{1}{x + 1}.$$

1. Tập xác định: $\mathbb{R} \setminus \{-1\}$.
   $$y' = 1 - \frac{1}{(x + 1)^2} = 0 \iff (x + 1)^2 = 1 \Rightarrow \left[\begin{array}{l} x_1 = -2,\; y_1 = -2, \\ x_2 = 0,\; y_2 = 2. \end{array}\right.$$
   - Điểm cực đại $(-2; -2)$; Điểm cực tiểu $(0; 2)$.
   - Tiệm cận đứng: $x = -1$; Tiệm cận xiên: $y = x + 1$.
   - **Bảng biến thiên:**

| $x$ | $-\infty$ | | $-2$ | | $-1$ | | $0$ | | $+\infty$ |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| $y'$ | | $+$ | $0$ | $-$ | $\parallel$ | $-$ | $0$ | $+$ | |
| $y$ | $-\infty$ | $\nearrow$ | $-2$ | $\searrow$ | $-\infty \parallel +\infty$ | $\searrow$ | $2$ | $\nearrow$ | $+\infty$ |

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/215/figures/fig-10-dhth-do-thi.svg' | relative_url }}" alt="Đồ thị hàm số y = (x^2 + 2x + 2)/(x + 1)">
  <figcaption>Đồ thị hàm số $y = \dfrac{x^2 + 2x + 2}{x + 1}$</figcaption>
</figure>

2. Lập phương trình hoành độ giao điểm:
   $$\frac{x^2 + 2x + 2}{x + 1} = \frac{1}{2}x + m \qquad (1)$$
   Với $x \ne -1$ ta có:
   $$(1) \iff x^2 + 2x + 2 = (x + 1)\left(\frac{1}{2}x + m\right) \iff x^2 + (3 - 2m)x + 4 - 2m = 0 \qquad (*)$$
   Để $(*)$ có 2 nghiệm phân biệt:
   $$\Delta = 4m^2 - 4m - 7 \ge 0 \Rightarrow \left[\begin{array}{l} m \le \dfrac{1}{2} - \sqrt{2}, \\ m \ge \dfrac{1}{2} + \sqrt{2}. \end{array}\right.$$
   Tọa độ trung điểm $I$ của $AB$ là:
   $$x_I = \frac{x_A + x_B}{2} = \frac{2m - 3}{2} = m - \frac{3}{2} \Rightarrow m = x_I + \frac{3}{2},$$
   $$y_I = \frac{1}{2}x_I + m = \frac{1}{2}x_I + x_I + \frac{3}{2} = \frac{3}{2}(x_I + 1).$$
   Vậy quỹ tích $I$ là đường thẳng $y = \dfrac{3}{2}(x + 1)$ trừ ra một khoảng ứng với $-1 - \sqrt{2} < x < -1 + \sqrt{2}$.

#### Câu II

1. $\sqrt{\cos 2x} + \sqrt{1 + \sin 2x} = \sqrt{\dfrac{\sin^3 x + \cos^3 x}{2}}$ $(1)$.

   Điều kiện: $\begin{cases} \cos^2 x \ge \sin^2 x, \\ \sin x + \cos x \ge 0. \end{cases}$

   Phương trình tương đương:
   $$(1) \iff \sqrt{\sin x + \cos x}\left(\sqrt{\cos x - \sin x} + \sqrt{\sin x + \cos x} - \sqrt{\frac{2 - \sin 2x}{4}}\right) = 0.$$
   Xét hai trường hợp:
   - $(A)\;\; \sin x + \cos x = 0 \Rightarrow x = -\dfrac{\pi}{4} + k\pi \; (k \in \mathbb{Z})$.
   - $(B)\;\; \sqrt{\cos x - \sin x} + \sqrt{\sin x + \cos x} = \sqrt{\dfrac{2 - \sin 2x}{4}}$.

   Xét $(B)$ ta có:
   $$(\text{VT})^2 = \left(\sqrt{\cos x - \sin x} + \sqrt{\sin x + \cos x}\right)^2 \ge 2\cos x \ge \sqrt{2}$$
   (vì theo điều kiện ta có $\cos x \ge \dfrac{\sqrt{2}}{2}$), trong khi $(\text{VP})^2 = \dfrac{2 - \sin 2x}{4} \le \dfrac{3}{4}$. Vì vậy $(B)$ vô nghiệm.

   **Kết luận:** Nghiệm của $(1)$ là $x = -\dfrac{\pi}{4} + k\pi \; (k \in \mathbb{Z})$.

   *Chú ý:* Có thể biến đổi vế trái của $(B)$ như sau:
   $$\text{VT} = \sqrt[4]{2}\left(\sqrt{\cos\left(x + \frac{\pi}{4}\right)} + \sqrt{\sin\left(x + \frac{\pi}{4}\right)}\right) \ge \sqrt[4]{2}\left(\cos^2\left(x + \frac{\pi}{4}\right) + \sin^2\left(x + \frac{\pi}{4}\right)\right) = \sqrt[4]{2}.$$

2. Ta có $ax + by + cz = 2S = \dfrac{abc}{2R}$, suy ra:
   $$\frac{a^2 + b^2 + c^2}{2R} = \frac{(a^2 + b^2 + c^2)(ax + by + cz)}{abc} \ge \frac{(ab + bc + ca)}{abc}(ax + by + cz)$$
   $$= \left(\frac{1}{a} + \frac{1}{b} + \frac{1}{c}\right)(ax + by + cz) \ge (\sqrt{x} + \sqrt{y} + \sqrt{z})^2 \quad (\text{theo Bunhiacôpxki})$$
   $$\Rightarrow \sqrt{x} + \sqrt{y} + \sqrt{z} \le \sqrt{\frac{a^2 + b^2 + c^2}{2R}}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/215/figures/fig-11-dhth-cau2b.svg' | relative_url }}" alt="Tam giác nhọn ABC và điểm M với khoảng cách x, y, z đến ba cạnh">
  <figcaption>Hình vẽ Câu II.2</figcaption>
</figure>

   Dấu "$=$" xảy ra $\iff \begin{cases} a = b = c, \\ x = y = z, \end{cases}$ tức là khi và chỉ khi $\triangle ABC$ đều và $M$ là trọng tâm của $\triangle ABC$.

#### Câu III

1. Xét hai phương trình:
   $$x^2 - 2(a - b)x + 2a^2 - b^2 = 0, \qquad x^2 + 2(a + b)x + a^2 + 2b^2 = 0.$$
   - *Trường hợp 1:* Cả 2 phương trình có nghiệm và các nghiệm bằng nhau; theo Vi-ét ta có:
     $$\begin{cases} 2(a - b) = -2(a + b), \\ 2a^2 - b^2 = a^2 + 2b^2 \end{cases} \Rightarrow a = b = 0.$$
   - *Trường hợp 2:* Cả 2 phương trình cùng vô nghiệm:
     $$(1)\;\; \Delta'_1 = (a - b)^2 - (2a^2 - b^2) < 0 \iff a^2 - 2b^2 + 2ab > 0,$$
     $$(2)\;\; \Delta'_2 = (a + b)^2 - (a^2 + 2b^2) < 0 \iff b^2 - 2ab > 0.$$
     Vì $b = 0$ không thỏa mãn bất phương trình thứ 2 nên $(1), (2)$ tương đương với:
     $$(1')\;\; \left(\frac{a}{b}\right)^2 + 2\left(\frac{a}{b}\right) - 2 > 0 \iff \left[\begin{array}{l} \dfrac{a}{b} > -1 + \sqrt{3}, \\ \dfrac{a}{b} < -1 - \sqrt{3}, \end{array}\right.$$
     $$(2')\;\; 1 - 2\left(\frac{a}{b}\right) > 0 \iff \frac{a}{b} < \frac{1}{2}.$$
     Kết hợp lại được $\dfrac{a}{b} < -1 - \sqrt{3}$.

   **Kết luận:** $a = b = 0$ hoặc $\dfrac{a}{b} < -1 - \sqrt{3}$.

2. Phương trình $2x^{\log_2 x} + 2x^{-3\log_8 x} - 5 = 0$, điều kiện $x > 0$.

   Đặt $x^{\log_2 x} = t > 0$ (chú ý $3\log_8 x = \log_2 x$), ta được:
   $$2t + \frac{2}{t} - 5 = 0 \iff 2t^2 - 5t + 2 = 0 \Rightarrow \left[\begin{array}{l} t_1 = \dfrac{1}{2}, \\ t_2 = 2. \end{array}\right.$$
   Vì $x^{\log_2 x} = t \Rightarrow \log_2^2 x = \log_2 t \ge 0 \Rightarrow t \ge 1$. Vậy $t_1 = \dfrac{1}{2} < 1$ (loại); $t_2 = 2 \Rightarrow \log_2^2 x = \log_2 2 = 1 \Rightarrow \log_2 x = \pm 1$.

   **Đáp số:** $x_1 = \dfrac{1}{2},\; x_2 = 2$.

### Phần tự chọn

#### Câu IVa

1. Đổi biến $x = a + b - t \Rightarrow dx = -dt$:
   $$I = \int_a^b x f(x)\,dx = -\int_b^a (a + b - t) f(a + b - t)\,dt = \int_a^b (a + b)f(t)\,dt - \int_a^b t f(t)\,dt$$
   $$\Rightarrow I = \frac{a + b}{2} \int_a^b f(t)\,dt = \frac{a + b}{2} \int_a^b f(x)\,dx \quad (\text{đpcm}).$$
   Áp dụng cho $f(x) = \sin^3 x$, $a = 0, b = \pi$:
   $$I = \int_0^\pi x\sin^3 x\,dx = \frac{\pi}{2}\int_0^\pi \sin^3 x\,dx = -\frac{\pi}{2}\int_0^\pi (1 - \cos^2 x)\,d(\cos x) = -\frac{\pi}{2}\left(\cos x\Big|_0^\pi - \frac{\cos^3 x}{3}\Big|_0^\pi\right) = \frac{2\pi}{3}.$$

2. a) $(d_1)$ có véctơ chỉ phương $\vec{u} = (2, 1, 3)$; $(d_2)$ có véctơ chỉ phương $\vec{v} = (1, 2, 3)$. Hai véctơ $\vec{u}, \vec{v}$ không cộng tuyến nên $(d_1)$ và $(d_2)$ không song song với nhau. Mặt khác hệ phương trình
   $$\begin{cases} 2t + 1 = s + 2, \\ t + 2 = 2s - 3, \\ 3t - 3 = 3s + 1 \end{cases}$$
   với 2 ẩn là $t, s$ vô nghiệm nên không đồng phẳng. Vậy $(d_1), (d_2)$ chéo nhau.

   b) Xác định mặt phẳng $(P): Ax + By + Cz + D = 0$ đi qua $(d_1)$ và song song với $(d_2)$. Véctơ pháp tuyến $\vec{n} = (A, B, C)$ trực giao với $\vec{u}, \vec{v}$:
   $$\begin{cases} 2A + B + 3C = 0, \\ A + 2B + 3C = 0 \end{cases} \Rightarrow \text{chọn } \vec{n} = (1, 1, -1).$$
   Vì $(d_1) \subset (P)$ nên điểm $(1, 2, -3) \in (d_1)$ thuộc $(P) \Rightarrow 1 + 2 + 3 + D = 0 \Rightarrow D = -6$.
   Do đó $(P): x + y - z - 6 = 0$. Khoảng cách giữa $(d_1)$ và $(d_2)$ là khoảng cách từ điểm $(2, -3, 1) \in (d_2)$ đến $(P)$:
   $$\delta = \frac{|2 - 3 - 1 - 6|}{\sqrt{1^2 + 1^2 + (-1)^2}} = \frac{8}{\sqrt{3}} = \frac{8\sqrt{3}}{3}.$$

#### Câu IVb

1. $\text{dt}\,\triangle MAB = \text{dt}\,\triangle MAC \Rightarrow$ đường cao hạ từ $B, C$ đến đáy $MA$ bằng nhau $\Rightarrow$
   - $M \in$ đường thẳng song song $BC$ đi qua $A$ (trừ $A$); hoặc
   - $M \in$ đường trung tuyến kéo dài $AE$ (trừ $A$).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/215/figures/fig-12-dhth-cau4b1.svg' | relative_url }}" alt="Quỹ tích điểm M sao cho S(MAB) = S(MAC)">
  <figcaption>Hình vẽ Câu IVb.1</figcaption>
</figure>

2. - Nếu thiết diện đi qua tâm hình (hộp) lập phương thì chia đôi thể tích (do tính chất đối xứng).
   - Nếu thiết diện không qua tâm thì kẻ mặt phẳng song song với thiết diện và đi qua tâm $\Rightarrow$ gặp mâu thuẫn.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/215/figures/fig-13-dhth-cau4b2.svg' | relative_url }}" alt="Hình lập phương và thiết diện đi qua tâm O">
  <figcaption>Hình vẽ Câu IVb.2</figcaption>
</figure>

3. $\displaystyle\lim_{x \to 0} \frac{\sin(\sin x)}{x} = \lim_{x \to 0} \frac{\sin(\sin x)}{\sin x} \cdot \frac{\sin x}{x} = 1$.

---

## THANG ĐIỂM

**Phần bắt buộc (7,5 điểm):**
- **Câu I:** 1) 1,5 điểm (KXĐ: 0,25đ; $y'$, cực trị: 0,5đ; tiệm cận, bảng biến thiên: 0,5đ; đồ thị: 0,25đ). 2) 1,5 điểm (lập phương trình $x^2 + (3 - 2m)x + 4 - 2m = 0$: 0,5đ; phần còn lại: 1đ; thiếu hạn chế quỹ tích trừ 0,25đ).
- **Câu II:** 1) 1,5 điểm (nghiệm $\sin x + \cos x = 0$: 1đ; chứng minh $(B)$ vô nghiệm: 0,5đ). 2) 1 điểm (chứng minh bất đẳng thức: 0,75đ; dấu "$=$": 0,25đ).
- **Câu III:** 1) 1 điểm (mỗi trường hợp 0,5đ). 2) 1 điểm (giải phương trình bậc 2 theo $t$: 0,5đ; phần còn lại: 0,5đ).

**Phần tự chọn (2,5 điểm):**
- **Câu IVa:** 1) 1 điểm (chứng minh đẳng thức: 0,5đ; áp dụng tính $I$: 0,5đ). 2) a: 0,75đ; b: 0,75đ.
- **Câu IVb:** 1) 1 điểm (mỗi đường thuộc quỹ tích: 0,5đ). 2) 1 điểm (thuận, đảo mỗi phần 0,5đ). 3) 0,5 điểm.
