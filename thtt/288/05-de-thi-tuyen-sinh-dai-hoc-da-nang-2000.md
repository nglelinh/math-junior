---
layout: thtt_article
title: "Đề thi tuyển sinh môn Toán vào Đại học Đà Nẵng năm 2000"
slug: "05-de-thi-tuyen-sinh-dai-hoc-da-nang-2000"
section: "Các kì thi toán"
author: "Hướng dẫn giải: Hồ Sỹ Thái"
issue: 288
month: "06"
year: 2001
magazine_pages: "6–7"
pages: "6–7"
lang: vi
permalink: /thtt/288/05-de-thi-tuyen-sinh-dai-hoc-da-nang-2000/
---

## Phần I. Chung cho mọi thí sinh

**Câu I.** Cho hàm số $y = \dfrac{x^2 + mx - m - 1}{x + 1} \;\;(C_m)$.
1) Khảo sát và vẽ đồ thị $m = -1$.
2) Chứng minh rằng họ $(C_m)$ luôn đi qua một điểm cố định.
3) Tìm $m$ để hàm số $(C_m)$ có cực trị. Xác định tập hợp các điểm cực trị.

**Câu II.**
1) Giải phương trình $\sin^{2000} x + \cos^{2000} x = 1$.
2) Giải bất phương trình $|1 + \log_x 2000| < 2$.
3) Chứng minh bất đẳng thức:
$$\frac{1}{\sqrt{2}} \le \int_0^{1/\sqrt{2}} \frac{dx}{\sqrt{1 - x^{2000}}} \le \frac{\pi}{4}.$$

**Câu III.** Trong không gian, cho bốn điểm $A(-4, 4, 0)$, $B(2, 0, 4)$, $C(1, 2, -1)$ và $D(7, -2, 3)$.
1) Chứng minh rằng bốn điểm $A, B, C, D$ nằm trên cùng một mặt phẳng.
2) Tính khoảng cách từ điểm $C$ đến đường thẳng $(AB)$.
3) Tìm trên đường thẳng $(AB)$ điểm $M$ sao cho tổng $MC + MD$ là nhỏ nhất.

## Phần II

**Câu IVa.** *(Dành cho thí sinh đăng kí thi chương trình chưa phân ban)*
Tính tích phân
$$I = \int_{\pi/4}^{\pi/2} \frac{\sin x - \cos x}{\sin x + \cos x}\,dx.$$

**Câu IVb.** *(Dành cho thí sinh đăng kí thi chương trình chuyên ban)*
Một tổ học sinh có $5$ nam và $5$ nữ xếp thành một hàng dọc.
1) Có bao nhiêu cách xếp khác nhau?
2) Có bao nhiêu cách xếp sao cho không có học sinh cùng giới tính đứng kề nhau?

## Hướng dẫn giải

**Câu I.**
1) Bạn đọc tự giải.
2) Điểm cố định $(1; 0)$.
3) Ta có $y' = \dfrac{x^2 + 2x + 2m + 1}{(x + 1)^2}$.
Hàm số có cực trị $\iff y'$ có nghiệm và đổi dấu qua nghiệm $\iff t(x) = x^2 + 2x + 2m + 1$ đổi dấu tại nghiệm $x \ne -1 \iff \Delta' > 0 \iff -2m > 0 \iff m < 0$.
Khi đó, hàm số có cực đại tại $x_1$ và cực tiểu tại $x_2$ với $x_1, x_2$ là các nghiệm của $t(x)$ thỏa mãn $x_1 < -1 < x_2$.
Giả sử $D(x_1; y_1)$ là điểm cực đại, ta có $y_1 = 2x_1 + m$ với $x_1 = -1 - \sqrt{-2m} \iff \sqrt{-2m} = -1 - x_1 \iff -2m = x_1^2 + 2x_1 + 1 \iff m = -\dfrac{1}{2}(x_1^2 + 2x_1 + 1)$.
Do đó $y_1 = -\dfrac{1}{2}x_1^2 + x_1 - \dfrac{1}{2}$. Quỹ tích $D$ là phần parabol $y = -\dfrac{1}{2}x^2 + x - \dfrac{1}{2}$ với $x < -1$. Bạn đọc tự tìm quỹ tích điểm cực tiểu.

**Câu II.**
1) Ta có $\sin^2 x(1 - \sin^{1998} x) \ge 0$ và $\cos^2 x(1 - \cos^{1998} x) \ge 0$, nên $\sin^2 x \ge \sin^{2000} x$ và $\cos^2 x \ge \cos^{2000} x \Rightarrow \sin^{2000} x + \cos^{2000} x \le 1$.
Do đó $x$ là nghiệm của phương trình
$$\iff \begin{cases} \sin^2 x(1 - \sin^{1998} x) = 0 \\ \cos^2 x(1 - \cos^{1998} x) = 0 \end{cases} \iff \left[\begin{aligned} \sin x &= 0,\; \cos x = \pm 1 \\ \cos x &= 0,\; \sin x = \pm 1 \end{aligned}\right. \iff x = \frac{k\pi}{2}\;\;(k \in \mathbb{Z}).$$

2) $|1 + \log_x 2000| < 2 \iff -2 < 1 + \log_x 2000 < 2 \iff -3 < \log_x 2000 < 1$.
- Trường hợp 1: $\begin{cases} x > 1 \\ \dfrac{1}{x^3} < 2000 < x \end{cases} \iff x > 2000$.
- Trường hợp 2: $\begin{cases} 0 < x < 1 \\ \dfrac{1}{x^3} > 2000 > x \end{cases} \iff 0 < x < \dfrac{1}{\sqrt[3]{2000}}$.

Nghiệm của bất phương trình là $x \in \left(0; \dfrac{1}{\sqrt[3]{2000}}\right) \cup (2000; +\infty)$.

3) Với $x \in \left[0; \dfrac{1}{\sqrt{2}}\right]$ thì $0 \le x^{2000} \le x^2 \le \dfrac{1}{2}$ nên
$$1 \le \frac{1}{\sqrt{1 - x^{2000}}} \le \frac{1}{\sqrt{1 - x^2}} \Rightarrow \frac{1}{\sqrt{2}} = \int_0^{1/\sqrt{2}} dx \le \int_0^{1/\sqrt{2}} \frac{dx}{\sqrt{1 - x^{2000}}} \le \int_0^{1/\sqrt{2}} \frac{dx}{\sqrt{1 - x^2}} = \left.\arcsin x\right|_0^{1/\sqrt{2}} = \frac{\pi}{4}.$$

**Câu III.**
1) Với $A(-4, 4, 0)$, $B(2, 0, 4)$, $C(1, 2, -1)$, $D(7, -2, 3)$ ta có $\overrightarrow{AB} = (6, -4, 4)$ và $\overrightarrow{CD} = (6, -4, 4) \Rightarrow \overrightarrow{AB} = \overrightarrow{CD} \Rightarrow A, B, C, D$ nằm trên cùng một mặt phẳng.

2) Phương trình đường thẳng $(AB)$: $\dfrac{x - 2}{3} = \dfrac{y}{-2} = \dfrac{z - 4}{2} \iff \begin{cases} x = 3t + 2 \\ y = -2t \\ z = 2t + 4 \end{cases}$.
Gọi $H(3t + 2, -2t, 2t + 4) \in (AB) \Rightarrow \overrightarrow{CH} = (3t + 1, -2t - 2, 2t + 5)$.
Ta có $CH \perp AB \iff \overrightarrow{CH} \cdot \overrightarrow{AB} = 0 \iff t = -1 \Rightarrow |\overrightarrow{CH}| = \sqrt{13}$.

3) Gọi $C'$ là điểm đối xứng với $C$ qua $AB \Rightarrow C'(-3, 2, 5) \Rightarrow \overrightarrow{C'D} = (5, -2, -1)$ *(tọa độ tính từ $H(-1, 2, 2)$)*. Phương trình của đường thẳng $(C'D)$ là:
$$\begin{cases} x = 5k - 3 \\ y = -2k + 2 \\ z = -k + 5 \end{cases}$$
Xét hệ phương trình của $(AB)$ với $(C'D)$ ta được $(C'D) \cap (AB) = M_0(2, 0, 4)$.
Với $M$ bất kì $\in (AB)$, ta có $MC + MD = MC' + MD \ge C'D$. Dấu bằng xảy ra $\iff M \equiv M_0(2, 0, 4) \equiv B = (C'D) \cap (AB)$.

**Câu IVa.**
$$I = \int_{\pi/4}^{\pi/2} \frac{\sqrt{2}\sin\left(x - \dfrac{\pi}{4}\right)}{\sqrt{2}\cos\left(x - \dfrac{\pi}{4}\right)}\,dx = -\int_{\pi/4}^{\pi/2} \frac{d\left[\cos\left(x - \dfrac{\pi}{4}\right)\right]}{\cos\left(x - \dfrac{\pi}{4}\right)} = \left.-\ln\left|\cos\left(x - \frac{\pi}{4}\right)\right|\right|_{\pi/4}^{\pi/2} = -\ln\cos\frac{\pi}{4} = -\ln\frac{\sqrt{2}}{2} = -\ln 2^{-1/2} = \frac{1}{2}\ln 2.$$

**Câu IVb.**
1) Số cách xếp là $10!$.
2) Để không có học sinh cùng giới tính đứng kề nhau thì nam và nữ phải đứng xen kẽ nhau.
- Trường hợp 1: Các bạn nam đứng ở vị trí thứ lẻ, các bạn nữ đứng ở vị trí thứ chẵn, có $5! \cdot 5!$ cách.
- Trường hợp 2: Các bạn nam ở vị trí thứ chẵn, các bạn nữ ở vị trí thứ lẻ, cũng có $5! \cdot 5!$ cách xếp.

Tóm lại: Số cách xếp là $2 \cdot 5! \cdot 5! = 288\,800$ *(lưu ý: $2 \cdot 120 \cdot 120 = 28\,800$; bản in gốc in nhầm thêm một số 8)*.

*Hướng dẫn giải:* **HỒ SỸ THÁI**
