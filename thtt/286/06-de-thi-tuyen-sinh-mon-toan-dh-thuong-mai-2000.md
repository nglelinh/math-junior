---
layout: thtt_article
title: "Đề thi tuyển sinh môn Toán trường Đại học Thương mại năm 2000"
slug: "06-de-thi-tuyen-sinh-mon-toan-dh-thuong-mai-2000"
section: "Các kì thi toán"
author: "LTN"
issue: 286
month: "04"
year: 2001
magazine_pages: "8–9, 23"
pages: "8–9, 23"
lang: vi
permalink: /thtt/286/06-de-thi-tuyen-sinh-mon-toan-dh-thuong-mai-2000/
---

## Đề thi

**Câu I.**
1. Khảo sát và vẽ đồ thị $(C)$ của hàm số $y = x^3 - 3x + 1$.
2. Cho điểm $A(x_0, y_0)$ thuộc $(C)$, tiếp tuyến với $(C)$ tại $A$ cắt $(C)$ tại điểm $B$ khác $A$. Tìm hoành độ điểm $B$ theo $x_0$.

**Câu II.** Cho hệ phương trình:
$$\begin{cases} x + ay - a = 0 \\ x^2 + y^2 - x = 0. \end{cases}$$
1. Tìm tất cả các giá trị của $a$ để hệ phương trình đã cho có hai nghiệm phân biệt.
2. Gọi $(x_1, y_1)$, $(x_2, y_2)$ là các nghiệm của hệ đã cho, hãy chứng minh $(x_2 - x_1)^2 + (y_2 - y_1)^2 \le 1$. Dấu bằng xảy ra khi nào?

**Câu III.**
1. Giải phương trình:
$$\sqrt{3}\sin 2x - 2\cos^2 x = 2\sqrt{2 + 2\cos 2x}.$$
2. Hãy chứng minh: Trong $\triangle ABC$ nếu $\operatorname{cotg} A, \operatorname{cotg} B, \operatorname{cotg} C$ theo thứ tự tạo thành cấp số cộng thì $a^2, b^2, c^2$ cũng tạo thành cấp số cộng.

**Câu IV.**
1. Tìm giá trị lớn nhất và nhỏ nhất của hàm số:
$$y = \sin^6 x + \cos^6 x + a\sin x\cos x.$$
2. Tính tích phân:
$$\int_0^{\pi/2} \frac{4\sin x\,dx}{(\sin x + \cos x)^3}.$$

**Câu V.**
1. Cho $\triangle ABC$, biết $A(2, -1)$ và phương trình hai đường phân giác trong *(xem lưu ý hiệu đính ở lời giải: phân giác ngoài)* của góc $B$ và góc $C$ lần lượt là:
$$(d_B) : x - 2y + 1 = 0, \qquad (d_C) : x + y + 3 = 0.$$
Tìm phương trình của đường thẳng chứa cạnh $BC$.
2. Viết phương trình của đường thẳng đi qua điểm $M(2, -1, 0)$, vuông góc và cắt đường thẳng $(d)$ có phương trình:
$$\begin{cases} 5x + y + z + 2 = 0 \\ x - y + 2z + 1 = 0. \end{cases}$$

## Hướng dẫn giải

**Câu I.**
1. Bạn đọc tự giải.
2. Vì $A(x_0, y_0) \in (C)$ nên $y_0 = x_0^3 - 3x_0 + 1$. Phương trình tiếp tuyến $(d)$ tại $A$ của $(C)$ là:
   $$y - f(x_0) = f'(x_0)(x - x_0) \iff y - (x_0^3 - 3x_0 + 1) = (3x_0^2 - 3)(x - x_0).$$
   Hoành độ điểm chung của $(d)$ và $(C)$ là các nghiệm của phương trình:
   $$(x^3 - 3x + 1) - (x_0^3 - 3x_0 + 1) = (3x_0^2 - 3)(x - x_0) \iff (x - x_0)^2(x + 2x_0) = 0 \iff \left[\begin{aligned} x &= x_0 \\ x &= -2x_0. \end{aligned}\right.$$
   Từ đó ta thấy: nếu $x_0 \ne 0$ thì $(d)$ cắt $(C)$ tại $B$ có hoành độ $x_B = -2x_0$ mà $B$ khác $A$.

**Câu II.**
1. Viết hệ về dạng:
   $$\begin{cases} x + a(y - 1) = 0 & (1) \\ \left(x - \dfrac{1}{2}\right)^2 + y^2 = \dfrac{1}{4}. & (2) \end{cases}$$
   Phương trình $(1)$ là phương trình đường thẳng $(\Delta)$ quay quanh $A(0; 1)$ và phương trình $(2)$ là phương trình đường tròn $(C)$ tâm $I\left(\dfrac{1}{2}; 0\right)$, bán kính $R = \dfrac{1}{2}$. Hệ có 2 nghiệm phân biệt $\iff$ khoảng cách từ $I$ tới $(\Delta)$ nhỏ hơn $R$:
   $$\frac{\left|\dfrac{1}{2} - a\right|}{\sqrt{1 + a^2}} < \frac{1}{2} \iff 3a^2 - 4a < 0 \iff 0 < a < \frac{4}{3}.$$
2. Với $0 < a < \dfrac{4}{3}$ thì $(\Delta)$ cắt $(C)$ tại $M, N$ mà $MN \le 2R = 1$. Vì $M(x_1, y_1)$ và $N(x_2, y_2)$ nên $\sqrt{(x_1 - x_2)^2 + (y_1 - y_2)^2} \le 1 \implies \text{đpcm}$. (Dấu bằng xảy ra khi $(\Delta)$ đi qua tâm $I$, tức $a = \dfrac{1}{2}$.)

**Câu III.**
1. Phương trình $\iff 2\sqrt{3}\sin x\cos x - 2\cos^2 x = 4|\cos x|$
   $$\iff \left[\begin{aligned} &\begin{cases} \cos x \ge 0 \\ \cos x(\sqrt{3}\sin x - \cos x - 2) = 0 \end{cases} \\ &\begin{cases} \cos x < 0 \\ \cos x(\sqrt{3}\sin x - \cos x + 2) = 0 \end{cases} \end{aligned}\right. \iff \left[\begin{aligned} &\cos x = 0 \\ &\begin{cases} \cos x > 0 \\ \sin\left(x - \frac{\pi}{6}\right) = 1 \text{ (vô nghiệm)} \end{cases} \\ &\begin{cases} \cos x < 0 \\ \sin\left(x - \frac{\pi}{6}\right) = -1 \text{ (vô nghiệm)} \end{cases} \end{aligned}\right. \iff x = \frac{\pi}{2} + k\pi \quad (k \in \mathbb{Z}).$$
2. Áp dụng định lí hàm số côsin và hàm số sin ta có:
   $$\operatorname{cotg} A = \frac{R(b^2 + c^2 - a^2)}{abc};\quad \operatorname{cotg} B = \frac{R(c^2 + a^2 - b^2)}{abc};\quad \operatorname{cotg} C = \frac{R(a^2 + b^2 - c^2)}{abc}.$$
   Nếu $\operatorname{cotg} A, \operatorname{cotg} B, \operatorname{cotg} C$ theo thứ tự lập thành cấp số cộng thì $\operatorname{cotg} A + \operatorname{cotg} C = 2\operatorname{cotg} B$:
   $$\implies \frac{R}{abc}\left[(b^2 + c^2 - a^2) + (a^2 + b^2 - c^2)\right] = \frac{2R}{abc}(c^2 + a^2 - b^2) \implies 2b^2 = 2(c^2 + a^2 - b^2) \implies 2b^2 = a^2 + c^2 \implies \text{đpcm}.$$

**Câu IV.**
1. $y = 1 - \dfrac{3}{4}\sin^2 2x + \dfrac{a}{2}\sin 2x$. Đặt $\sin 2x = t \in [-1; 1]$ thì $y = -\dfrac{3}{4}t^2 + \dfrac{a}{2}t + 1$. Giá trị lớn nhất và nhỏ nhất của hàm số đã cho chính là GTLN và GTNN của $f(t) = -\dfrac{3}{4}t^2 + \dfrac{a}{2}t + 1$ với $t \in [-1; 1]$. Vì $f'(t) = -\dfrac{3}{2}t + \dfrac{a}{2}$ có nghiệm $t = \dfrac{a}{3}$ nên so sánh $\dfrac{a}{3}$ với $\pm 1$ sẽ có các khả năng:
   - *KN1:* $a < -3$ thì $\dfrac{a}{3} < -1$, khi đó $y_{\text{LN}} = f(-1) = \dfrac{1}{4} - \dfrac{a}{2}$; $y_{\text{NN}} = f(1) = \dfrac{1}{4} + \dfrac{a}{2}$.
   - *KN2:* $a > 3$ thì $\dfrac{a}{3} > 1$, khi đó $y_{\text{LN}} = f(1) = \dfrac{1}{4} + \dfrac{a}{2}$; $y_{\text{NN}} = f(-1) = \dfrac{1}{4} - \dfrac{a}{2}$.
   - *KN3:* $-3 \le a \le 3$ hay $-1 \le \dfrac{a}{3} \le 1$ thì $y_{\text{LN}} = f\left(\dfrac{a}{3}\right) = \dfrac{a^2}{12} + 1$ và
     $$y_{\text{NN}} = \min\{f(1); f(-1)\} = \begin{cases} \dfrac{1}{4} + \dfrac{a}{2} & \text{nếu } -3 \le a \le 0, \\ \dfrac{1}{4} - \dfrac{a}{2} & \text{nếu } 0 < a \le 3. \end{cases}$$
2. Gọi tích phân cần tính là $I$. Đặt $u = \dfrac{\pi}{2} - x \iff x = \dfrac{\pi}{2} - u$ ta có:
   $$I = \int_0^{\pi/2} \frac{4\sin u\,du}{(\cos u + \sin u)^3} = \int_0^{\pi/2} \frac{4\cos x\,dx}{(\sin x + \cos x)^3} = J.$$
   Mặt khác:
   $$2I = I + J = \int_0^{\pi/2} \frac{4\,dx}{(\sin x + \cos x)^2} = \int_0^{\pi/2} \frac{2\,d\left(x + \dfrac{\pi}{4}\right)}{\sin^2\left(x + \dfrac{\pi}{4}\right)} = \left.-2\operatorname{cotg}\left(x + \frac{\pi}{4}\right)\right|_0^{\pi/2} = -2(-1 - 1) = 4 \implies I = 2.$$

**Câu V.**
1. Gọi điểm đối xứng của $A(2, -1)$ qua các đường thẳng $(d_B)$ và $(d_C)$ theo thứ tự là $A_1$ và $A_2$, ta tính được $A_1(0, 3)$ và $A_2(-2, -5)$. Đường thẳng đi qua $B, C$ cũng là đường thẳng đi qua $A_1(0, 3)$, $A_2(-2, -5)$ nên có phương trình:
   $$\frac{y - 3}{x - 0} = \frac{-5 - 3}{-2 - 0} \iff y - 3 = 4x \iff 4x - y + 3 = 0.$$
   *Lưu ý kiểm nghiệm bằng hình vẽ:* Đối với các bài tính toán về phương pháp tọa độ sau khi giải cần phải vẽ hình kiểm nghiệm. Ở bài này theo hình vẽ đề bài cần phải sửa lại: *"...Phương trình hai đường phân giác (ngoài) của góc $B$ và góc $C$ lần lượt là $(d_B)$ và $(d_C)$..."*.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/286/figures/fig-09-dhthuongmai-cau5.svg' | relative_url }}" alt="Hình vẽ kiểm nghiệm Câu V.1 Đề thi ĐH Thương mại 2000">
  <figcaption>Hình vẽ kiểm nghiệm Câu V.1</figcaption>
</figure>

2. $(d) : \begin{cases} 5x + y + z + 2 = 0 \\ x - y + 2z + 1 = 0. \end{cases}$ Đặt $\begin{cases} x = t \\ y + z = -2 - 5t \\ -y + 2z = -1 - t \end{cases} \iff \begin{cases} x = t \\ y = -1 - 3t \\ z = -1 - 2t \end{cases} \implies (d)$ có vectơ chỉ phương $\vec{v} = (1, -3, -2)$.

   Lấy $H(t, -1 - 3t, -1 - 2t) \in (d) \implies \overrightarrow{HM} = (2 - t, 3t, 1 + 2t)$.
   Ta có $\overrightarrow{HM} \perp (d) \iff \overrightarrow{HM}\cdot\vec{v} = (2 - t) - 9t - 2(1 + 2t) = 0 \iff t = 0 \implies H(0, -1, -1)$.
   Đường thẳng đi qua $M(2, -1, 0)$ vuông góc và cắt $(d)$ chính là đường thẳng đi qua $H, M$ với $\overrightarrow{HM} = (2, 0, 1)$ và có phương trình:
   $$\begin{cases} x = 2 + 2t \\ y = -1 \\ z = t. \end{cases}$$

> **Đón đọc THTT số 287 (5-2001):**
> - Dành cho thi Đại học: *Đề thi tuyển sinh môn Toán vào Học viện Kĩ thuật quân sự năm 2000 với lời giải*; *Các tính chất của một tam giác đặc biệt*.
> - Dành cho THCS: *Đề thi môn Toán vào khối chuyên Toán – Tin ĐHKHTN – ĐHQG Hà Nội*; *Chứng minh bất đẳng thức bằng phương pháp phản chứng*.
> - Các chuyên mục: *Một hình học kì lạ*, *Cách chứng minh ngắn gọn một bất đẳng thức hình học do Garfunkel nêu ra*, *Đường xoắn ốc vàng trong hội họa*, cùng Câu lạc bộ, Giải trí toán học, Sai lầm ở đâu, Cuộc chơi Đoán tuổi và biết ai qua ảnh... — *THTT*
