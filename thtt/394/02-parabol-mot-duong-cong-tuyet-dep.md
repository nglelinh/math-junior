---
layout: thtt_article
title: "Parabol – một đường cong tuyệt đẹp"
slug: "02-parabol-mot-duong-cong-tuyet-dep"
section: "Dành cho Trung học cơ sở"
author: "Nguyễn Đức Hảo (GV THCS Lam Sơn, TP. Hồ Chí Minh)"
issue: 394
month: "04"
year: 2010
magazine_pages: "1–3, 31"
pages: "1–3, 31"
lang: vi
permalink: /thtt/394/02-parabol-mot-duong-cong-tuyet-dep/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/394/photos/header-thcs.webp' | relative_url }}" alt="Dành cho Trung học cơ sở">
</figure>

Với yêu cầu giảm tải kiến thức nên chương trình và sách giáo khoa (SGK) Toán 9 về nội dung Hàm số và đồ thị của hàm số $y = ax^2 \; (a \ne 0)$ chỉ có 2 tiết Lí thuyết và 2 tiết Luyện tập. Đa số các bài toán trong SGK và sách bài tập chú trọng vào kĩ năng vẽ đồ thị; giải thích các hiện tượng vật lí; các công thức hình học liên quan đến công thức $y = ax^2$.

Qua bài viết này, tác giả giới thiệu với bạn đọc một số tính chất đặc biệt của parabol $(P)$, giúp các em thấy được những gì "Có thể em chưa biết".

### I. Ý nghĩa hình học của parabol

**1.** *Trên mặt phẳng tọa độ $Oxy$ cho điểm $T\left(0; \dfrac{1}{4a}\right)$ ($a > 0$) và đường thẳng $d : y = -\dfrac{1}{4a}$. Gọi $M(x, y)$ là điểm sao cho $MT = MH$ với $H$ là hình chiếu của $M$ lên $d$.*

- *Tìm biểu thức liên hệ giữa $x$ và $y$ (Hình 1).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/394/figures/02-hinh-1.svg' | relative_url }}" alt="Hình 1 — Ý nghĩa hình học của parabol">
  <figcaption>Hình 1</figcaption>
</figure>

Vẽ $MK \perp Oy$. Ta có $KT^2 = (OK - OT)^2 = \left(y - \dfrac{1}{4a}\right)^2$; $MH = MI + IH = y + \dfrac{1}{4a}$ ($MH$ cắt $Ox$ tại $I$).

Ta có $MH^2 = MT^2 \Leftrightarrow MH^2 = MK^2 + KT^2 \Leftrightarrow \left(y + \dfrac{1}{4a}\right)^2 = x^2 + \left(y - \dfrac{1}{4a}\right)^2 \Leftrightarrow \dfrac{y}{a} = x^2 \Leftrightarrow y = ax^2$.

*Kết luận.* Tọa độ điểm $M$ thỏa mãn phương trình $y = ax^2$ nên điểm $M$ nằm trên đồ thị của hàm số $y = ax^2 \; (P)$.

**2. Xét bài toán ngược lại**

Với điểm $M$ bất kì trên $(P): y = ax^2$ và $H$ là hình chiếu của $M$ trên $d$ ta sẽ chứng minh $MT = MH$. Thật vậy

$$MT^2 = x^2 + \left(y - \frac{1}{4a}\right)^2 = x^2 + \left(ax^2 - \frac{1}{4a}\right)^2 = a^2x^4 + \frac{x^2}{2} + \frac{1}{16a^2} = \left(ax^2 + \frac{1}{4a}\right)^2,$$

$$MH^2 = \left(y + \frac{1}{4a}\right)^2 = \left(ax^2 + \frac{1}{4a}\right)^2.$$

Do đó $MT^2 = MH^2 \Leftrightarrow MT = MH$.

**Ý nghĩa hình học của Parabol.** *Parabol là quỹ tích các điểm $M$ có khoảng cách đến điểm $T$ cố định bằng khoảng cách đến một đường thẳng $(d)$ cố định.*

### II. Đường thẳng đặc biệt

Trên mặt phẳng tọa độ $Oxy$ cho $(P): y = ax^2$ và điểm $A(m; n)$.

**1. Viết phương trình đường thẳng $(D)$ qua $A$ và tiếp xúc với $(P)$**

PT đường thẳng $(D)$ qua $A$ với hệ số góc $k$ có dạng $y - n = k(x - m) \Leftrightarrow y = kx - km + n$.

Phương trình hoành độ giao điểm $(P)$ và $(D)$ là $ax^2 = kx - km + n \Leftrightarrow ax^2 - kx + km - n = 0$.

Ta có $\Delta = k^2 - 4amk + 4an$. Để $(D)$ tiếp xúc $(P)$ thì $\Delta = 0 \Leftrightarrow k^2 - 4amk + 4an = 0 \quad (*)$.

PT $(*)$ là PT bậc hai ẩn $k$ có nghiệm khi $\Delta' \ge 0 \Leftrightarrow 4a^2m^2 - 4an \ge 0 \Leftrightarrow a^2m^2 \ge an \quad (**)$. Với giá trị của $a, m, n$ cho trước thỏa mãn $(**)$ ta sẽ tìm được hai nghiệm $k_1 = 2am + \sqrt{\Delta'}$; $k_2 = 2am - \sqrt{\Delta'}$ của PT $(*)$ và xác định được hai tiếp tuyến $(D_1): y = k_1x - k_1m + n$; $(D_2): y = k_2x - k_2m + n$.

**2. Tính giá trị của $n$ theo $a$ để hai tiếp tuyến này vuông góc với nhau**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/394/figures/02-hinh-2.svg' | relative_url }}" alt="Hình 2 — Hai tiếp tuyến vuông góc kẻ từ A trên đường chuẩn">
  <figcaption>Hình 2</figcaption>
</figure>

Ta có $(D_1) \perp (D_2) \Leftrightarrow k_1\cdot k_2 = -1 \Leftrightarrow 4an = -1 \Leftrightarrow n = -\dfrac{1}{4a}$. Vậy $A$ nằm trên đường thẳng $d : y = -\dfrac{1}{4a}$ không phụ thuộc vào giá trị của $m$ (Hình 2).

Đảo lại, với $A\left(m; -\dfrac{1}{4a}\right)$, thì PT $(*)$ trở thành $k^2 - 4amk - 1 = 0$. PT này luôn có hai nghiệm phân biệt thỏa mãn $k_1\cdot k_2 = -1$ nên ta có hai tiếp tuyến $(D_1) \perp (D_2)$.

*Do đó: Đường thẳng $(d): y = -\dfrac{1}{4a}$ chính là quỹ tích của những điểm $A$ từ đó ta kẻ được hai tiếp tuyến vuông góc nhau đến $(P): y = ax^2$.*

### III. Tam giác vuông kì diệu

**1.** *Tiếp tục đi tìm tọa độ hai tiếp điểm $B$ và $C$ của hai tiếp tuyến vuông góc đến $(P)$ và chứng minh rằng đường thẳng $BC$ luôn đi qua $1$ điểm cố định.*

Xét PT hoành độ giao điểm của $(D_1)$ và $(D_2)$ với $(P): y = ax^2$:
- (PT1) $ax^2 - k_1x + k_1m + \dfrac{1}{4a} = 0 \Leftrightarrow 4a^2x^2 - 4ak_1x + 4ak_1m + 1 = 0 \Leftrightarrow (2ax - k_1)^2 = 0 \Leftrightarrow x = x_B = \dfrac{k_1}{2a} = \dfrac{2am + \sqrt{\Delta'}}{2a}$ ($\Delta' = 4a^2m^2 + 1$).
- (PT2) tương tự cho $x = x_C = \dfrac{k_2}{2a} = \dfrac{2am - \sqrt{\Delta'}}{2a}$. Do đó $x_B + x_C = 2m$.

Đường thẳng $BC$ có hệ số góc $p$ thỏa mãn $y_B - y_C = p(x_B - x_C) \Rightarrow ax_B^2 - ax_C^2 = p(x_B - x_C) \Rightarrow p = a(x_B + x_C) = 2am$.

Vậy PT đường thẳng $BC$ là

$$y - y_B = p(x - x_B) \Leftrightarrow y = 2amx + ax_B^2 - 2amx_B = 2amx + \frac{k_1^2 - 4amk_1}{4a} = 2amx + \frac{1}{4a}.$$

Suy ra $BC$ luôn đi qua điểm $T\left(0; \dfrac{1}{4a}\right)$ cố định.

**2. Bài toán đảo**

*Đường thẳng $(t)$ đi qua $T\left(0; \dfrac{1}{4a}\right)$ cắt parabol $(P): y = ax^2$ tại hai điểm $B$ và $C$. Chứng minh rằng hai tiếp tuyến tại $B$ và $C$ của $(P)$ vuông góc với nhau tại một điểm $A$ thuộc đường thẳng $d: y = -\dfrac{1}{4a}$.*

Đường thẳng $(t)$ có hệ số góc $p$ có phương trình $y = px + \dfrac{1}{4a}$. PT hoành độ giao điểm của $(t)$ và $(P)$ là $ax^2 - px - \dfrac{1}{4a} = 0$, có $\Delta = p^2 + 1 > 0$, nên $(t)$ luôn cắt $(P)$ tại hai điểm phân biệt $B, C$ với $x_B = \dfrac{p+\sqrt{\Delta}}{2a}$ và $x_C = \dfrac{p-\sqrt{\Delta}}{2a}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/394/figures/02-hinh-3.svg' | relative_url }}" alt="Hình 3 — Dây cung BC qua tiêu điểm T và hai tiếp tuyến vuông góc">
  <figcaption>Hình 3</figcaption>
</figure>

PT đường thẳng $(D_1)$ qua $B$ và tiếp xúc $(P)$ có hệ số góc $q$ thỏa mãn $y = qx - qx_B + y_B$. PT hoành độ giao điểm $ax^2 - qx + qx_B - y_B = 0$ có $\Delta = 0 \Leftrightarrow (q - 2ax_B)^2 = 0 \Leftrightarrow q = 2ax_B$. Tương tự hệ số góc của $(D_2)$ là $q' = 2ax_C$.

Ta có $q\cdot q' = 4a^2x_Bx_C = 4a^2\left(-\dfrac{1}{4a^2}\right) = -1$. Vậy $(D_1) \perp (D_2)$ (Hình 3).

Hoành độ giao điểm $A$ của $(D_1)$ và $(D_2)$ thỏa mãn $2ax_B x_A - 2ax_B^2 + y_B = 2ax_C x_A - 2ax_C^2 + y_C \Leftrightarrow x_A = \dfrac{x_B + x_C}{2} = \dfrac{p}{2a}$. Từ đó suy ra $y_A = 2ax_B\left(\dfrac{x_B+x_C}{2}\right) - 2ax_B^2 + ax_B^2 = ax_Bx_C = -\dfrac{1}{4a} \Rightarrow A\left(\dfrac{p}{2a}; -\dfrac{1}{4a}\right)$. Vậy $A$ nằm trên đường thẳng $(d): y = -\dfrac{1}{4a}$.

*Trong bài toán trên, nếu khai thác thêm ta sẽ chứng minh được:*
a) $AT \perp BC$.
b) Gọi $H$ và $K$ là giao điểm của $(D_1)$ và $(D_2)$ với trục hoành thì tứ giác $AHTK$ là hình chữ nhật.
c) Hai điểm đối xứng của $T$ qua $(D_1)$ và $(D_2)$ cũng nằm trên đường thẳng $y = -\dfrac{1}{4a}$.

Điểm $T\left(0; \dfrac{1}{4a}\right)$ gọi là **tiêu điểm** và đường thẳng đặc biệt $(d): y = -\dfrac{1}{4a}$ gọi là **đường chuẩn** của $(P): y = ax^2$.

### IV. Parabol – một đường cong tuyệt đẹp

**1.** *Trên mặt phẳng tọa độ $Oxy$, cho Parabol $(P): y = ax^2 \; (a > 0)$. Qua gốc tọa độ, vẽ hai tia vuông góc nhau cắt $(P)$ tại $A$ và $B$ (hai tia này không trùng với hai trục tọa độ). Chứng minh rằng khi góc vuông $AOB$ quay xung quanh $O$ thì đường thẳng $AB$ luôn đi qua một điểm cố định.*

*Cách giải.* Nếu PT đường thẳng $OA$ là $y = kx$ thì PT đường thẳng $OB$ là $y = -\dfrac{1}{k}x \; (k \ne 0)$. Từ đó tìm được $A\left(\dfrac{k}{a}; \dfrac{k^2}{a}\right)$; $B\left(-\dfrac{1}{ak}; \dfrac{1}{ak^2}\right)$. Khi đó tọa độ $A, B$ thỏa mãn PT $y = \dfrac{k^2-1}{k}x + \dfrac{1}{a}$. Nên đường thẳng $AB$ luôn đi qua điểm cố định $I\left(0; \dfrac{1}{a}\right)$.

**2.** *Kẻ $AH$ và $BK$ vuông góc với trục hoành ($H$ và $K$ thuộc $Ox$). Từ đó các bạn có thể khám phá thêm một điều lí thú nữa: "Tam giác $IHK$ vuông tại $I$ chăng?"*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/394/figures/02-hinh-4.svg' | relative_url }}" alt="Hình 4 — Góc vuông AOB và tam giác vuông IHK">
  <figcaption>Hình 4</figcaption>
</figure>

Thật vậy, hệ số góc của đường thẳng $IH$ là $\dfrac{y_I - y_H}{x_I - x_H} = \dfrac{y_I}{-x_A} = \dfrac{1}{a} : \left(-\dfrac{k}{a}\right) = -\dfrac{1}{k}$. Hệ số góc của đường thẳng $IK$ là $\dfrac{y_I - y_K}{x_I - x_K} = \dfrac{y_I}{-x_B} = \dfrac{1}{a} : \left(\dfrac{1}{ak}\right) = k$. Từ đó suy ra $IH \perp IK$ (Hình 4). Bạn đọc cũng có thể chứng minh rằng $\triangle OIK \sim \triangle OHI$, từ đó suy ra $\widehat{HIK} = 90^\circ$, hoặc có thể sử dụng định lí Pythagore đảo.

**3.** *Gọi $C$ là giao điểm của $IH$ và $OA$. Gọi $D$ là giao điểm của $IK$ và $OB$ thì tứ giác $ICOD$ là hình gì?*

**4. Bây giờ ta hãy thành lập bài toán ngược.** *Cho Parabol $y = ax^2$ trên mặt phẳng tọa độ $Oxy$ và điểm $I\left(0; \dfrac{1}{a}\right)$. Vẽ đường thẳng $(d)$ bất kì qua $I$ cắt hai nhánh của $(P)$ tại $A$ và $B$. Hãy chứng minh tam giác $OAB$ vuông tại $O$.*

Các em hãy tự giải phần 3 và 4 nhé!
