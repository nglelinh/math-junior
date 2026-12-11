---
layout: thtt_article
title: "Hướng dẫn giải Đề tự ôn thi số 3"
slug: "05-huong-dan-giai-de-tu-on-thi-so-3"
section: "Chuẩn bị thi vào Đại học"
author: "Nguyễn Anh Dũng"
issue: 323
month: "05"
year: 2004
magazine_pages: "6–8"
pages: "6–8"
lang: vi
permalink: /thtt/323/05-huong-dan-giai-de-tu-on-thi-so-3/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/323/photos/banner-dai-hoc.webp' | relative_url }}" alt="Chuyên mục Chuẩn bị thi vào Đại học">
</figure>

*(Đề đã đăng trên THTT số 320, tháng 3 năm 2004)*

### Câu I

**a)** Bạn đọc tự giải.

**b)** Ta có $y = (x - 1)(x^2 - 4mx + 3m + 1)$. Đặt $f(x) = x^2 - 4mx + 3m + 1$.

Hàm số $y$ có cực trị và $y_{\text{CT}} \cdot y_{\text{CĐ}} < 0$ khi và chỉ khi PT $y = 0$ có $3$ nghiệm phân biệt hay PT $x^2 - 4mx + 3m + 1 = 0$ có $2$ nghiệm phân biệt khác $1$.
$$\begin{cases} \Delta' = 4m^2 - 3m - 1 > 0 \\ f(1) = -m + 2 \ne 0 \end{cases} \iff \left[\begin{array}{l} m < -\dfrac{1}{4} \\ m > 1 \text{ với } m \ne 2. \end{array}\right.$$

**c)** Đồ thị hàm số tiếp xúc với trục hoành khi và chỉ khi hệ PT sau có nghiệm:
$$\begin{cases} y = 0 \\ y' = 0 \end{cases} \iff \begin{cases} (x - 1)f(x) = 0 & (1) \\ f(x) + (x - 1)f'(x) = 0 & (2) \end{cases}$$

Xét PT $(1)$, nếu $x = 1$ thì từ $(2)$ được $f(1) = 0 \Rightarrow m = 2$.

Nếu $x \ne 1 \Rightarrow f(x) = 0$ thì từ $(2)$ có $f'(x) = 0 \Rightarrow x = 2m$, thay vào PT $f(x) = 0$ ta được $-4m^2 + 3m + 1 = 0 \Rightarrow m = 1, m = -1/4$.

Vậy đồ thị hàm số tiếp xúc với trục hoành khi $m = 2$, $m = 1$, $m = -1/4$.

### Câu II

**a)** ĐK $x > 0, y > 0$.

Gọi các PT trong hệ lần lượt là $(1), (2)$. Từ PT $(1)$ có $x - e^x = y - e^y$ $(3)$. Xét hàm $f(t) = t - e^t$ ($t > 0$). Ta có $f'(t) = 1 - e^t < 0$ khi $t > 0$, suy ra hàm $f(t)$ nghịch biến trên $(0, +\infty)$. Từ $(3)$ có $f(x) = f(y)$ với $x > 0, y > 0 \Rightarrow x = y$. Thay vào $(2)$ ta được $\log_2^2 x - 3\log_2 x + 2 = 0 \Rightarrow x = 2, x = 4$. Thử lại đúng.

**b)** Nếu $y = 0$ thì $m = 1$. Khi đó hệ đã cho có nghiệm (chẳng hạn $(x, y) = (1, 0)$). Nếu $y \ne 0$, đặt $x/y = t$, chia theo từng vế của PT thứ hai cho PT thứ nhất thì được:
$$\frac{t^2 - 3t + 2}{t^2 - t + 1} = m \Rightarrow (m - 1)t^2 - (m - 3)t + m - 2 = 0 \qquad (3)$$
Với $m \ne 1$, ta có ĐK $\Delta = -3m^2 + 6m + 1 \ge 0 \iff \dfrac{3 - 2\sqrt{3}}{3} \le m \le \dfrac{3 + 2\sqrt{3}}{3}$ $(4)$.

Khi ĐK $(4)$ được thỏa mãn (kể cả khi $m = 1$), PT $(3)$ có nghiệm đối với $t$. Thay $x = ty$ vào PT đầu của hệ ta được $y^2 = \dfrac{1}{t^2 - t + 1}$. Hệ có nghiệm $y = \pm \dfrac{1}{\sqrt{t^2 - t + 1}}$ và $x = ty$. Vậy $(4)$ là điều kiện để hệ có nghiệm.

### Câu III

**a)** Đặt $t = \operatorname{tg} x$, từ PT đã cho ta có:
$$\frac{4t}{1 + t^2} + t = 2\sqrt{3} \iff (t - \sqrt{3})(t^2 - \sqrt{3}t + 2) = 0.$$
PT có nghiệm duy nhất $t = \sqrt{3}$. Do đó $\operatorname{tg} x = \sqrt{3}$, chú ý rằng $x \in (0, \pi)$ suy ra $x = \dfrac{\pi}{3}$. Vậy $\triangle ABC$ đều.

**b)** Ta có:
$$\sin^2 A + \sin^2 B = \frac{1 - \cos 2A}{2} + \frac{1 - \cos 2B}{2} = 1 - \cos(A + B)\cos(A - B).$$

- Nếu $C > \dfrac{\pi}{2} \Rightarrow \cos C < 0$; $\cos(A - B) > 0$. Do đó $\sin^2 A + \sin^2 B = 1 + \cos C \cdot \cos(A - B) < 1 \Rightarrow Q < 3$.
- Nếu $C \le \dfrac{\pi}{2}$ thì $\cos C \ge 0$. Vì $\cos(A - B) \le 1$ nên $\sin^2 A + \sin^2 B = 1 + \cos C \cdot \cos(A - B) \le 1 + \cos C$. Từ đó:
$$Q \le 1 + \cos C + 2(1 - \cos^2 C) = -2\left(\cos C - \frac{1}{4}\right)^2 + \frac{25}{8} \le \frac{25}{8}.$$
Vậy $\max Q = \dfrac{25}{8}$ khi $\begin{cases} \cos(A - B) = 1 \\ \cos C = 1/4 \end{cases} \iff \begin{cases} A = B \\ \cos C = 1/4. \end{cases}$

### Câu IV

**a)** Từ PT của $(H)$ suy ra tọa độ các tiêu điểm $F_1(3, 0), F_2(-3, 0)$. PT tiếp tuyến $(d)$ có dạng $Ax + By + C = 0$ ($A^2 + B^2 \ne 0$), khi đó $5A^2 - 4B^2 = C^2$ $(1)$. PT đường thẳng $F_1 M$ qua $F_1(3, 0)$ vuông góc với $(d)$ là $-B(x - 3) + Ay = 0$. Tọa độ $M(x, y)$ là nghiệm của hệ:
$$\begin{cases} Ax + By = -C \\ -Bx + Ay = -3B \end{cases}$$
Bình phương hai vế từng PT của hệ rồi cộng theo từng vế, chú ý đến ĐK $(1)$ ta có $x^2 + y^2 = 5$. Điểm $M$ nằm trên đường tròn này.

**b)** Giả sử $AD$ là một đường kính của đường tròn ngoại tiếp $\triangle ABC$, $K$ là giao điểm của $SD$ với $\operatorname{mp}(AMN)$. Ta có $BD \perp AB$, $BD \perp SA \Rightarrow BD \perp \operatorname{mp}(SAB) \Rightarrow BD \perp AM$, mặt khác $AM \perp SB$ nên $AM \perp \operatorname{mp}(SBD) \Rightarrow AM \perp SD$, tương tự ta cũng có $AN \perp SD$, vậy $SD \perp \operatorname{mp}(AMN) \Rightarrow SD \perp AK$ $(1)$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/323/figures/de-on-3-cau4b-hinh-chop.svg' | relative_url }}" alt="Hình vẽ Câu IVb — Đề tự ôn thi số 3">
</figure>

Giả sử đường thẳng $\Delta$ qua $A$ là giao tuyến của $\operatorname{mp}(AMN)$ và $\operatorname{mp}(ABC)$. Do $SD \perp \operatorname{mp}(AMN)$ nên $SD \perp \Delta$, kết hợp với $SA \perp \Delta$ suy ra $\Delta \perp \operatorname{mp}(SDA) \Rightarrow \Delta \perp AK$ $(2)$. Từ $(1), (2)$ ta thấy $\widehat{KAD}$ là một góc phẳng của nhị diện $(N, \Delta, C)$. Trong tam giác vuông $SAD$ có $AK \perp SD$ nên $\widehat{KAD} = \widehat{ASD}$. Do đó:
$$\operatorname{tg} \widehat{KAD} = \operatorname{tg} \widehat{ASD} = \frac{AD}{SA} = \frac{BC / \sin \widehat{BAC}}{2BC} = \frac{1}{\sqrt{3}} \Rightarrow \widehat{KAD} = 30^\circ.$$
Kết luận: số đo góc phẳng của nhị diện $(N, \Delta, C)$ bằng $30^\circ$ (hoặc: góc giữa hai mặt phẳng $(AMN)$ và $(ABC)$ bằng $30^\circ$).

### Câu V

**a)** Từ PT đường tròn $(x - 2)^2 + y^2 = 1$ ta có:
$$\left[\begin{array}{l} x = 2 - \sqrt{1 - y^2} \le 2 \quad (\text{PT cung } ABC) \\ x = 2 + \sqrt{1 - y^2} \ge 2 \quad (\text{PT cung } CDA) \end{array}\right. \quad (\text{với } -1 \le y \le 1)$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/323/figures/de-on-3-cau5a-duong-tron.svg' | relative_url }}" alt="Hình vẽ Câu Va — Đường tròn (x-2)^2 + y^2 = 1">
</figure>

Tính $V = V_{AEFCDA} - V_{AEFCBA}$:
$$V = \pi \int_{-1}^{1} \left[\left(2 + \sqrt{1 - y^2}\right)^2 - \left(2 - \sqrt{1 - y^2}\right)^2\right] dy = 8\pi \int_{-1}^{1} \sqrt{1 - y^2}\, dy.$$
Đặt $y = \sin t$ với $-\dfrac{\pi}{2} \le t \le \dfrac{\pi}{2}$ và $dy = \cos t\, dt$ thì:
$$V = 8\pi \int_{-\pi/2}^{\pi/2} \cos^2 t\, dt = \left. 4\pi \left(t + \frac{1}{2}\sin 2t\right) \right|_{-\pi/2}^{\pi/2} = 4\pi^2 \text{ (đơn vị thể tích).}$$

**b)** Xem lời giải bài toán tổng quát ở bài T8/317 (THTT số 321, tháng 3 năm 2004).

*Đáp số:* Số nghiệm nguyên dương của PT $x + y + z = 100$ là $C_{99}^2 = 4851$.

*NGUYỄN ANH DŨNG*
