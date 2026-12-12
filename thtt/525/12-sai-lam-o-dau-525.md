---
layout: thtt_article
title: "Sai lầm ở đâu? — Giải đáp số 521 (Có bao nhiêu tiếp tuyến?) & Biến đổi đồ thị"
slug: "12-sai-lam-o-dau-525"
section: "Sai lầm ở đâu?"
author: "KIHIVI & La Đại Cương (GV THPT Cam Lộ, Quảng Trị)"
issue: 525
month: 3
year: 2021
magazine_pages: "47"
pages: "47"
lang: vi
permalink: /thtt/525/12-sai-lam-o-dau-525/
---

<figure class="thtt-fig thtt-sec-banner">
  <img src="{{ '/public/thtt/525/photos/sec-sai-lam.webp' | relative_url }}" alt="Sai lầm ở đâu?">
</figure>

## Giải đáp: Có bao nhiêu tiếp tuyến? *(Đề đăng trên TH&TT số 521, tháng 11 năm 2020)*

**Phân tích sai lầm.** Chỉ dựa vào số tiếp điểm $x_0$ mà kết luận về số tiếp tuyến kẻ từ $M$ đến $(C)$ là chưa đủ. Với mỗi $x_0$ tìm được cần viết các phương trình tiếp tuyến tương ứng, làm như vậy sẽ biết chính xác số tiếp tuyến cần tìm, tránh ngộ nhận số tiếp tuyến bằng số tiếp điểm.

**Lời giải đúng.** Gọi $M_0(x_0; x_0^4 - 2x_0^2 - 1)$ là điểm thuộc đồ thị $(C)$. Ta có $y' = 4x^3 - 4x,\ y'(x_0) = 4x_0^3 - 4x_0$. Tiếp tuyến với $(C)$ tại $M_0$ có PT:
$$y = (4x_0^3 - 4x_0)(x - x_0) + x_0^4 - 2x_0^2 - 1 \quad (d).$$

Tiếp tuyến $(d)$ đi qua điểm $M\left(\dfrac{7}{3}; -2\right)$ khi và chỉ khi
$$-2 = (4x_0^3 - 4x_0)\left(\frac{7}{3} - x_0\right) + x_0^4 - 2x_0^2 - 1 \Leftrightarrow 9x_0^4 - 28x_0^3 - 6x_0^2 + 28x_0 - 3 = 0$$
$$\Leftrightarrow (x_0^2 - 1)(x_0 - 3)(9x_0 - 1) = 0 \Leftrightarrow x_0 = \pm 1,\ x_0 = 3,\ x_0 = \frac{1}{9}.$$

- Với $x_0 = 1 \Rightarrow y_0 = -2$, PT tiếp tuyến tại $M_1(1; -2)$ là $(d_1): y = -2$.
- Với $x_0 = -1 \Rightarrow y_0 = -2$, PT tiếp tuyến tại $M_2(-1; -2)$ là $(d_2): y = -2$.
- Với $x_0 = 3 \Rightarrow y_0 = 62$, PT tiếp tuyến tại $M_3(3; 62)$ là $(d_3): y = 96x - 266$.
- Với $x_0 = \dfrac{1}{9} \Rightarrow y_0 = -\dfrac{6722}{6561}$, PT tiếp tuyến tại $M_4\left(\dfrac{1}{9}; -\dfrac{6722}{6561}\right)$ là $(d_4): y = -\dfrac{320}{729}x - \dfrac{2134}{2187}$.

Rõ ràng $(d_1) \equiv (d_2)$. Vậy từ $M\left(\dfrac{7}{3}; -2\right)$ kẻ được $3$ tiếp tuyến tới đồ thị $(C): y = x^4 - 2x^2 - 1$. Chọn đáp án **C**.

*Nhận xét (KIHIVI):* Tuyên dương các bạn phát hiện đúng sai lầm từ Bến Tre (Lê Ngô Nhật Huy) và Thừa Thiên Huế (Nguyễn Vinh Trí).

---

## Biến đổi đồ thị

Trong đề học kì I có bài toán: *Cho hàm số $f(x)$ có đạo hàm trên $\mathbb{R}$ là $f'(x) = (x^2 - 1)(x - 2)$. Gọi $S$ là tập tất cả các giá trị nguyên của tham số $m$ để hàm số $g(x) = f(x^2 + m)$ có $5$ điểm cực trị. Số phần tử của tập $S$ là:*

A. $2$ &emsp; B. $5$ &emsp; C. $3$ &emsp; D. Vô số

Bạn Linh Nhi cảm thấy đề khá dễ và đã trình bày lời giải ra giấy nháp như dưới đây:

Ta có: $f'(x) = 0 \Leftrightarrow (x^2 - 1)(x - 2) = 0 \Leftrightarrow \left[\begin{array}{l} x = \pm 1 \\ x = 2 \end{array}\right.$.

Từ đây ta có thể phục hồi đồ thị hàm số $y = f(x)$ như hình bên với các điểm cực trị là $x = -1,\ x = 1,\ x = 2$ và các giá trị cực trị chỉ mang tính tương đối.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/525/figures/fig-12-1.svg' | relative_url }}" alt="Đồ thị hàm số y = f(x) với các điểm cực trị x = -1, 1, 2">
</figure>

Từ đồ thị hàm số $y = f(x)$ thì ta suy ra được đồ thị hàm số $(C): y = f(x^2)$ như hình dưới với đúng $5$ điểm cực trị (Chú ý: hàm số $y = f(x^2)$ là hàm số chẵn).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/525/figures/fig-12-2.svg' | relative_url }}" alt="Đồ thị hàm số y = f(x^2) đối xứng qua trục tung với 5 điểm cực trị">
</figure>

Vì nếu ta tịnh tiến $(C): y = f(x^2)$ theo $\vec{u}(-m; 0)$ sẽ thu được đồ thị $(C'): y = f(x^2 + m)$ nên số điểm cực trị của hàm số $y = f(x^2 + m)$ luôn bằng số điểm cực trị của hàm số $y = f(x^2)$ với mọi giá trị của $m$. Do đó đáp án cần chọn là **D**.

**Theo bạn lời giải trên đã đúng chưa?**

*La Đại Cương (GV THPT Cam Lộ, Quảng Trị)*
