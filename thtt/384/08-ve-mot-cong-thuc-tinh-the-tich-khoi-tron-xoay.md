---
layout: thtt_article
title: "Về một công thức tính thể tích khối tròn xoay"
slug: "08-ve-mot-cong-thuc-tinh-the-tich-khoi-tron-xoay"
section: "Diễn đàn dạy học toán"
author: "Đỗ Bá Chủ (GV THPT Đông Hưng Hà, Thái Bình)"
issue: 384
month: "06"
year: 2009
magazine_pages: "11–13"
pages: "11–13"
lang: vi
permalink: /thtt/384/08-ve-mot-cong-thuc-tinh-the-tich-khoi-tron-xoay/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/384/photos/header-dien-dan.webp' | relative_url }}" alt="Chuyên mục Diễn đàn dạy học toán">
</figure>

Như chúng ta đã biết, để tính thể tích khối tròn xoay sinh ra do hình phẳng giới hạn bởi các đường: $x = g(y)$, trục tung, $y = c$ và $y = d$ (trong đó hàm $g(y)$ liên tục và không âm trên đoạn $[c; d]$) quay quanh trục tung, ta sử dụng công thức

$$V = \pi \int_c^d g^2(y)\,\mathrm{d}y \qquad (*)$$

Tuy nhiên, trong thực tế hình phẳng thường được cho giới hạn bởi các đường: $y = f(x)$, trục hoành, $x = a$ và $x = b$. Do đó để vận dụng được công thức $(*)$ thì ta phải chuyển phương trình của đồ thị hàm số $y = f(x)$ sang phương trình đồ thị $x = g(y)$, tức là phải giải phương trình $f(x) = y$ để được nghiệm $x = g(y)$. Trong nhiều trường hợp việc giải phương trình này không đơn giản. Bài báo này chúng tôi nêu thêm một công thức để tính thể tích khối tròn xoay sinh ra do hình phẳng quay xung quanh trục $Oy$.

### Định lí

*Nếu hình phẳng được giới hạn bởi các đường: $y = f(x)$, trục hoành, $x = a$ và $x = b$ (trong đó $0 \le a < b$, hàm số $f(x)$ liên tục và không âm trên đoạn $[a; b]$) thì thể tích của khối tròn xoay sinh ra do hình phẳng trên quay xung quanh trục $Oy$ được cho bởi công thức*

$$V_{Oy} = 2\pi \int_a^b xf(x)\,\mathrm{d}x \qquad (**)$$

**Chứng minh.** Nhận xét rằng ta có thể chia đoạn $[a; b]$ thành những đoạn con sao cho hàm số $y = f(x)$ đơn điệu trong mỗi đoạn con đó. Do đó ta chỉ cần chứng minh định lí với giả thiết hàm số $y = f(x)$ đơn điệu, chẳng hạn hàm số $y = f(x)$ đồng biến trên đoạn $[a; b]$ (Hình 1) (trường hợp hàm số $y = f(x)$ nghịch biến trên $[a; b]$ được chứng minh tương tự).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/384/figures/08-hinh-1.svg' | relative_url }}" alt="Hình 1 — Hình phẳng giới hạn bởi y = f(x), trục hoành, x = a, x = b">
  <figcaption>Hình 1</figcaption>
</figure>

Ta có thể tích cần tính là

$$V_{Oy} = V_{ODCE} - V_{OABF} - V_{BCEF} \qquad (1)$$

Trong đó:
- $V_{ODCE}$ là thể tích khối tròn xoay sinh do hình chữ nhật $ODCE$ quay xung quanh trục $Oy$, nó chính là thể tích khối trụ tròn xoay có chiều cao $f(b)$, bán kính đáy bằng $b$ nên $V_{ODCE} = \pi b^2 f(b)$ $(2)$.
- $V_{OABF}$ là thể tích khối tròn xoay sinh ra do hình chữ nhật $OABF$ quay xung quanh trục $Oy$. Tương tự như trên ta có $V_{OABF} = \pi a^2 f(a)$ $(3)$.
- $V_{BCEF}$ là thể tích khối tròn xoay sinh ra do hình thang cong $BCEF$ quay xung quanh trục $Oy$.

Vì hàm $y = f(x)$ liên tục và đồng biến trên $[a; b]$ nên phương trình $f(x) = y$ có nghiệm duy nhất $x = g(y)$. Từ đó

$$V_{BCEF} = \pi \int_{f(a)}^{f(b)} g^2(y)\,\mathrm{d}y.$$

Để tính tích phân này ta đặt $x = g(y) \Leftrightarrow y = f(x)$. Khi $y = f(a)$ thì $x = a$, $y = f(b)$ thì $x = b$. Do đó

$$V_{BCEF} = \pi \int_a^b x^2\,\mathrm{d}(f(x)) = \pi\left(\left.x^2 f(x)\right|_a^b - \int_a^b f(x)\,\mathrm{d}(x^2)\right) = \pi b^2 f(b) - \pi a^2 f(a) - 2\pi \int_a^b xf(x)\,\mathrm{d}x \qquad (4)$$

Thay $(2), (3), (4)$ vào $(1)$ ta thu được công thức $(**)$. $\square$

---

Sau đây là một số bài toán minh họa.

### Bài toán 1

*Cho hình phẳng giới hạn bởi các đường: $y = f_1(x) = \dfrac{1}{x\sqrt{(3x + 1)(2x + 1)^3}}$, trục hoành, $x = 1$ và $x = 2$. Tính thể tích khối tròn xoay sinh ra do hình phẳng trên quay xung quanh trục $Oy$.*

**Lời giải.** Hàm số $y = f_1(x)$ liên tục và nhận giá trị dương trên đoạn $[1; 2]$, nên áp dụng Định lí trên ta có

$$V_{Oy} = 2\pi \int_1^2 \frac{x\,\mathrm{d}x}{x\sqrt{(3x + 1)(2x + 1)^3}} = 2\pi \int_1^2 \frac{\mathrm{d}x}{(2x + 1)^2\sqrt{\dfrac{3x + 1}{2x + 1}}} = 2\pi \int_1^2 \frac{\mathrm{d}\!\left(\dfrac{3x + 1}{2x + 1}\right)}{\sqrt{\dfrac{3x + 1}{2x + 1}}}$$

$$= \left.4\pi\sqrt{\frac{3x + 1}{2x + 1}}\right|_1^2 = \frac{4\pi(3\sqrt{35} - 10\sqrt{3})}{15} \quad (\text{đvtt}). \quad \square$$

### Bài toán 2

*Cho hình phẳng giới hạn bởi các đường $y = f_2(x) = \dfrac{x}{(x\sin x + \cos x)^2}$, trục hoành, trục tung và $x = \dfrac{\pi}{4}$. Tính thể tích khối tròn xoay sinh ra do hình phẳng trên quay xung quanh trục $Oy$.*

**Lời giải.** Hàm số $y = f_2(x)$ liên tục và không âm trên đoạn $\left[0; \dfrac{\pi}{4}\right]$, từ Định lí trên ta có

$$V_{Oy} = 2\pi \int_0^{\frac{\pi}{4}} \frac{x^2\,\mathrm{d}x}{(x\sin x + \cos x)^2} = 2\pi \int_0^{\frac{\pi}{4}} \frac{x^2\cos x\,\mathrm{d}x}{\cos x(x\sin x + \cos x)^2}.$$

Đặt $\begin{cases} u = \dfrac{x}{\cos x} \\ \mathrm{d}v = \dfrac{x\cos x\,\mathrm{d}x}{(x\sin x + \cos x)^2} = \dfrac{\mathrm{d}(x\sin x + \cos x)}{(x\sin x + \cos x)^2} \end{cases} \Rightarrow \begin{cases} \mathrm{d}u = \dfrac{x\sin x + \cos x}{\cos^2 x}\,\mathrm{d}x \\ v = -\dfrac{1}{x\sin x + \cos x}. \end{cases}$

Từ đó áp dụng công thức tích phân từng phần tính được $V_{Oy} = \dfrac{2\pi(4 - \pi)}{4 + \pi}$ (đvtt). $\square$

### Bài toán 3

*Cho hình phẳng giới hạn bởi các đường $y = f_3(x) = \dfrac{x^2 - x}{x\sqrt[3]{3x - 4} - 1}$ và trục hoành. Tính thể tích khối tròn xoay sinh ra do hình phẳng trên quay xung quanh trục $Oy$.*

**Lời giải.** Xét phương trình $\dfrac{x^2 - x}{x\sqrt[3]{3x - 4} - 1} = 0 \Leftrightarrow \begin{cases} x^2 - x = 0 \\ x\sqrt[3]{3x - 4} - 1 \ne 0 \end{cases} \Leftrightarrow \left[\begin{array}{l} x = 0 \\ x = 1. \end{array}\right.$

Trên đoạn $[0; 1]$ ta có $x^2 - x \le 0$ và $x\sqrt[3]{3x - 4} - 1 < 0$ suy ra hàm $y = f_3(x)$ không âm và liên tục trên $[0; 1]$. Theo Định lí trên ta có

$$V_{Oy} = 2\pi \int_0^1 \frac{(x^2 - x)x\,\mathrm{d}x}{x\sqrt[3]{3x - 4} - 1} = 2\pi \int_0^1 \frac{(x^3 - x^2)\,\mathrm{d}x}{\sqrt[3]{3x^4 - 4x^3} - 1}.$$

Đặt $t = \sqrt[3]{3x^4 - 4x^3} - 1 \Rightarrow 3x^4 - 4x^3 = (t + 1)^3 \Rightarrow (x^3 - x^2)\,\mathrm{d}x = \dfrac{1}{4}(t + 1)^2\,\mathrm{d}t$. Khi $x = 0$ thì $t = -1$, khi $x = 1$ thì $t = -2$. Thành thử

$$V_{Oy} = \frac{\pi}{2}\int_{-1}^{-2} \frac{(t + 1)^2}{t}\,\mathrm{d}t = \frac{\pi}{2}\int_{-1}^{-2}\left(t + 2 + \frac{1}{t}\right)\mathrm{d}t = \left.\frac{\pi}{2}\left(\frac{t^2}{2} + 2t + \ln|t|\right)\right|_{-1}^{-2} = \frac{\pi(\ln 4 - 1)}{4} \quad (\text{đvtt}). \quad \square$$

### Bài toán 4

*Cho hình phẳng giới hạn bởi các đường: $y = f_4(x) = x^3 - 5x^2 + 6x$ và trục hoành. Tính thể tích khối tròn xoay sinh ra do hình phẳng trên quay xung quanh trục $Oy$.*

**Lời giải.** Đồ thị hàm số $y = f_4(x)$ được biểu diễn như Hình 2 dưới đây.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/384/figures/08-hinh-2.svg' | relative_url }}" alt="Hình 2 — Đồ thị hàm số y = x^3 - 5x^2 + 6x">
  <figcaption>Hình 2</figcaption>
</figure>

Hình đối xứng của đồ thị hàm $y = f_4(x)$ (trên đoạn $[2; 3]$) qua $Ox$ có phương trình $y = -x^3 + 5x^2 - 6x$. Từ đó áp dụng Định lí ta suy ra

$$V_{Oy} = 2\pi\left(\int_0^2 x(x^3 - 5x^2 + 6x)\,\mathrm{d}x + \int_2^3 x(-x^3 + 5x^2 - 6x)\,\mathrm{d}x\right) = \frac{69\pi}{10} \quad (\text{đvtt}). \quad \square$$

### Bài toán 5

*Cho hình phẳng giới hạn bởi các đường $y = f_5(x) = \dfrac{\cos 2x + 2\sin x + 7}{\cos 2x + 7}$, $y = 1$, trục tung và $x = \pi$. Tính thể tích khối tròn xoay sinh ra do hình phẳng trên quay xung quanh trục $Oy$.*

**Lời giải.** Trên đoạn $[0; \pi]$ ta có $\sin x \ge 0$ và $\cos 2x + 7 > 0$ nên $\dfrac{\cos 2x + 2\sin x + 7}{\cos 2x + 7} \ge 1$, do đó đồ thị hàm số $y = f_5(x)$ nằm phía trên đường thẳng $y = 1$. Áp dụng công thức $(**)$ ta có

$$V_{Oy} = 2\pi\int_0^\pi x\cdot\frac{\cos 2x + 2\sin x + 7}{\cos 2x + 7}\,\mathrm{d}x - 2\pi\int_0^\pi x\cdot 1\,\mathrm{d}x = 4\pi\int_0^\pi \frac{x\sin x\,\mathrm{d}x}{\cos 2x + 7} = 2\pi\int_0^\pi \frac{x\sin x\,\mathrm{d}x}{\cos^2 x + 3}.$$

Xét tích phân $I = \int_0^\pi \dfrac{x\sin x\,\mathrm{d}x}{\cos^2 x + 3}$. Đặt $x = \pi - t$, ta có $\mathrm{d}x = -\mathrm{d}t$ và $x = 0 \Rightarrow t = \pi$; $x = \pi \Rightarrow t = 0$ nên

$$I = -\int_\pi^0 \frac{(\pi - t)\sin(\pi - t)\,\mathrm{d}t}{\cos^2(\pi - t) + 3} = \int_0^\pi \frac{(\pi - t)\sin t\,\mathrm{d}t}{\cos^2 t + 3} = \pi\int_0^\pi \frac{\sin t\,\mathrm{d}t}{\cos^2 t + 3} - I.$$

Suy ra $I = \dfrac{\pi}{2}\int_0^\pi \dfrac{\sin t\,\mathrm{d}t}{\cos^2 t + 3}$. Lại đặt $\cos t = \sqrt{3}\tan u$, với $u \in \left(-\dfrac{\pi}{2}; \dfrac{\pi}{2}\right)$, ta có $\sin t\,\mathrm{d}t = -\sqrt{3}(1 + \tan^2 u)\,\mathrm{d}u$, khi $t = 0$ thì $u = \dfrac{\pi}{6}$, khi $t = \pi$ thì $u = -\dfrac{\pi}{6}$. Từ đó

$$I = -\frac{\pi}{2}\int_{\frac{\pi}{6}}^{-\frac{\pi}{6}} \frac{\sqrt{3}(1 + \tan^2 u)}{3(1 + \tan^2 u)}\,\mathrm{d}u = \frac{\pi\sqrt{3}}{6}\int_{-\frac{\pi}{6}}^{\frac{\pi}{6}} \mathrm{d}u = \frac{\pi^2\sqrt{3}}{18}.$$

Vậy $V_{Oy} = \dfrac{\pi^3\sqrt{3}}{9}$ (đvtt). $\square$

### Bài tập luyện tập

*Hãy tính thể tích khối tròn xoay sinh ra do các hình phẳng giới hạn bởi các đường sau quay xung quanh trục $Oy$:*
1. $y = \sin x$, $y = 0$, $x = 0$ và $x = \pi$.
2. $y = 2x^2 - x^3$ và $y = 0$.
3. $y = \dfrac{\ln(\sqrt{x^2 + 1} + 1)}{\sqrt{x^2 + 1}}$, $y = 0$, $x = 0$ và $x = \sqrt{3}$.
4. $y = \dfrac{1}{x + \sqrt{x + 2}}$, $y = 0$, $x = 2$, $x = 7$.
5. $y = \dfrac{1}{x\ln^2 x}$, $y = \dfrac{1}{x\ln x}$, $x = e^2$.
6. $y = \dfrac{e^x}{(x + 1)^2}$, $y = 0$, $x = 0$, $x = 1$.
7. $y = \dfrac{\cos x - \sin x}{1 + \sin 2x}$, $y = \dfrac{\sin x + \cos x}{x(1 + \sin 2x)}$, $x = \dfrac{\pi}{6}$, $x = \dfrac{\pi}{3}$.
