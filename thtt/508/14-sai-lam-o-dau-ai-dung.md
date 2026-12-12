---
layout: thtt_article
title: "Sai lầm ở đâu? – Giải đáp số 504 & Bài mới: Ai đúng?"
issue: 508
section: "Sai lầm ở đâu?"
author: "Kihivi – Nguyễn Anh Vũ"
pages: "47"
permalink: /thtt/508/sai-lam-o-dau-ai-dung/
---

<figure class="thtt-fig thtt-header">
  <img src="{{ '/public/thtt/508/photos/header-sai-lam-o-dau.webp' | relative_url }}" alt="Chuyên mục Sai lầm ở đâu?" />
</figure>

## Giải đáp: Sai ở đâu! (Đề đăng trên TH&TT số 504, tháng 6/2019)

**Phân tích.** Lỗi sai bắt nguồn từ việc giải phương trình $(1)$ không đầy đủ và đọc sót điều kiện đề bài: điểm $A$ có hoành độ lớn hơn $1$, nên nghiệm $a = 1$ phải loại. Phương trình $(1)$ có hai nghiệm là $a = 1$ (loại) và $a = 3$ (nhận). Từ đó $AB = 2a = 6$, và diện tích tam giác đều $ABC$ là $\frac{\sqrt{3}}{4}\cdot 6^2 = 9\sqrt{3}$. Do đó phương án **D** mới là đáp án đúng.

**Lời giải đúng.** Tiếp tục từ phương trình $(1)$: $(\sqrt{3})^{a-1} = a \iff (\sqrt{3})^{a-1} - a = 0$.

Xét hàm số $f(a) = (\sqrt{3})^{a-1} - a$ trên $\mathbb{R}$. Ta tính:
$$f'(a) = (\sqrt{3})^{a-1}\ln\sqrt{3} - 1, \qquad f''(a) = (\sqrt{3})^{a-1}\ln^2(\sqrt{3}) > 0, \quad \forall a \in \mathbb{R}.$$
Do $f''(a) > 0$ với mọi $a \in \mathbb{R}$, phương trình $f'(a) = 0$ có nhiều nhất một nghiệm, nên $f(a) = 0$ có nhiều nhất hai nghiệm. Nhẩm thấy $a = 1$ và $a = 3$ đều thỏa mãn, nên đây là hai nghiệm duy nhất của $(1)$. Vì điều kiện hoành độ điểm $A$ lớn hơn $1$, ta loại $a = 1$ và nhận $a = 3$, cho diện tích tam giác bằng $9\sqrt{3}$.

*Kihivi*

## Bài mới: Ai đúng?

Trong giờ bài tập phương trình mũ lớp 12 chuyên Sinh, bạn Thu Thảo hỏi thầy giáo về một bài toán trắc nghiệm còn gây phân vân. Thầy giáo ghi đề lên bảng để cả lớp cùng thảo luận:

**Bài toán.** Số nghiệm thực của phương trình $(x - 2)^{x^2 + 3x} = 1$ $(1)$ là:

**A.** $0$ &emsp; **B.** $1$ &emsp; **C.** $2$ &emsp; **D.** $4$

Có ba bạn nêu hướng giải khác nhau:

- **Đề xuất của bạn Trúc Dịu:** Đây là phương trình mũ nên đặt điều kiện $\begin{cases} x - 2 > 0 \\ x - 2 \neq 1 \end{cases} \iff \begin{cases} x > 2 \\ x \neq 3. \end{cases}$ Khi đó $(1) \iff x^2 + 3x = 0 \iff x = 0$ hoặc $x = -3$, cả hai đều không thỏa mãn điều kiện nên phương trình vô nghiệm. **Chọn A.**
- **Lời giải của bạn Tâm Tuệ:** Phương trình $(1)$ không phải phương trình mũ thông thường; áp dụng tính chất $a^0 = 1$ ($a \neq 0$) ta có:
  $$(1) \iff \begin{cases} x - 2 \neq 0 \\ x^2 + 3x = 0 \end{cases} \iff x = 0 \text{ hoặc } x = -3.$$
  **Chọn C.**
- **Đề xuất của bạn Hồng Trâm:** Đây là phương trình mũ có ẩn ở cơ số, chia hai trường hợp:
  - *TH1:* $x - 2 = 1 \iff x = 3$ là một nghiệm của phương trình.
  - *TH2:* $x - 2 > 0$ và $x - 2 \neq 1 \implies x^2 + 3x = 0 \implies x \in \{0; -3\}$ (loại).
  Vậy phương trình có đúng $1$ nghiệm. **Chọn B.**

Các bạn trong lớp nhìn nhau phân vân. Theo bạn, ai đúng và sai lầm của các lời giải còn lại nằm ở đâu?

*Nguyễn Anh Vũ (GV THPT chuyên Chu Văn An, Hoài Nhơn, Bình Định)*
