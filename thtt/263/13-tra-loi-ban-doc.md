---
layout: thtt_article
title: "Trả lời bạn đọc (Đường dây nóng ôn thi Đại học)"
slug: "13-tra-loi-ban-doc"
section: "Trả lời bạn đọc"
author: "L.T.N. (Hà Nội)"
issue: 263
month: "05"
year: 1999
magazine_pages: "22–23"
pages: "22–23"
lang: vi
permalink: /thtt/263/13-tra-loi-ban-doc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/263/photos/banner-tra-loi-ban-doc.webp' | relative_url }}" alt="Chuyên mục Trả lời bạn đọc">
</figure>

*Qua "Đường dây nóng" dành cho các bạn chuẩn bị thi Đại học, Tòa soạn dành hai số liên tiếp 263 và 264 để giải đáp những băn khoăn thường gặp của thí sinh.*

## 1. Tiếp tuyến từ trục tung tới đồ thị $y = -x^4 + 2x^2 - 1$

**Hỏi** *(N.D.H., PTTH Châu Văn Liêm, Cần Thơ):* Trong đề thi Đại học Y Dược TP. Hồ Chí Minh năm 1998 có câu: *"Tìm tất cả các điểm của trục tung sao cho từ đó có thể kẻ được ba tiếp tuyến tới đồ thị $y = -x^4 + 2x^2 - 1$"*. Em đã đọc một số đáp án nhưng còn nghi ngờ tính đúng đắn, mong Tòa soạn cho lời giải chuẩn xác.

**Đáp:** Đây là bài toán từng xuất hiện trong đề 72 của Bộ đề tuyển sinh và nhiều tài liệu tham khảo đã giải sai. Lời giải đúng như sau:

Gọi điểm trên trục tung là $A(0; y_0)$. Đường thẳng qua $A$ có hệ số góc $k$ là $y = kx + y_0$. Đường thẳng này tiếp xúc với đồ thị khi và chỉ khi hệ sau có nghiệm $x$:
$$\begin{cases} -x^4 + 2x^2 - 1 = kx + y_0, & (1) \\ -4x^3 + 4x = k. & (2) \end{cases}$$

**Điều kiện cần:** Giả sử từ $A$ kẻ được đúng $3$ tiếp tuyến tới đồ thị. Vì đồ thị nhận trục tung làm trục đối xứng nên số tiếp tuyến không song song với trục hoành kẻ từ $A$ phải là một số chẵn. Do tổng số tiếp tuyến bằng $3$ (số lẻ), bắt buộc phải có tiếp tuyến song song với trục hoành ($k = 0$) đi qua $A$. Thay $k = 0$ vào hệ:
$$\begin{cases} -x^4 + 2x^2 - 1 = y_0, \\ -4x^3 + 4x = 0. \end{cases}$$
Ta thu được $x = 0 \implies y_0 = -1$, hoặc $x = \pm 1 \implies y_0 = 0$.

**Điều kiện đủ:**
1. *Xét $y_0 = -1$:* Hệ trở thành:
   $$\begin{cases} -x^4 + 2x^2 = kx, & (3) \\ -4x^3 + 4x = k. & (4) \end{cases}$$
   Thế (4) vào (3): $-x^4 + 2x^2 = (-4x^3 + 4x)x \iff 3x^4 - 2x^2 = 0 \iff x = 0$ hoặc $x = \pm\dfrac{\sqrt{6}}{3}$.
   Ứng với đó có $3$ giá trị hệ số góc phân biệt là $k = 0$ và $k = \pm\dfrac{4\sqrt{6}}{9}$. Vậy từ $A(0; -1)$ kẻ được đúng $3$ tiếp tuyến tới đồ thị.

2. *Xét $y_0 = 0$:* Hệ trở thành:
   $$\begin{cases} -x^4 + 2x^2 - 1 = kx, & (5) \\ -4x^3 + 4x = k. & (6) \end{cases}$$
   Thế (6) vào (5): $-x^4 + 2x^2 - 1 = (-4x^3 + 4x)x \iff 3x^4 - 2x^2 - 1 = 0 \iff (x^2 - 1)(3x^2 + 1) = 0 \iff x = \pm 1$.
   Thay vào (6) cả hai đều cho $k = 0$. Như vậy từ $A(0; 0)$ chỉ kẻ được đúng $1$ tiếp tuyến tới đồ thị (tiếp xúc tại hai điểm $(-1; 0)$ và $(1; 0)$).

*Kết luận:* Có duy nhất một điểm $A(0; -1)$ trên trục tung thỏa mãn bài toán.

*Lưu ý:* Nhiều sách thế $k$ từ (2) vào (1) để được $3x^4 - 2x^2 - 1 - y_0 = 0$ (*) rồi cho rằng *"kẻ được 3 tiếp tuyến $\iff$ (*) có 3 nghiệm $x$"* — điều này sai vì một tiếp tuyến có thể có hai tiếp điểm nên số nghiệm $x$ không đồng nhất với số giá trị $k$. Lời giải trên đồng thời giải quyết luôn yêu cầu *"tìm $A$ để kẻ được đúng $1$ tiếp tuyến"*, khi đó đáp số là $A(0; 0)$.

## 2. Gộp công thức tích phân $I_n = \int_0^{\pi/2} \sin^n x\,dx$

**Hỏi** *(N.T.T.H., PTTH Kim Liên, Hà Nội):* Khi tính $I_n = \displaystyle\int_0^{\pi/2} \sin^n x\,dx$ (đề 23 Bộ đề tuyển sinh), ta có kết quả:
$$I_n = \begin{cases} \dfrac{(n - 1)!!}{n!!}\cdot \dfrac{\pi}{2} & \text{nếu } n \text{ chẵn}, \\[6pt] \dfrac{(n - 1)!!}{n!!} & \text{nếu } n \text{ lẻ}. \end{cases}$$
Có thể viết gộp $I_n$ thành một công thức duy nhất không?

**Đáp:** Có thể viết gọn thành:
$$I_n = \frac{(n - 1)!!}{n!!}\left[\frac{\pi + 2}{4} + (-1)^n \cdot \frac{\pi - 2}{4}\right].$$

## 3. Tính tích phân $I = \int_0^{2000\pi} \sin^{1999} x\,dx$

**Hỏi** *(Nhóm bạn lớp 12, PTTH Biên Hòa, Hà Nam):* Tính tích phân $I = \displaystyle\int_0^{2000\pi} \sin^{1999} x\,dx$.

**Đáp:** Nhận xét $f(x) = \sin^{1999} x$ là hàm số lẻ, liên tục và tuần hoàn với chu kì $T = 2\pi$. Sử dụng hai kết quả cơ bản:
1. Nếu $f(x)$ liên tục và lẻ trên $[-a; a]$ thì $\displaystyle\int_{-a}^a f(x)\,dx = 0$ (đề 93 Bộ đề tuyển sinh).
2. Nếu $f(x)$ liên tục trên $\mathbb{R}$ và tuần hoàn với chu kì $T$ thì $\displaystyle\int_0^T f(x)\,dx = \int_a^{a+T} f(x)\,dx$ với mọi $a \in \mathbb{R}$.

   *Chứng minh:* Ta tách
   $$\int_a^{a+T} f(x)\,dx = \int_a^T f(x)\,dx + \int_T^{a+T} f(x)\,dx. \tag{7}$$
   Ở tích phân sau, đặt $u = x - T \iff x = u + T$ ($dx = du$), ta có:
   $$\int_T^{a+T} f(x)\,dx = \int_0^a f(u + T)\,du = \int_0^a f(u)\,du = \int_0^a f(x)\,dx. \tag{8}$$
   Thế (8) vào (7) suy ra $\displaystyle\int_a^{a+T} f(x)\,dx = \int_a^T f(x)\,dx + \int_0^a f(x)\,dx = \int_0^T f(x)\,dx$.

Áp dụng hai kết quả trên (tách $[0; 2000\pi]$ thành $1000$ đoạn độ dài $2\pi$; *bản gốc in nhầm hệ số $999$*):
$$I = \int_0^{2\pi} f(x)\,dx + \int_{2\pi}^{4\pi} f(x)\,dx + \dots + \int_{1998\pi}^{2000\pi} f(x)\,dx = 1000\int_0^{2\pi} f(x)\,dx = 1000\int_{-\pi}^{\pi} f(x)\,dx = 0.$$

## 4. Biện luận số nghiệm phương trình $(x - 1)^2 = 2|x - k|$

**Hỏi** *(Nhóm học sinh PTTH Lê Quý Đôn, Đà Nẵng):* Khi biện luận số nghiệm phương trình $(x - 1)^2 = 2|x - k|$, chúng em đưa về tuyển hai phương trình:
$$\left[\begin{aligned} 2(x - k) &= (x - 1)^2 \\ 2(x - k) &= -(x - 1)^2 \end{aligned}\right. \iff \left[\begin{aligned} x^2 - 4x + 2k + 1 &= 0 & (1) \\ x^2 - 2k + 1 &= 0 & (2) \end{aligned}\right.$$
nhưng khi xét tình huống (1) và (2) có nghiệm chung thì bị rối. Có cách nào gọn hơn không?

**Đáp:** Rất tốt khi các em phát hiện số nghiệm phương trình ban đầu không đơn giản bằng tổng số nghiệm của (1) và (2) do khả năng có nghiệm chung. Để xử lí gọn gàng, hãy cô lập tham số $2k$:
$$\left[\begin{aligned} 2k &= -x^2 + 4x - 1, \\ 2k &= x^2 + 1. \end{aligned}\right.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/263/figures/fig-13-parabol.svg' | relative_url }}" alt="Đồ thị hai parabol y = -x^2 + 4x - 1 và y = x^2 + 1">
  <figcaption>Hợp hai parabol $y = -x^2 + 4x - 1$ và $y = x^2 + 1$ cắt đường thẳng $y = 2k$</figcaption>
</figure>

Số nghiệm của phương trình ban đầu chính là số giao điểm của đường thẳng nằm ngang $y = 2k$ với hợp của hai parabol $y = -x^2 + 4x - 1$ (đỉnh $(2; 3)$) và $y = x^2 + 1$ (đỉnh $(0; 1)$), hai parabol này tiếp xúc/cắt nhau tại $(1; 2)$. Từ đồ thị suy ra ngay:

- Nếu $\left[\begin{aligned} 2k &> 3 \\ 2k &< 1 \end{aligned}\right. \iff \left[\begin{aligned} k &> \dfrac{3}{2} \\ k &< \dfrac{1}{2} \end{aligned}\right.$ thì phương trình có $2$ nghiệm.
- Nếu $2k \in \{1;\; 2;\; 3\} \iff k \in \left\{\dfrac{1}{2};\; 1;\; \dfrac{3}{2}\right\}$ thì phương trình có đúng $3$ nghiệm.
- Nếu $2k \in (1; 2) \cup (2; 3) \iff k \in \left(\dfrac{1}{2}; 1\right) \cup \left(1; \dfrac{3}{2}\right)$ thì phương trình có $4$ nghiệm.
