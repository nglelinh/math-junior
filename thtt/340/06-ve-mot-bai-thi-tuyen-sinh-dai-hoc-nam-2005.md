---
layout: thtt_article
title: "Về một bài thi tuyển sinh Đại học năm 2005"
slug: "06-ve-mot-bai-thi-tuyen-sinh-dai-hoc-nam-2005"
section: "Chuẩn bị thi vào Đại học"
author: "Đỗ Văn Đức"
issue: 340
month: "10"
year: 2005
magazine_pages: "7–8"
pages: "7–8"
lang: vi
permalink: /thtt/340/06-ve-mot-bai-thi-tuyen-sinh-dai-hoc-nam-2005/
---

*ĐỖ VĂN ĐỨC (GV THPT chuyên Lương Văn Tụy, Ninh Bình)*

Trong kì thi tuyển sinh Đại học, Cao đẳng năm 2005, đề thi toán khối D câu III (phần 1) có nội dung:

*Trong mặt phẳng với hệ tọa độ $Oxy$ cho điểm $C(2; 0)$ và elíp $(E)$ có phương trình $\dfrac{x^2}{4} + y^2 = 1$. Tìm tọa độ các điểm $A, B$ thuộc $(E)$, biết rằng hai điểm $A, B$ đối xứng với nhau qua trục hoành và $\triangle ABC$ đều.*

Trong bài trên điều kiện $A, B$ đối xứng qua trục hoành thực ra có thể suy ra từ điều kiện $\triangle ABC$ đều. Sau đây ta giải bài toán mà không cần điều kiện đối xứng đó, đồng thời xét thêm một số bài toán cực trị gắn với elíp $(E)$.

### Bài toán

*Trong mặt phẳng với hệ tọa độ $Oxy$ cho điểm $C(2; 0)$ và elíp $(E)$ có phương trình $\dfrac{x^2}{4} + y^2 = 1$. Xác định vị trí các điểm $A, B$ trên $(E)$ thỏa mãn một trong các điều kiện sau:*

1. Tam giác $CAB$ đều.
2. $CA = CB$ và tam giác $CAB$ có diện tích lớn nhất.
3. $CA = CB$ và góc $ACB$ bằng $90^\circ$.
4. $CA = CB$ và tam giác $CAB$ có chu vi lớn nhất.
5. Tam giác $CAB$ có góc $ACB$ bằng $90^\circ$ và có diện tích lớn nhất.

### Lời giải

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/340/figures/tsdh-elip-cab.svg' | relative_url }}" alt="Tam giác CAB nội tiếp elíp x^2/4 + y^2 = 1 với C(2, 0)">
  <figcaption>Tam giác $CAB$ trên elíp $(E)$</figcaption>
</figure>

Trước hết ta chứng minh với $A \ne B$ và $CA = CB$ thì $A, B$ đối xứng nhau qua trục $Ox$.

Thật vậy, $A(x_0; y_0), B(x_1; y_1)$ thuộc $(E)$ và $CA = CB$ khi và chỉ khi

$$\begin{cases}
\dfrac{x_0^2}{4} + y_0^2 = \dfrac{x_1^2}{4} + y_1^2 = 1 \\
(x_0 - 2)^2 + y_0^2 = (x_1 - 2)^2 + y_1^2 \quad (*)
\end{cases}
\Rightarrow \begin{cases}
x_0^2 - x_1^2 = 4(y_1^2 - y_0^2) \\
(x_0 - 2)^2 - (x_1 - 2)^2 = y_1^2 - y_0^2
\end{cases}$$

$$\Rightarrow x_0^2 - x_1^2 = 4\left[(x_0 - 2)^2 - (x_1 - 2)^2\right] \Leftrightarrow (x_0 - x_1)\left[3(x_0 + x_1) - 16\right] = 0. \qquad (**)$$

Vì $-2 < x_0, x_1 < 2$ nên $(**) \Leftrightarrow x_0 = x_1$. Khi đó từ $(*)$ có $y_0^2 = y_1^2$, do $A \ne B$ nên $y_1 = -y_0$. Suy ra $B(x_0; -y_0)$, tức $A, B$ đối xứng qua $Ox$. Gọi $H$ là trung điểm $AB$ thì $H(x_0; 0)$.

#### 1) $\triangle CAB$ đều

$$\triangle CAB \text{ đều} \Leftrightarrow CH = \frac{AB\sqrt{3}}{2} \Leftrightarrow 2 - x_0 = \sqrt{3}|y_0| \Leftrightarrow |y_0| = \frac{2 - x_0}{\sqrt{3}}.$$

Vì $A, B \in (E)$ nên $\dfrac{x_0^2}{4} + \dfrac{(2 - x_0)^2}{3} = 1 \Leftrightarrow 7x_0^2 - 16x_0 + 4 = 0 \Rightarrow x_0 = \dfrac{2}{7}$ (loại $x_0 = 2$), dẫn đến $|y_0| = \dfrac{4\sqrt{3}}{7}$.

Vậy $A\left(\dfrac{2}{7}; \dfrac{4\sqrt{3}}{7}\right), B\left(\dfrac{2}{7}; -\dfrac{4\sqrt{3}}{7}\right)$ hoặc ngược lại.

#### 2) $CA = CB$ và $S_{\triangle CAB}$ lớn nhất

$$S_{\triangle CAB} = \frac{1}{2}AB \cdot CH = (2 - x_0)|y_0| = (2 - x_0)\sqrt{\frac{4 - x_0^2}{4}} = \frac{1}{2\sqrt{3}}\sqrt{(2 - x_0)^3(6 + 3x_0)} \le \frac{1}{2\sqrt{3}}\left[\frac{3(2 - x_0) + 6 + 3x_0}{4}\right]^2 = \frac{3\sqrt{3}}{2}.$$

Đẳng thức xảy ra $\Leftrightarrow 2 - x_0 = 6 + 3x_0 \Leftrightarrow x_0 = -1 \Rightarrow |y_0| = \dfrac{\sqrt{3}}{2}$. Có 2 nghiệm $A\left(-1; \dfrac{\sqrt{3}}{2}\right), B\left(-1; -\dfrac{\sqrt{3}}{2}\right)$ và hoán vị.

#### 3) $CA = CB$ và $\widehat{ACB} = 90^\circ$

Ta có $HA = HC \Leftrightarrow |y_0| = 2 - x_0 \Leftrightarrow \sqrt{4 - x_0^2} = 2(2 - x_0) \Rightarrow x_0 = \dfrac{6}{5}$ (loại $x_0 = 2$) $\Rightarrow |y_0| = \dfrac{4}{5}$. Từ đó $A\left(\dfrac{6}{5}; \dfrac{4}{5}\right), B\left(\dfrac{6}{5}; -\dfrac{4}{5}\right)$ và hoán vị.

#### 4) $CA = CB$ và chu vi $\triangle CAB$ lớn nhất

Chu vi $\triangle CAB$ là:

$$2p = 2CA + AB = 2\sqrt{(2 - x_0)^2 + y_0^2} + 2|y_0| = \sqrt{2 - x_0}\left(\sqrt{10 - 3x_0} + \sqrt{2 + x_0}\right)$$

$$= \sqrt{2 - x_0}\left[\sqrt{10 - 3x_0} + \frac{\sqrt{(4 + \sqrt{13})(2 + x_0)}}{\sqrt{4 + \sqrt{13}}}\right].$$

Áp dụng BĐT Bu-nhi-a-cốp-xki cho hai bộ số $\left(1; \dfrac{1}{\sqrt{4 + \sqrt{13}}}\right)$ và $\left(\sqrt{10 - 3x_0}; \sqrt{(4 + \sqrt{13})(2 + x_0)}\right)$:

$$2p \le \sqrt{2 - x_0}\sqrt{\left(1 + \frac{1}{4 + \sqrt{13}}\right)\left[10 - 3x_0 + (4 + \sqrt{13})(2 + x_0)\right]}$$

$$= \sqrt{\frac{5 + \sqrt{13}}{(4 + \sqrt{13})(1 + \sqrt{13})}} \cdot \sqrt{(2 - x_0)(1 + \sqrt{13})} \cdot \sqrt{18 + 2\sqrt{13} + (1 + \sqrt{13})x_0}.$$

Áp dụng BĐT $ab \le \dfrac{1}{2}(a^2 + b^2)$:

$$2p \le \frac{1}{2}\sqrt{\frac{5 + \sqrt{13}}{(4 + \sqrt{13})(1 + \sqrt{13})}} \cdot (20 + 4\sqrt{13}) = 2\sqrt{\frac{(5 + \sqrt{13})^3}{(4 + \sqrt{13})(1 + \sqrt{13})}}.$$

Đẳng thức xảy ra khi và chỉ khi $x_0 = \dfrac{-8}{1 + \sqrt{13}} \Rightarrow |y_0| = \dfrac{\sqrt{2(\sqrt{13} - 1)}}{1 + \sqrt{13}}$.

#### 5) $\widehat{ACB} = 90^\circ$ và $S_{\triangle CAB}$ lớn nhất

Đường thẳng $AC$ có PT $y = k(x - 2)$ ($x \ne 2$), giao với $(E)$ cho $(4k^2 + 1)x^2 - 16k^2 x + 16k^2 - 4 = 0 \Rightarrow x_A = \dfrac{8k^2 - 2}{4k^2 + 1}$, suy ra

$$CA^2 = (x_A - 2)^2(k^2 + 1) = \frac{16(k^2 + 1)}{(4k^2 + 1)^2}.$$

Vì $CB \perp CA$ nên $CB$ có hệ số góc $-\dfrac{1}{k}$, tương tự $CB^2 = \dfrac{16(k^2 + 1)k^2}{(4 + k^2)^2}$. Do đó:

$$S_{ABC} = \frac{1}{2}CA \cdot CB = \frac{8k(k^2 + 1)}{(k^2 + 4)(4k^2 + 1)} \quad (k > 0).$$

Để ý rằng

$$S_{ABC} - \frac{16}{25} = \frac{8(k - 1)^2(-8k^2 + 9k - 8)}{25(k^2 + 4)(4k^2 + 1)} \le 0.$$

Đẳng thức xảy ra khi và chỉ khi $k = 1$, nên $\max S_{ABC} = \dfrac{16}{25}$ (nguyên bản in nhầm $\dfrac{16}{15}$ ở dòng kết luận) $\Leftrightarrow k = 1$. Từ đó $A\left(\dfrac{6}{5}; -\dfrac{4}{5}\right), B\left(\dfrac{6}{5}; \dfrac{4}{5}\right)$ và hoán vị.
