---
layout: thtt_article
title: "Hướng dẫn giải Đề số 6"
slug: "07-huong-dan-giai-de-so-6"
section: "Thử sức trước kì thi"
author: "Nguyễn Lái (GV THPT chuyên Lương Văn Chánh, Phú Yên)"
issue: 441
month: "03"
year: 2014
magazine_pages: "11, 27"
pages: "11, 27"
lang: vi
permalink: /thtt/441/07-huong-dan-giai-de-so-6/
---

**Câu 1.** 2) Hàm số được viết lại dưới dạng

$$y = m(x^3 - 3x + 1) + 6x - 5.$$

Điểm cố định của $(C_m)$ có tọa độ $(x; y)$ thỏa mãn hệ

$$\begin{cases} x^3 - 3x + 1 = 0 \\ y = 6x - 5. \end{cases}$$

Đặt $f(x) = x^3 - 3x + 1$, thì $f'(x) = 3x^2 - 3 = 0 \Leftrightarrow x = 1$ hoặc $x = -1$. Vì $f_{\text{CĐ}} \cdot f_{\text{CT}} = f(-1) \cdot f(1) < 0$ nên PT $x^3 - 3x + 1 = 0$ có 3 nghiệm phân biệt. Từ đó $(C_m)$ luôn đi qua 3 điểm cố định nằm trên đường thẳng có PT $y = 6x - 5$.

**Câu 2.** ĐK: $\cos x \ne 0$; $\cos 2x \ne 0$. PT đã cho tương đương với

$$4\sin x \cdot \sin 2x \cdot \cos 2x \cdot \cos 3x = \tan x \cdot \sin 2x \cdot \cos 6x.$$

*Đáp số.* $x = \dfrac{k\pi}{3}$ ($k \in \mathbb{Z}$).

**Câu 3.** ĐK: $x \ge -1$; $y \ge -1$. Đặt $a = 2\sqrt{1 + x}$, $b = \sqrt{1 + y}$ thì hệ trở thành

$$\begin{cases} a^2 - b^2 + 3b - 3 = 0 \\ 2ab - 3a + 1 = 0. \end{cases}$$

Từ hệ trên ta biến đổi về dạng số phức như sau

$$(a^2 - b^2 + 3b - 3) + (2ab - 3a + 1)\mathrm{i} = 0 \Leftrightarrow (a + b\mathrm{i})^2 - 3\mathrm{i}(a + b\mathrm{i}) + \mathrm{i} - 3 = 0$$

$$\Leftrightarrow z^2 - 3\mathrm{i}z + \mathrm{i} - 3 = 0 \quad (a + b\mathrm{i} = z \in \mathbb{C}).$$

Giải PT này ta được $z_1 = 1 + \mathrm{i}$; $z_2 = -1 + 2\mathrm{i}$. Suy ra $a = 1, b = 1$.

*Đáp số.* Hệ có nghiệm $(x; y)$ là $\left(-\dfrac{3}{4}; 0\right)$.

**Câu 4.** Ta có

$$I = \int_0^{\frac{\pi}{4}} \mathrm{e}^x \cdot \tan^2 x \, \mathrm{d}x + \int_0^{\frac{\pi}{4}} \mathrm{e}^x \cdot \ln(\cos x) \, \mathrm{d}x = J + K. \tag{1}$$

$$J = \int_0^{\frac{\pi}{4}} \mathrm{e}^x \left(\frac{1}{\cos^2 x} - 1\right) \mathrm{d}x = \int_0^{\frac{\pi}{4}} \mathrm{e}^x \, \mathrm{d}(\tan x) + 1 - \mathrm{e}^{\frac{\pi}{4}}$$

$$= \left.\mathrm{e}^x \cdot \tan x\right|_0^{\frac{\pi}{4}} - \int_0^{\frac{\pi}{4}} \mathrm{e}^x \cdot \tan x \, \mathrm{d}x + 1 - \mathrm{e}^{\frac{\pi}{4}}$$

$$= 1 - \int_0^{\frac{\pi}{4}} \mathrm{e}^x \cdot \tan x \, \mathrm{d}x = 1 + \int_0^{\frac{\pi}{4}} \mathrm{e}^x \, \mathrm{d}(\ln(\cos x)) = 1 - \mathrm{e}^{\frac{\pi}{4}} \ln\sqrt{2} - \int_0^{\frac{\pi}{4}} \mathrm{e}^x \cdot \ln(\cos x) \, \mathrm{d}x. \tag{2}$$

Từ (1) và (2) có $I = J + K = 1 - \mathrm{e}^{\frac{\pi}{4}} \ln\sqrt{2}$.

**Câu 5.** Sử dụng PP hình hộp ngoại tiếp tứ diện tính được

$$V_{ABCD} = \frac{\sqrt{2}}{12}\sqrt{(b^2 + c^2 - a^2)(a^2 + c^2 - b^2)(a^2 + b^2 - c^2)}.$$

Từ BĐT Cauchy cho 3 số dương (lưu ý các mặt của tứ diện gần đều là các tam giác nhọn) ta thấy $\max V_{ABCD} = \dfrac{\sqrt{2}}{12}$ đạt được khi $a = b = c = 1$.

**Câu 6.** Áp dụng BĐT $\dfrac{1}{x} + \dfrac{1}{y} \ge \dfrac{4}{x + y}$ ($x > 0, y > 0$) ta có

$$S = \left(\frac{1}{b + c - a} + \frac{1}{a + c - b}\right) + 2\left(\frac{1}{b + c - a} + \frac{1}{a + b - c}\right) + 3\left(\frac{1}{a + c - b} + \frac{1}{a + b - c}\right)$$

$$\ge \frac{2}{c} + \frac{4}{b} + \frac{6}{a}.$$

Từ giả thiết có $\dfrac{2}{b} + \dfrac{1}{c} = a$, nên

$$\frac{2}{c} + \frac{4}{b} + \frac{6}{a} = 2\left(\frac{1}{c} + \frac{2}{b} + \frac{3}{a}\right) = 2\left(\frac{3}{a} + a\right) \ge 4\sqrt{3}.$$

Vậy $S \ge 4\sqrt{3} \Rightarrow \min S = 4\sqrt{3} \Leftrightarrow a = b = c = \sqrt{3}$.

**Câu 7a.** Lưu ý $B, C$ là giao điểm của đường thẳng $BC$ và đường tròn $(C)$ ngoại tiếp $\triangle ABC$.

*Đáp số.* $B(-1; 0)$; $C(3; 1)$.

**Câu 8a.** PT mặt cầu cần tìm là

$$(x - 1)^2 + \left(y - \frac{1}{2}\right)^2 + (z - 1)^2 = \frac{5}{4}.$$

**Câu 9a.** Giả sử số $\overline{abc}$ thỏa mãn đề bài thì $a, b, c$ được lấy trong tập $X = \{1, 2, 3, 4, 5, 6, 7, 8, 9\}$. Ta có một cách duy nhất sắp xếp 3 số đó theo thứ tự tăng dần. Do đó số phần tử của $E$ là $|E| = C_9^3$. Chọn $\overline{abc}$ là số chẵn, ta có các trường hợp sau:

- $c = 8$ thì $a, b$ được lấy từ các số $1, 2, 3, 4, 5, 6, 7$, số cách chọn trong TH này là $C_7^2$.
- $c = 6$ thì $a, b$ được lấy từ các số $1, 2, 3, 4, 5$, số cách chọn trong TH này là $C_5^2$.
- $c = 4$ thì $a, b$ được lấy từ các số $1, 2, 3$, số cách chọn trong TH này là $C_3^2$.

Gọi $A$ là tập các biến cố $\overline{abc}$ là số chẵn của tập $E$ thì số phần tử của $A$ là $|A| = C_7^2 + C_5^2 + C_3^2$. Vậy xác suất cần tìm là

$$\frac{|A|}{|E|} = \frac{C_7^2 + C_5^2 + C_3^2}{C_9^3} = \frac{17}{42}.$$

**Câu 7b.** Hai đường tròn cần tìm có PT là

$$(x - 2)^2 + (y + 1)^2 = 32; \qquad (x + 2)^2 + (y - 3)^2 = 32.$$

**Câu 8b.** Hai điểm $B, C$ là giao điểm của đường thẳng $BC$ với mặt cầu $(C)$ nhận đường tròn $(ABC)$ làm đường tròn lớn.

*Đáp số.* $B(-1; 0; 0)$, $C(3; 1; 0)$.

**Câu 9b.** PT đã cho được viết dưới dạng

$$\left(\frac{2 + \sqrt{3}}{2}\right)^x + \left(\frac{2 - \sqrt{3}}{2}\right)^x - 2 = 0.$$

Khảo sát hàm số $f(x) = \left(\dfrac{2 + \sqrt{3}}{2}\right)^x + \left(\dfrac{2 - \sqrt{3}}{2}\right)^x - 2$ ta thấy hàm $f'(x)$ đồng biến, liên tục trên $(-\infty; +\infty)$ và $x \to -\infty \Rightarrow f'(x) \to -\infty$; $x \to +\infty \Rightarrow f'(x) \to +\infty$. Từ đó PT $f'(x) = 0$ có đúng 1 nghiệm $x_0$, nên PT $f(x) = 0$ có nhiều nhất hai nghiệm. Thử lại ta thấy PT $f(x) = 0$ có hai nghiệm $x = 0$; $x = 1$.
