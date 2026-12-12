---
layout: thtt_article
title: "Sai lầm ở đâu? — Giải đáp \"Có đúng không?\" & Sai ở đâu?"
slug: "14-sai-lam-o-dau"
section: "Sai lầm ở đâu?"
author: "KIHIVI & Nguyễn Anh Vũ"
issue: 515
month: 5
year: 2020
magazine_pages: "47"
pages: "47"
lang: vi
permalink: /thtt/515/14-sai-lam-o-dau/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/515/photos/sec-sai-lam-o-dau.webp' | relative_url }}" alt="Chuyên mục Sai lầm ở đâu?">
</figure>

## Giải đáp: Có đúng không? (Đề đăng trên TH&TT số 511, tháng 1/2020)

**Phân tích sai lầm.** Lời giải của bạn Nam mới chỉ giải quyết ý thứ hai: khi hàm số *đã có* giá trị lớn nhất thì giá trị lớn nhất đó $\le 2$, nhưng quên kiểm tra điều kiện để hàm số *có* giá trị lớn nhất. Vì vậy lời giải đó đã nhận cả $m = -1$, trong khi với $m = -1$ hàm số không có giá trị lớn nhất (vì tại $y = 1$ phương trình vô nghiệm).

**Lời giải đúng.** Lấy $y$ thuộc tập giá trị của hàm số, khi đó tồn tại $x \in \mathbb{R}$ sao cho:
$$y = \frac{x^2 - mx - 3}{x^2 + x + 2} \iff (y - 1)x^2 + (y + m)x + y + 3 = 0.$$
- Nếu $y = 1$ thì $(1 + m)x = -4$; để tồn tại $x$ cần $m \ne -1$.
- Nếu $y \ne 1$, để tồn tại $x$ cần $\Delta \ge 0 \iff 3y^2 + 2(4 - m)y - m^2 - 12 \le 0$, giải ra:
$$\frac{m - 4 - 2\sqrt{m^2 - 2m + 13}}{3} \le y \le \frac{m - 4 + 2\sqrt{m^2 - 2m + 13}}{3}.$$

Do đó giá trị lớn nhất của $y$ (khi tồn tại) là $\frac{m - 4 + 2\sqrt{m^2 - 2m + 13}}{3}$. Để thỏa mãn yêu cầu bài toán:
$$\frac{m - 4 + 2\sqrt{m^2 - 2m + 13}}{3} \le 2 \iff -2 - 2\sqrt{5} \le m \le -2 + 2\sqrt{5}.$$
Kết hợp điều kiện tồn tại giá trị lớn nhất ($m \ne -1$ khi biên trên bằng $1$, cụ thể tại $m = -1$ thì biên trên chính bằng $\frac{-5 + 2\sqrt{16}}{3} = 1$ nhưng $y = 1$ không đạt được), các giá trị nguyên $m$ thỏa mãn là:
$$m \in \left[-2 - 2\sqrt{5};\; -2 + 2\sqrt{5}\right] \setminus \{-1\} \implies m \in \{-6; -5; -4; -3; -2; 0; 1; 2\}.$$
Vậy có $8$ giá trị nguyên của $m$. Đáp án đúng là **C**.

*Nhận xét (KIHIVI):* Đã không có bạn đọc nào phát hiện được sai lầm này.

---

## Sai ở đâu?

Trong giờ ôn tập tích phân ở lớp 12T, thầy giáo cho bài tập trắc nghiệm:

> *Cho hàm số $y = f(x)$ liên tục và là hàm số lẻ trên đoạn $[-2; 2]$. Biết $\int_{-1}^{0} f(x)\,dx = -1$ và $\int_{1/2}^{1} f(-2x)\,dx = 2$. Khẳng định nào sau đây đúng?*
>
> - **A.** $\int_{0}^{1} f(x)\,dx = -1$;
> - **B.** $\int_{1/2}^{1} f(x)\,dx = -4$;
> - **C.** $\int_{-2}^{2} f(x)\,dx = 2\int_{0}^{2} f(x)\,dx$;
> - **D.** $\int_{0}^{2} f(x)\,dx = -3$.

Bạn Nhật Khánh xung phong lên bảng giải như sau:
1. Với hàm lẻ liên tục trên $[-a; a]$, đặt $t = -x \Rightarrow dx = -dt$, ta có $\int_{-a}^{0} f(x)\,dx = -\int_{0}^{a} f(x)\,dx$. Suy ra $\int_{0}^{1} f(x)\,dx = -\int_{-1}^{0} f(x)\,dx = 1$, nên **A sai**.
2. $\int_{-2}^{2} f(x)\,dx = \int_{-2}^{0} f(x)\,dx + \int_{0}^{2} f(x)\,dx = 0$, nên **C sai**.
3. Từ giả thiết $\int_{1/2}^{1} f(-2x)\,dx = 2 \Rightarrow -2 = \int_{1/2}^{1} f(2x)\frac{1}{2}\,d(2x) \Rightarrow \int_{1/2}^{1} f(2x)\,d(2x) = -4$. Mà $\int_{a}^{b} f(x)\,dx = \int_{a}^{b} f(u)\,du$, nên $\int_{1/2}^{1} f(x)\,dx = -4$, chọn **B**.

Khi Khánh giải xong, Xuân Hoài hỏi: *"Bạn Khánh cho mình hỏi đáp án D sai như thế nào?"* và Khánh hơi lúng túng. Theo các bạn, Nhật Khánh giải đúng chưa?

*(Nguyễn Anh Vũ — GV THPT chuyên Chu Văn An, Hoài Nhơn, Bình Định)*
