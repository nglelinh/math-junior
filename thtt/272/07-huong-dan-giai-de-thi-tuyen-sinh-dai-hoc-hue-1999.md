---
layout: thtt_article
title: "Hướng dẫn giải đề thi tuyển sinh vào Đại học Huế năm 1999"
slug: "07-huong-dan-giai-de-thi-tuyen-sinh-dai-hoc-hue-1999"
section: "Các kì thi toán"
author: "Lê Thống Nhất"
issue: 272
month: "02"
year: 2000
magazine_pages: "7–8"
pages: "7–8"
lang: vi
permalink: /thtt/272/07-huong-dan-giai-de-thi-tuyen-sinh-dai-hoc-hue-1999/
---

## Câu I

1) Với $x_0 \ne 0$ thì
$$\lim_{x \to x_0} f(x) = x_0 \cdot \cos\left(\frac{1}{x_0^2}\right) = f(x_0).$$

- Xét $\displaystyle\lim_{x \to 0} f(x) = \lim_{x \to 0} \left[x \cdot \cos\left(\frac{1}{x^2}\right)\right]$.

Ta có:
$$\left|x \cdot \cos\left(\frac{1}{x^2}\right)\right| = |x| \cdot \left|\cos\left(\frac{1}{x^2}\right)\right| \le |x| \implies -|x| \le x \cdot \cos\left(\frac{1}{x^2}\right) \le |x|.$$

Vì $\displaystyle\lim_{x \to 0} (-|x|) = \lim_{x \to 0} |x| = 0$, nên theo nguyên lí kẹp của giới hạn thì $\displaystyle\lim_{x \to 0} \left[x \cdot \cos\left(\frac{1}{x^2}\right)\right] = 0 = f(0)$.

Vậy $f$ liên tục trên $\mathbb{R}$.

2) Với $x \ne 0$ thì
$$f'(x) = \cos\left(\frac{1}{x^2}\right) + \frac{2}{x^2}\sin\left(\frac{1}{x^2}\right).$$

Với $x = 0$, $\displaystyle\lim_{\Delta x \to 0} \frac{\Delta y}{\Delta x} = \lim_{\Delta x \to 0} \cos\left(\frac{1}{\Delta x^2}\right)$ không tồn tại.

(Chọn dãy $u_n = \dfrac{1}{\sqrt{2n\pi}} \to 0$; $v_n = \dfrac{1}{\sqrt{\pi + 2n\pi}} \to 0$ mà $\displaystyle\lim_{n \to +\infty} \cos\left(\frac{1}{u_n^2}\right) = 1 \ne \lim_{n \to +\infty} \cos\left(\frac{1}{v_n^2}\right) = -1$), do đó $f$ không có đạo hàm tại $x = 0$.

## Câu II

1) Bạn đọc tự làm.

2)

- Khi $m = 0$ thì phương trình có nghiệm duy nhất $x = -1$.
- Khi $m \ne 0$ thì phương trình tương đương với
$$\frac{x^2 + 3x + 3}{x + 1} = -\frac{1}{m}.$$

Từ đồ thị, có kết quả:

- Phương trình vô nghiệm $\iff -1 < -\dfrac{1}{m} < 3 \iff m \in \left(-\infty; -\dfrac{1}{3}\right) \cup (1; +\infty)$.
- Phương trình có $1$ nghiệm $\iff -\dfrac{1}{m} = -1$ hoặc $-\dfrac{1}{m} = 3 \iff m = 1$ hoặc $m = -\dfrac{1}{3}$ *(bản in ghi nhầm $m = -\dfrac{1}{m}$)*.
- Phương trình có hai nghiệm $\iff -\dfrac{1}{m} > 3$ hoặc $-\dfrac{1}{m} < -1 \iff m \in \left(-\dfrac{1}{3}; 0\right) \cup (0; 1)$ *(bản in thiếu dấu trừ ở $-\dfrac{1}{3}$)*.

*Chú ý.* Câu này có thể không sử dụng đồ thị, với $m \ne 0$ xét $\Delta_x$.

## Câu III

1) Ta có $G(1; 2; 2)$ là trọng tâm tam giác $ABC$. Vì $\overrightarrow{AB} = (0; -1; -1)$ và $\overrightarrow{AC} = (0; -2; 1)$ nên một vectơ pháp tuyến của mặt phẳng $(ABC)$ là $\overrightarrow{n}(1; 0; 0)$.

Phương trình tham số của $(\Delta)$ là:
$$\begin{cases} x = 1 + t \\ y = 2 \\ z = 2. \end{cases}$$

2) *(Phân ban)*
$$S = \int_{1}^{e} \frac{\ln x}{2\sqrt{x}}\,dx = 2\int_{1}^{e} \ln(\sqrt{x})\,d(\sqrt{x}) = 2\int_{1}^{\sqrt{e}} \ln u\,du = 2 - \sqrt{e} \text{ (đ.v.d.t.)}$$
(dùng công thức tính tích phân từng phần).

*(Chưa phân ban)* Có hai tam giác cong được tạo thành:
$$S_1 = \int_{0}^{1} \big[(x + 1)^5 - e^x\big]\,dx = \left[\frac{(x + 1)^6}{6} - e^x\right]_{0}^{1} = \frac{23}{2} - e \text{ (đ.v.d.t.)}$$
$$S_2 = \int_{1}^{a} \big[(x + 1)^5 - e^x\big]\,dx = \left[\frac{(x + 1)^6}{6} - e^x\right]_{1}^{a} = \frac{(a + 1)^6}{6} - e^a - \frac{32}{3} + e$$
với $a > 1$ là nghiệm của phương trình $(x + 1)^5 = e^x$ *(việc xác định $a$, vượt quá chương trình phổ thông?)*.

## Câu IV

1) *(Phân ban)* Giả sử hệ có nghiệm $(x_0; y_0)$ thì
$$y_0 \ge x_0^2 + 2a > 0 \text{ (do } a > 0\text{)} \implies y_0^2 \ge (x_0^2 + 2a)^2$$
$$\implies x_0^2 + (x_0^2 + 2a)^2 \le x_0^2 + y_0^2 \le 4ax_0$$
$$\implies x_0^4 + 4ax_0^2 + (x_0 - 2a)^2 \le 0 \implies x_0 = 0 = 2a,$$
mâu thuẫn với $a > 0$. Vậy hệ vô nghiệm.

*Chú ý:* Có thể viết hệ về dạng
$$\begin{cases} (x - 2a)^2 + y^2 \le 4a^2 & (1) \\ y \ge x^2 + 2a & (2) \end{cases}$$
*(bản in ghi nhầm dấu trừ ở $(x - 2a)^2 - y^2 \le 4a^2$)* và xác định các điểm $(x; y)$ thỏa mãn $(1), (2)$ trên mặt phẳng tọa độ.

*(Chưa phân ban)* Giả sử hệ có nghiệm $(x_0; y_0)$ thì $x_0 \ge m^3 + my_0^2 > m^3 \implies x_0^2 \ge m^6$.

Mặt khác: $m^2 \ge m^2(1 - y_0^2) \ge x_0^2$. Do đó:
$$m^2 \ge x_0^2 \ge m^6 \implies |m| \le 1,$$
mâu thuẫn với $m > 1$. Vậy hệ vô nghiệm.

*Chú ý.* Có thể giải nhờ mặt phẳng tọa độ.

2) *(Phân ban)* Ta có $\ln(\sin^2 x) = 1 - \sin^3 x$ với $x \ne k\pi$ ($k \in \mathbb{Z}$) thì $\ln(\sin^2 x) \le \ln 1 = 0$.

Mặt khác $1 - \sin^3 x \ge 0$ với mọi $x$. Vậy phương trình thỏa mãn
$$\iff \begin{cases} \ln(\sin^2 x) = 0 \\ 1 - \sin^3 x = 0 \end{cases} \iff \sin x = 1 \iff x = \frac{\pi}{2} + 2k\pi \quad (k \in \mathbb{Z}).$$

*(Chưa phân ban)* Với $\sin 5x \ne 0$ và $\cos 9x \ne 0$, đưa phương trình về dạng $\sin x \cdot \cos 5x = \sin 5x \cdot \cos 9x$
$$\iff \sin 6x - \sin 4x = \sin 14x - \sin 4x \iff \sin 6x = \sin 14x$$
$$\iff \left[\begin{array}{l} 14x = 6x + 2k\pi \\ 14x = \pi - 6x + 2k\pi \end{array}\right. \iff \left[\begin{array}{l} x = \dfrac{k\pi}{4} \\[6pt] x = \dfrac{(2l + 1)\pi}{20} \end{array}\right. \quad (k, l \in \mathbb{Z}).$$

- Xét $x = \dfrac{k\pi}{4}$ thì $\sin\left[5\left(\dfrac{k\pi}{4}\right)\right] = 0 \iff \dfrac{k\pi}{4} = \dfrac{t\pi}{5} \iff 5k - 4t = 0$ với $k, t \in \mathbb{Z}$. Từ đó ta có $k = 4s$ (để $\sin 5x = 0$; bản in ghi nhầm $k = 1 + 4s$ và $k \ne 2 + 4s$). Thực tế:
  - Để $\sin 5x \ne 0$ thì $k \ne 4s$; để $\cos 9x \ne 0$ thì $9 \cdot \dfrac{k\pi}{4} \ne \dfrac{\pi}{2} + t\pi \iff k \ne 2 + 4s$. *(Theo bản in: $k \ne 1 + 4s$ và $k \ne 2 + 4s$, nên bản in kết luận $x = s\pi$ và $x = \dfrac{3\pi}{4} + s\pi$.)*
- Xét $x = \dfrac{(2l + 1)\pi}{20}$, dễ thấy họ nghiệm này thỏa mãn $\sin 5x \ne 0$ và $\cos 9x \ne 0$.

**Kết luận (theo bản in):** Nghiệm của phương trình là
$$\left[\begin{array}{l} x = s\pi \\ x = \dfrac{3\pi}{4} + s\pi \\ x = \dfrac{(2l + 1)\pi}{20} \end{array}\right. \quad \text{với } s, l \in \mathbb{Z}.$$

## Câu V

*(Phân ban)* Số cách chọn $4$ viên bi trong $15$ viên bi là $C_{15}^4 = 1365$.

Nếu $4$ viên bi có đủ cả ba màu thì chỉ có các khả năng:

- $2$ viên đỏ, $1$ viên trắng, $1$ viên vàng: có $C_4^2 \cdot C_5^1 \cdot C_6^1$ cách chọn.
- $1$ viên đỏ, $2$ viên trắng, $1$ viên vàng: có $C_4^1 \cdot C_5^2 \cdot C_6^1$ cách chọn.
- $1$ viên đỏ, $1$ viên trắng, $2$ viên vàng: có $C_4^1 \cdot C_5^1 \cdot C_6^2$ cách chọn.

Vậy số cách chọn để $4$ viên bi có đủ $3$ màu là
$$C_4^2 C_5^1 C_6^1 + C_4^1 C_5^2 C_6^1 + C_4^1 C_5^1 C_6^2 = 720.$$
Suy ra số cách chọn $4$ viên bi không có đủ $3$ màu là $1365 - 720 = 645$ *(bản in in thiếu chữ số 0 thành $1365 - 72 = 645$)*.

*(Chưa phân ban)* Gọi $h$ là độ dài đường cao của tứ diện kẻ từ $A$ thì dễ dàng chứng minh được:
$$\frac{1}{h^2} = \frac{1}{AB^2} + \frac{1}{AC^2} + \frac{1}{AD^2} = \frac{1}{a^2} + \frac{1}{4a^2} + \frac{1}{9a^2} \implies h = \frac{6}{7}a.$$

Thể tích hình tứ diện:
$$V = \frac{1}{6} AB \cdot AC \cdot AD = a^3.$$

Do đó, diện tích tam giác $BCD$ là:
$$S = \frac{3V}{h} = \frac{7a^2}{2}.$$

*Người hướng dẫn giải:* **LÊ THỐNG NHẤT**
