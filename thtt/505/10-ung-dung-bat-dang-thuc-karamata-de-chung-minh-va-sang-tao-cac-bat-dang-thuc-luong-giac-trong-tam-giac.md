---
layout: thtt_article
title: "Ứng dụng bất đẳng thức Karamata để chứng minh và sáng tạo các bất đẳng thức lượng giác trong tam giác"
slug: 10-ung-dung-bat-dang-thuc-karamata-de-chung-minh-va-sang-tao-cac-bat-dang-thuc-luong-giac-trong-tam-giac
section: "Phương pháp giải toán"
author: "Hoàng Minh Quân (GV THPT Ngọc Tảo, Hà Nội)"
issue: 505
month: "07"
year: 2019
magazine_pages: "32–37"
pages: [34, 35, 36, 37, 38, 39]
lang: vi
permalink: /thtt/505/10-ung-dung-bat-dang-thuc-karamata-de-chung-minh-va-sang-tao-cac-bat-dang-thuc-luong-giac-trong-tam-giac/
---

<figure class="thtt-fig">
<img src="{{ '/public/thtt/505/photos/header-phuong-phap-giai-toan.webp' | relative_url }}" alt="Mục Phương pháp giải toán">
</figure>

Bất đẳng thức Karamata là một bất đẳng thức quan trọng và có rất nhiều ứng dụng trong chứng minh các bất đẳng thức hay tìm giá trị lớn nhất, nhỏ nhất của các hàm nhiều biến. Đặc biệt, trong việc chứng minh các bất đẳng thức lượng giác trong tam giác. Bài báo trình bày một số ví dụ minh họa thể hiện vẻ đẹp cũng như tính ngắn gọn và cách sáng tạo ra bài toán mới mà bất đẳng thức Karamata mang lại.

## 1. Hàm lồi

**Định nghĩa 1.1 (Hàm lồi).** Hàm số $f(x)$ được gọi là *lồi* trên tập $[a; b] \subset \mathbb{R}$ nếu với mọi $x_1, x_2 \in [a, b]$ và với mọi cặp số dương $\alpha, \beta$ có tổng $\alpha + \beta = 1$, ta đều có

$$f(\alpha x_1 + \beta x_2) \le \alpha f(x_1) + \beta f(x_2). \quad (1.1)$$

Nếu dấu đẳng thức trong (1.1) xảy ra khi và chỉ khi $x_1 = x_2$ thì ta nói hàm số $f(x)$ là *hàm lồi chặt* trên $[a, b]$. Hàm số $f(x)$ được gọi là *lõm* trên $[a; b] \subset \mathbb{R}$ nếu $-f(x)$ là hàm lồi trên $[a; b] \subset \mathbb{R}$. Ký hiệu $I(a, b)$ là một trong bốn tập hợp $(a, b), [a, b), (a, b]$ và $[a, b]$.

**Định lí 1.1 (Tiêu chuẩn hàm lồi).** Hàm $f(x)$ có đạo hàm bậc hai trên $I(a, b)$ là lồi khi và chỉ khi $f''(x) \ge 0$ với mọi $x \in I(a, b)$.

**Một số ví dụ:**
- **Thí dụ 1.1.** $f(x) = \sqrt{\cos x}$ có $f''(x) = -\dfrac{\sqrt{\cos x}}{2} - \dfrac{\sin^2 x}{4\cos x\sqrt{\cos x}} < 0$ nên là hàm lõm trên $\left(0; \dfrac{\pi}{2}\right)$.
- **Thí dụ 1.2.** $f(x) = \dfrac{\cos\frac{x}{2}}{1 + \sin\frac{x}{2}}$ có $f'(x) = \dfrac{-1}{2 + 2\sin\frac{x}{2}}$; $f''(x) = \dfrac{\cos\frac{x}{2}}{\left(2 + 2\sin\frac{x}{2}\right)^2} > 0$ nên là hàm lồi trên $(0, \pi)$.
- **Thí dụ 1.3.** $f(x) = \ln\left(1 + \dfrac{1}{\sin x}\right)$ có $f'(x) = \dfrac{-\cot x}{1 + \sin x}$; $f''(x) = \dfrac{1 + \sin x + \sin x \cos^2 x}{\sin^2 x (1 + \sin x)^2} > 0$ nên là hàm lồi trên $(0, \pi)$.
- **Thí dụ 1.4.** $f(x) = \dfrac{1}{\sin x}$ là hàm lồi trên $(0, \pi)$.
- **Thí dụ 1.5.** $f(x) = \sin x$ có $f''(x) = -\sin x < 0$ nên là hàm lõm trên $(0; \pi)$.

## 2. Bất đẳng thức Karamata

**Định nghĩa 2.1 (Các bộ trội).** Cho hai bộ số $x = (x_1, \dots, x_n)$ và $y = (y_1, \dots, y_n)$. Ta nói bộ $x$ trội hơn bộ $y$ ($x \succ y$ hoặc $y \prec x$) nếu:
(1) $x_1 \ge x_2 \ge \dots \ge x_n$ và $y_1 \ge y_2 \ge \dots \ge y_n$;
(2) $\sum_{i=1}^k x_i \ge \sum_{i=1}^k y_i, \forall k = \overline{1, n-1}$;
(3) $\sum_{i=1}^n x_i = \sum_{i=1}^n y_i$.

**Định lí 2.1 (Bất đẳng thức Karamata).** *Cho hai bộ số thực $(x_1, \dots, x_n)$ và $(y_1, \dots, y_n)$ với $x_i, y_i \in I(a, b)$ thỏa mãn $x \succ y$. Khi đó, với mọi hàm lồi chặt $f$ ta đều có*

$$f(x_1) + f(x_2) + \dots + f(x_n) \ge f(y_1) + f(y_2) + \dots + f(y_n). \quad (2.1)$$

*Dấu "$=$" xảy ra khi và chỉ khi $x_i = y_i, \forall i = \overline{1, n}$.*

**Chứng minh (quy nạp theo $n$).**
- **Bước 1 ($n = 2$):** Ta có $x_1 \ge y_1 \ge y_2 \ge x_2$, nên tồn tại $\alpha \in [0; 1]$ sao cho $y_1 = \alpha x_1 + (1 - \alpha)x_2$, kéo theo $y_2 = (1 - \alpha)x_1 + \alpha x_2$. Do $f$ lồi nên $f(y_1) + f(y_2) \le f(x_1) + f(x_2)$.
- **Bước 2:** Giả sử (2.1) đúng với $n$. Xét $n + 1$: vì $x_1 \ge y_1$ và $x_1 + x_2 = y_1 + (x_1 + x_2 - y_1)$, theo bước 1 có $f(x_1) + f(x_2) \ge f(y_1) + f(x_1 + x_2 - y_1)$. Hơn nữa $(x_1 + x_2 - y_1, x_3, \dots, x_{n+1}) \succ (y_2, y_3, \dots, y_{n+1})$, nên theo giả thiết quy nạp suy ra (2.2) đúng với $n + 1$.

## 3. Sắp thứ tự trong tam giác

Nếu $\alpha_1 \ge \alpha_2 \ge \alpha_3$ là ba góc của tam giác ($\alpha_1 + \alpha_2 + \alpha_3 = \pi$) thì:
- **Nhận xét 3.1 (Mọi tam giác):** $(\pi, 0, 0) \succ (\alpha_1, \alpha_2, \alpha_3) \succ \left(\dfrac{\pi}{3}, \dfrac{\pi}{3}, \dfrac{\pi}{3}\right)$.
- **Nhận xét 3.2 (Tam giác nhọn):** $\left(\dfrac{\pi}{2}, \dfrac{\pi}{2}, 0\right) \succ (\alpha_1, \alpha_2, \alpha_3) \succ \left(\dfrac{\pi}{3}, \dfrac{\pi}{3}, \dfrac{\pi}{3}\right)$.
- **Nhận xét 3.3 (Tam giác tù):** $(\pi, 0, 0) \succ (\alpha_1, \alpha_2, \alpha_3) \succ \left(\dfrac{\pi}{2}, \dfrac{\pi}{4}, \dfrac{\pi}{4}\right)$.

## 4. Phát hiện và chứng minh các bất đẳng thức lượng giác trong tam giác

**Thí dụ 4.1.** *Với mọi tam giác nhọn $ABC$ ta luôn có $1 < \sqrt{\cos A} + \sqrt{\cos B} + \sqrt{\cos C} \le \dfrac{3\sqrt{2}}{2}$.*

**Lời giải.** Giả sử $A \ge B \ge C$. Áp dụng BĐT Karamata cho hàm lõm $f(x) = \sqrt{\cos x}$ với $\left(\dfrac{\pi}{2}, \dfrac{\pi}{2}, 0\right) \succ (A, B, C) \succ \left(\dfrac{\pi}{3}, \dfrac{\pi}{3}, \dfrac{\pi}{3}\right)$ ta được $3f\left(\dfrac{\pi}{3}\right) \ge f(A) + f(B) + f(C) \ge 2f\left(\dfrac{\pi}{2}\right) + f(0)$, tức $1 < \sqrt{\cos A} + \sqrt{\cos B} + \sqrt{\cos C} \le \dfrac{3\sqrt{2}}{2}$.

**Thí dụ 4.2.** *Với mọi tam giác $ABC$, chứng minh $\sqrt{3} \le \dfrac{\cos\frac{A}{2}}{1 + \sin\frac{A}{2}} + \dfrac{\cos\frac{B}{2}}{1 + \sin\frac{B}{2}} + \dfrac{\cos\frac{C}{2}}{1 + \sin\frac{C}{2}} < 2$.*

**Lời giải.** Áp dụng Karamata cho hàm lồi $f(x) = \dfrac{\cos\frac{x}{2}}{1 + \sin\frac{x}{2}}$ trên $(0, \pi)$: $3f\left(\dfrac{\pi}{3}\right) \le f(A) + f(B) + f(C) < f(\pi) + 2f(0) = 2$.

**Thí dụ 4.3.** *Cho tam giác $ABC$ tù. Chứng minh rằng $\left(1 + \dfrac{1}{\sin A}\right)\left(1 + \dfrac{1}{\sin B}\right)\left(1 + \dfrac{1}{\sin C}\right) \ge 6 + 4\sqrt{2}$.*

**Lời giải.** Áp dụng Karamata cho hàm lồi $f(x) = \ln\left(1 + \dfrac{1}{\sin x}\right)$ trên $(0, \pi)$ với $(A, B, C) \succ \left(\dfrac{\pi}{2}, \dfrac{\pi}{4}, \dfrac{\pi}{4}\right)$ ta được $\sum f(A) \ge f\left(\dfrac{\pi}{2}\right) + 2f\left(\dfrac{\pi}{4}\right) = \ln\left[2(1 + \sqrt{2})^2\right] = \ln(6 + 4\sqrt{2})$.

**Thí dụ 4.4.** *Với mọi tam giác $ABC$, chứng minh $\dfrac{h_a}{bc\sin A} + \dfrac{h_b}{ac\sin B} + \dfrac{h_c}{ab\sin C} \ge \dfrac{\sqrt{3}}{R}$.*

**Lời giải.** Vì $\dfrac{h_a}{bc\sin A} = \dfrac{1}{2R\sin A}$, BĐT tương đương $\dfrac{1}{\sin A} + \dfrac{1}{\sin B} + \dfrac{1}{\sin C} \ge 2\sqrt{3}$, đúng theo Karamata cho hàm lồi $f(x) = \dfrac{1}{\sin x}$.

**Thí dụ 4.5.** *Với mọi tam giác $ABC$, chứng minh $\sin A + \sin B + \sin C \le \cos\left(\dfrac{A + B}{4}\right) + \cos\left(\dfrac{B + C}{4}\right) + \cos\left(\dfrac{C + A}{4}\right)$.*

**Lời giải.** Viết lại vế phải thành $\sin\left(\dfrac{\pi + C}{4}\right) + \sin\left(\dfrac{\pi + A}{4}\right) + \sin\left(\dfrac{\pi + B}{4}\right)$. Với $A \ge B \ge C$, dễ kiểm tra $(A, B, C) \succ \left(\dfrac{\pi + A}{4}, \dfrac{\pi + B}{4}, \dfrac{\pi + C}{4}\right)$. Áp dụng Karamata cho hàm lõm $f(x) = \sin x$ trên $(0; \pi)$ có đpcm.

**Thí dụ 4.6.** *Với mọi tam giác $ABC$ và $0 < \alpha \le 1$, chứng minh $1 < \sin^\alpha\dfrac{A}{2} + \sin^\alpha\dfrac{B}{2} + \sin^\alpha\dfrac{C}{2} \le \dfrac{3}{2^\alpha}$.*

**Lời giải.** Hàm $f(x) = \sin^\alpha\dfrac{x}{2}$ lõm trên $(0; \pi)$ với $0 < \alpha \le 1$. Áp dụng Karamata cho $(\pi, 0, 0) \succ (A, B, C) \succ \left(\dfrac{\pi}{3}, \dfrac{\pi}{3}, \dfrac{\pi}{3}\right)$ suy ra đpcm.

**Thí dụ 4.7.** *Cho tam giác $ABC$. Chứng minh $\dfrac{1}{1 + \sqrt{\sin A}} + \dfrac{1}{1 + \sqrt{\sin B}} + \dfrac{1}{1 + \sqrt{\sin C}} \ge \dfrac{3\sqrt{2}}{\sqrt{2} + \sqrt[4]{3}}$.*

**Lời giải.** Hàm $f(x) = \dfrac{1}{1 + \sqrt{\sin x}}$ là hàm lồi trên $(0; \pi)$. Áp dụng Karamata cho $(A, B, C) \succ \left(\dfrac{\pi}{3}, \dfrac{\pi}{3}, \dfrac{\pi}{3}\right)$ có đpcm.

## 5. Bài tập

- **Bài 5.1.** Cho $n \ge 4$, $0 \le a_i \le \dfrac{\pi}{2}$, $S := \sum_{i=1}^n a_i \le 2\pi$. Chứng minh $4 \le \sum_{i=1}^n \sin a_i \le n\sin\dfrac{S}{n}$.
- **Bài 5.2.** Cho $\triangle ABC$ có ba góc $\alpha_1, \alpha_2, \alpha_3$. Chứng minh:
  1) $0 < \sum \sin\alpha_i \le \dfrac{3\sqrt{3}}{2}$;
  2) $0 < \sum \sqrt{\sin\alpha_i} \le 3\left(\dfrac{3}{4}\right)^{1/4}$;
  3) $0 < \prod \sin\alpha_i \le \dfrac{3\sqrt{3}}{8}$;
  4) $\dfrac{3}{4} \le \sum \sin^2\dfrac{\alpha_i}{2} < 1$;
  5) $0 < \sum_{\text{sym}} \sin\dfrac{\alpha_1}{2}\sin\dfrac{\alpha_2}{2} \le \dfrac{3}{4}$.
- **Bài 5.3.** Cho $\triangle ABC$ nhọn. Chứng minh:
  1) $2 < \sum \sin\alpha_i \le \dfrac{3\sqrt{3}}{2}$;
  2) $2 < \sum \sqrt{\sin\alpha_i} \le 3\left(\dfrac{3}{4}\right)^{1/4}$;
  3) $0 < \prod \sin\dfrac{\alpha_i}{2} \le \dfrac{1}{8}$;
  4) $\dfrac{1}{2} < \sum \sin\dfrac{\alpha_1}{2}\sin\dfrac{\alpha_2}{2} \le \dfrac{3}{4}$.
- **Bài 5.4.** Cho $\triangle ABC$ tù. Chứng minh:
  1) $0 < \sum \sin\alpha_i < 1 + \sqrt{2}$;
  2) $0 < \sum \sqrt{\sin\alpha_i} < 1 + 2^{3/4}$;
  3) $0 < \prod \sin\alpha_i < \dfrac{1}{2}$;
  4) $0 < \sum \sin\dfrac{\alpha_1}{2}\sin\dfrac{\alpha_2}{2} < \dfrac{2 - \sqrt{2}}{4} + \sqrt{\dfrac{2 - \sqrt{2}}{2}}$.
- **Bài 5.5.** Cho $\triangle ABC$. Chứng minh:
  1) $2 < \sum \cos\dfrac{\alpha_i}{2} \le \dfrac{3\sqrt{3}}{2}$;
  2) $2 < \sum \cos^2\dfrac{\alpha_i}{2} \le \dfrac{9}{2}$;
  3) $\prod \cos\alpha_i \le \dfrac{1}{8}$;
  4) $0 < \prod \cos\dfrac{\alpha_i}{2} \le \dfrac{3\sqrt{3}}{8}$;
  5) $\sum \cos\alpha_1\cos\alpha_2 \le \dfrac{3}{4}$.
- **Bài 5.6.** Cho $\triangle ABC$ nhọn. Chứng minh: (1) $0 < \sum \cos\alpha_i \le \dfrac{3}{2}$; (2) $\dfrac{1}{2} < \prod \cos\dfrac{\alpha_i}{2} \le \dfrac{3\sqrt{3}}{8}$.
- **Bài 5.7.** Cho $\triangle ABC$ tù. Chứng minh $0 < \prod \cos\dfrac{\alpha_i}{2} < \dfrac{1 + \sqrt{2}}{4}$.
- **Bài 5.8.** Cho $\triangle ABC$ không nhọn. Chứng minh $\sum \tan\dfrac{\alpha_i}{2} \ge 2\sqrt{2} - 1$.
- **Bài 5.9.** Cho $\triangle ABC$ nhọn và $m \ge 1$. Chứng minh: (1) $\sum \tan^m\alpha_i \ge 3^{\frac{m+2}{2}}$; (2) $\sum \tan^m\dfrac{\alpha_i}{2} \ge 3^{\frac{m-2}{2}}$; (3) $0 < \prod \tan\dfrac{\alpha_i}{2} \le \dfrac{\sqrt{3}}{9}$.
- **Bài 5.10 (Hệ quả Bài 5.9).** Cho $\triangle ABC$ nhọn. Chứng minh: (1) $\sum \tan\alpha_i \ge 3\sqrt{3}$; (2) $\sum \tan^2\alpha_i \ge 9$; (3) $\sum \tan\dfrac{\alpha_i}{2} \ge \sqrt{3}$; (4) $\sum \tan^2\dfrac{\alpha_i}{2} \ge 1$.
