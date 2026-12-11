---
layout: thtt_article
title: "Câu 5 đề thi đại học và phương pháp hàm số"
slug: "05-cau-5-de-thi-dai-hoc-va-phuong-phap-ham-so"
section: "Chuẩn bị thi vào Đại học"
author: "Đặng Thanh Hải"
issue: 326
month: "08"
year: 2004
magazine_pages: "7–9"
pages: "7–9"
lang: vi
permalink: /thtt/326/05-cau-5-de-thi-dai-hoc-va-phuong-phap-ham-so/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/326/photos/banner-chuan-bi-dh.webp' | relative_url }}" alt="Chuyên mục Chuẩn bị thi vào Đại học">
</figure>

*(Học viện PKKQ, Hà Tây)*

Trong số 325 (tháng 7.2004) bài *Bàn luận về cách giải đề thi tuyển sinh đại học Môn Toán – Khối A* đã đề cập đến các câu 1, 2, 3, 4. Bài viết này tiếp tục bàn đến câu 5 của đề thi đó. Vấn đề được trình bày ở bài báo này là sử dụng phương pháp hàm số để giải Câu 5 của đề thi khối A và một số bài ở đề khối B và D. Phần tiếp theo để bạn đọc, nhất là các bạn sẽ thi năm sau, có cái nhìn sâu sắc hơn, chúng tôi cũng nêu thêm các cách giải khác của câu 5 đề khối A năm nay.

## Bài toán 1 (Câu V – Đề khối A)

*Cho tam giác $ABC$ không tù, thỏa mãn điều kiện:*
$$\cos 2A + 2\sqrt{2}\cos B + 2\sqrt{2}\cos C = 3. \tag{1}$$
*Tính ba góc của tam giác $ABC$.*

**Lời giải (Cách 1 — Phương pháp hàm số).** Từ giả thiết:
$$0 < A \le \frac{\pi}{2} \Rightarrow 0 < \frac{A}{2} \le \frac{\pi}{4} \Rightarrow 0 < \sin\frac{A}{2} \le \frac{1}{\sqrt{2}}.$$

Ta có:
$$(1) \Leftrightarrow 1 - 2\sin^2 A + 2\sqrt{2}(\cos B + \cos C) = 3 \Leftrightarrow -\sin^2 A + 2\sqrt{2}\sin\frac{A}{2}\cos\frac{B - C}{2} = 1. \tag{2}$$

Vì $2\sqrt{2}\sin\dfrac{A}{2}\cos\dfrac{B - C}{2} \le 2\sqrt{2}\sin\dfrac{A}{2}$ $(3)$, từ $(2), (3)$ có:
$$-\sin^2 A + 2\sqrt{2}\sin\frac{A}{2} - 1 \ge 0.$$

Đặt $t = \sin\dfrac{A}{2}$ thì $-4t^2(1 - t^2) + 2\sqrt{2}t - 1 \ge 0$ $(4)$.

Xét hàm $f(t) = 4t^4 - 4t^2 + 2\sqrt{2}t - 1$, theo $(4)$ phải có $f(t) \ge 0$ với $0 < t \le \dfrac{1}{\sqrt{2}}$ $(5)$.

Tính $f'(t) = 16t^3 - 8t + 2\sqrt{2}$; $f''(t) = 48t^2 - 8 \Rightarrow f''(t) = 0 \Leftrightarrow t = \dfrac{1}{\sqrt{6}}$.

Ta có $f''(t) < 0$ trong $\left(0, \dfrac{1}{\sqrt{6}}\right)$ và $f''(t) > 0$ trong $\left(\dfrac{1}{\sqrt{6}}, \dfrac{1}{\sqrt{2}}\right)$.

Suy ra $f'(t) \ge f'\left(\dfrac{1}{\sqrt{6}}\right) > 0$ nên $f(t)$ đồng biến trên $\left(0, \dfrac{1}{\sqrt{2}}\right] \Rightarrow f(t) \le f\left(\dfrac{1}{\sqrt{2}}\right) = 0$.

Từ đó điều kiện $(5)$ xảy ra chỉ khi $f(t) = 0 \Leftrightarrow t = \dfrac{1}{\sqrt{2}} \Rightarrow \sin\dfrac{A}{2} = \dfrac{1}{\sqrt{2}} \Rightarrow A = \dfrac{\pi}{2}$.

Thay vào $(2)$ được $\cos\dfrac{B - C}{2} = 1 \Rightarrow B = C = \dfrac{\pi}{4}$.

*Nhận xét 1.* Giả thiết của bài toán cho biểu thức đối xứng của hai góc $B$ và $C$, vì vậy có thể dự đoán $\triangle ABC$ cân tại đỉnh $A$. Một cách giải các bài toán dạng này là sử dụng các công thức biến đổi lượng giác để đưa biểu thức $f(A, B, C) = 0$ về $g(A) = 0$ hoặc $g(A) \ge 0$, hoặc $g(A) \le 0$. Từ đó bằng công cụ đạo hàm, khảo sát hàm $g(A)$ và tìm ra lời giải cho bài toán.

- **Bài luyện tập 1:** *Tính ba góc của tam giác $ABC$ nếu $\cos A + \sqrt{3}(\cos B + \cos C) = \dfrac{5}{2}$.*
- **Bài luyện tập 2:** *Cho tam giác $ABC$ có $A = \operatorname{Max}\{A, B, C\}$. Hãy tìm giá trị lớn nhất của biểu thức $S = \sin 2B + \sin 2C + \dfrac{2}{\sin A}$.*

## Bài toán 2 (Câu V – Đề khối B)

*Xác định $m$ để phương trình sau có nghiệm:*
$$m\left(\sqrt{1 + x^2} - \sqrt{1 - x^2} + 2\right) = 2\sqrt{1 - x^4} + \sqrt{1 + x^2} - \sqrt{1 - x^2}. \tag{1}$$

**Lời giải.** Điều kiện: $-1 \le x \le 1$.

Đặt $t = \sqrt{1 + x^2} - \sqrt{1 - x^2}$ thì $t \ge 0$ và $t^2 = 2 - 2\sqrt{1 - x^4} \le 2$ $(*)$.

$$\Rightarrow \begin{cases} 0 \le t \le \sqrt{2} \\ 2\sqrt{1 - x^4} = 2 - t^2. \end{cases}$$

Phương trình $(1)$ tương đương với $m(t + 2) = 2 - t^2 + t$ $(2)$.

Xét hàm $f(t) = \dfrac{-t^2 + t + 2}{t + 2}$. Tính $f'(t) = \dfrac{-t(t + 4)}{(t + 2)^2} < 0$, $\forall t \in (0, \sqrt{2})$.

Suy ra $f(t)$ nghịch biến trên $[0, \sqrt{2}] \Rightarrow$ hàm $f(t)$ có tập giá trị là $[f(\sqrt{2}), f(0)] = [\sqrt{2} - 1, 1]$ $(3)$.

Mặt khác phương trình $(2)$ có nghiệm $\Leftrightarrow m$ thuộc tập giá trị của hàm $f(t)$. Từ $(3)$ suy ra $\sqrt{2} - 1 \le m \le 1$, đó là các giá trị $m$ cần tìm.

*Nhận xét 2.* Cần đổi biến để chuyển PT $(1)$ về PT $m = f(t)$ đơn giản hơn. Sai lầm dễ mắc ở bài toán này là các bạn không tìm đúng điều kiện $(*)$ cho biến mới $t$ nên dẫn đến đáp số sai.

- **Bài luyện tập 3:** *Tìm $m$ để phương trình sau có nghiệm: $\sqrt{4 - x^2} = mx - m + 2$.*

## Bài toán 3 (Câu V – Đề khối D)

*Chứng minh rằng phương trình sau có đúng $1$ nghiệm:*
$$x^5 - x^2 - 2x - 1 = 0. \tag{1}$$

**Lời giải.** Ta có $(1) \Leftrightarrow x^5 = (x + 1)^2$ $(2)$.

Do $(x + 1)^2 \ge 0$ nên $x^5 \ge 0 \Rightarrow x \ge 0$. Với $0 \le x < 1$ thì vế trái nhỏ hơn vế phải suy ra $(2)$ vô nghiệm. Do đó chỉ xét $x \ge 1$.

Xét hàm $f(x) = x^5 - x^2 - 2x - 1$, $\forall x \ge 1$:
$$f'(x) = 5x^4 - 2x - 2 = 2x(x^3 - 1) + 2(x^4 - 1) + x^4 > 0,\quad \forall x \ge 1.$$

Suy ra $f(x)$ đồng biến trên $[1, +\infty)$ và $f(1) f(2) < 0$. Vậy PT đã cho có nghiệm duy nhất trong $(1, 2)$.

*Nhận xét 3.* Để chứng minh phương trình $f(x) = 0$ có đúng một nghiệm $x \in D$ ta chứng tỏ $f(x) = 0$ có nghiệm $x_0 \in D$ (dựa vào tính liên tục và $f(x_1) f(x_2) < 0$) rồi dùng đạo hàm chứng tỏ $f(x)$ đơn điệu trên miền $D$.

*Nhận xét 4.* Sai lầm dễ mắc ở bài toán 3 là chỉ xét tính đơn điệu của $f(x)$ trên $(1, 2)$ mà chưa chứng tỏ phương trình vô nghiệm ngoài khoảng $(1, 2)$.

- **Bài luyện tập 4:** *Cho phương trình $x^n + x^{n-1} + \dots + x^2 + x = 1$ với $n \in \mathbb{N}^*$. Chứng tỏ rằng phương trình có nghiệm dương duy nhất $x_n$ và tìm giới hạn của $x_n$ khi $n$ tăng lên vô hạn.*

## Các cách giải khác của Bài toán 1 (Câu V – Đề khối A)

**Cách 2.** Từ giả thiết có $1 + \sin^2 A - 2\sqrt{2}\sin\dfrac{A}{2}\cos\dfrac{B - C}{2} = 0$:
$$\Leftrightarrow 1 + 4\sin^2\frac{A}{2}\left(1 - \sin^2\frac{A}{2}\right) - 2\sqrt{2}\sin\frac{A}{2}\cos\frac{B - C}{2} = 0$$
$$\Leftrightarrow \left(\sqrt{2}\sin\frac{A}{2} - \cos\frac{B - C}{2}\right)^2 + 2\sin^2\frac{A}{2}\cos A + \sin^2\frac{B - C}{2} = 0$$
$$\Leftrightarrow \begin{cases} \sqrt{2}\sin\dfrac{A}{2} - \cos\dfrac{B - C}{2} = 0 \\ \cos A = 0 \quad (\text{do } \cos A \ge 0 \text{ vì } 0 < A \le \pi/2) \\ \sin\dfrac{B - C}{2} = 0 \end{cases} \Leftrightarrow A = \frac{\pi}{2} \text{ và } B = C = \frac{\pi}{4}.$$

**Cách 3.** Giả thiết tương đương với $2 + 2(1 - \cos^2 A) - 2\sqrt{2}\cos B - 2\sqrt{2}\cos C = 0$:
$$\Leftrightarrow 1 + (\cos^2 B + \cos^2 C + 2\cos A\cos B\cos C) - \sqrt{2}\cos B - \sqrt{2}\cos C = 0 \tag{1}$$
(sử dụng $\cos^2 A + \cos^2 B + \cos^2 C = 1 - 2\cos A\cos B\cos C$).
$$(1) \Leftrightarrow \left(\cos B - \frac{1}{\sqrt{2}}\right)^2 + \left(\cos C - \frac{1}{\sqrt{2}}\right)^2 + 2\cos A\cos B\cos C = 0.$$
Mà $\triangle ABC$ không tù nên $\cos A\cos B\cos C \ge 0$, do đó $\cos B = \cos C = \dfrac{1}{\sqrt{2}}$, $\cos A = 0$. Suy ra $B = C = \dfrac{\pi}{4}$ và $A = \dfrac{\pi}{2}$.

**Cách 4.** Từ biểu thức $\sin^2 A - 2\sqrt{2}\sin\dfrac{A}{2} + 1 \le 0$ biến đổi ta được:
$$\sin^2 A - \sqrt{2}\cdot \frac{1}{\cos(A/2)}\cdot \sin A + 1 \le 0. \tag{2}$$
Đặt $x = \sin A$. Từ $(2)$ bất phương trình $x^2 - \dfrac{\sqrt{2}}{\cos(A/2)}x + 1 \le 0$ phải có nghiệm. Suy ra:
$$\Delta = \frac{2}{\cos^2(A/2)} - 4 \ge 0 \Leftrightarrow 1 - 2\cos^2\frac{A}{2} \ge 0 \Leftrightarrow \cos A \le 0.$$
Mà $\cos A \ge 0$ do $0 < A \le \dfrac{\pi}{2}$. Vậy phải có $A = \dfrac{\pi}{2}$, từ đó $B = C = \dfrac{\pi}{4}$.

**Cách 5.** Đặt $M = \cos 2A + 2\sqrt{2}\cos B + 2\sqrt{2}\cos C - 3 = 2\cos^2 A + 4\sqrt{2}\cos\dfrac{B + C}{2}\cos\dfrac{B - C}{2} - 4$.

Vì $\sin\dfrac{A}{2} > 0$; $\cos\dfrac{B - C}{2} \le 1$ nên $M \le 2\cos^2 A + 4\sqrt{2}\sin\dfrac{A}{2} - 4$. Từ giả thiết $\triangle ABC$ không tù có $\cos A \ge 0$, $\cos^2 A \le \cos A$ suy ra:
$$M \le 2\cos A + 4\sqrt{2}\sin\frac{A}{2} - 4 = 2\left(1 - 2\sin^2\frac{A}{2}\right) + 4\sqrt{2}\sin\frac{A}{2} - 4 = -2\left(\sqrt{2}\sin\frac{A}{2} - 1\right)^2 \le 0.$$
Theo giả thiết $M = 0$, suy ra $\sin\dfrac{A}{2} = \dfrac{1}{\sqrt{2}}$ và $\cos\dfrac{B - C}{2} = 1$, tức là $A = \dfrac{\pi}{2}$ và $B = C = \dfrac{\pi}{4}$.

**Cách 6.** Ta có $1 + \sin^2 A = 2\sqrt{2}\sin\dfrac{A}{2}\cos\dfrac{B - C}{2}$ $(3)$.

Ta có $2\sqrt{2}\sin\dfrac{A}{2}\cos\dfrac{B - C}{2} \le 2\sqrt{2}\sin\dfrac{A}{2}$ $(4)$.

Lại có $1 + \sin^2 A \ge 2\sin A = 4\sin\dfrac{A}{2}\cos\dfrac{A}{2} \ge 4\sin\dfrac{A}{2}\cos\dfrac{\pi}{4} = 2\sqrt{2}\sin\dfrac{A}{2}$ $(5)$.

Từ $(3), (4), (5)$ có $1 + \sin^2 A = 2\sin A = 2\sqrt{2}\sin\dfrac{A}{2}\cos\dfrac{B - C}{2} = 2\sqrt{2}\sin\dfrac{A}{2}$, suy ra $\sin A = 1$ và $\cos\dfrac{B - C}{2} = 1$. Từ đó $A = \dfrac{\pi}{2}$ và $B = C = \dfrac{\pi}{4}$.

*Nhận xét 5.* Trong cách 2 và 3 biến đổi biểu thức thành dạng tổng các số hạng không âm bằng $0$, suy ra từng số hạng phải bằng $0$. Cách 4 đưa về xét PT bậc hai có nghiệm. Trong cách 5 và 6 sử dụng khéo léo bất đẳng thức để đánh giá các giá trị của các biểu thức dẫn đến các điều kiện xác định các góc của tam giác.
