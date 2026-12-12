---
layout: thtt_article
title: "Tiếng Anh qua các bài toán — Bài số 23 & Bài dịch số 20"
slug: 07-tieng-anh-qua-cac-bai-toan-bai-so-23
section: "Tiếng Anh qua các bài toán"
author: "Nguyễn Phú Hoàng Lân (ĐHKHTN, ĐHQG Hà Nội), Hồ Hải (Hà Nội)"
issue: 482
month: "08"
year: 2017
magazine_pages: "20"
pages: [22]
lang: vi
permalink: /thtt/482/07-tieng-anh-qua-cac-bai-toan-bai-so-23/
---

## Bài số 23

**Problem.** Let $f: \mathbb{R} \to \mathbb{R}$ be a differentiable and periodic function. Prove that:
- (i) $f$ is bounded, i.e. there exists $M$ such that $|f(x)| \le M, \; \forall x$.
- (ii) $f'$ is also a periodic function.

**Solution.** Since $f$ is periodic, there exists a number $T > 0$ such that $f(x) = f(x + T)$ for all $x$. In particular, the range of $f$ is equal to $f([0; T])$. On the other hand, $f$ is continuous on $[0; T]$, so it attains its maximum and minimum values on $[0; T]$. Hence (i) is done.

For part (ii), by the definition of derivative, for any $x_0$:
$$f'(x_0) = \lim_{x \to x_0} \frac{f(x) - f(x_0)}{x - x_0} = \lim_{x + T \to x_0 + T} \frac{f(x + T) - f(x_0 + T)}{(x + T) - (x_0 + T)} = f'(x_0 + T).$$

*Remark:* One can use these properties to prove that $f(x) = \sin x^2$, $f(x) = \cos x^2$, ... are not periodic.

**Từ vựng:**
- *differentiable*: có đạo hàm
- *periodic*: tuần hoàn
- *bounded*: bị chặn
- *range (of a function)*: tập giá trị (của một hàm số)

*Nguyễn Phú Hoàng Lân (Trường ĐHKHTN, ĐHQG Hà Nội)*

## Bài dịch số 20

**Bài toán.** Hãy xây dựng một hàm số xác định trên khoảng $(0, 1)$ nhưng không liên tục tại bất kỳ điểm nào trên khoảng đó.

**Lời giải.** Xét hàm số Dirichlet:
$$f(x) = \begin{cases} 1 & \text{nếu } x \in \mathbb{Q} \cap (0, 1) \\ 0 & \text{trong các trường hợp còn lại.} \end{cases}$$
- Nếu $x_0 \in \mathbb{Q} \cap (0, 1)$ thì $f(x_0) = 1$. Chọn dãy số vô tỉ $x_n = x_0 - \dfrac{1}{\sqrt{n^2 + 1}} \to x_0$: với $n$ đủ lớn $x_n \in (0, 1)$ và $f(x_n) = 0 \not\to f(x_0)$.
- Nếu $x_0 \in (0, 1) \setminus \mathbb{Q}$ thì $f(x_0) = 0$. Viết khai triển thập phân $x_0 = 0{,}a_1 a_2 \dots a_n \dots$ và chọn dãy số hữu tỉ $x_n = 0{,}a_1 a_2 \dots a_n \to x_0$: ta có $f(x_n) = 1 \not\to f(x_0)$.

Vậy $f(x)$ không liên tục tại mọi điểm $x_0 \in (0, 1)$.

**Câu hỏi mở rộng:** Có thể xây dựng một hàm $f(x)$ thỏa yêu cầu trên nhưng $|f(x)|$ lại liên tục trên $(0, 1)$ hay không? *(Có, ví dụ $f(x) = 1$ trên $\mathbb{Q}$ và $-1$ trên $\mathbb{R}\setminus\mathbb{Q}$).*

*Bạn đọc có bài dịch tốt:* Nguyễn Lê Thanh Hằng (Quảng Nam), Lê Minh Quân & Huỳnh Lý Vân Anh (Vĩnh Long), Lê Ngô Nhật Huy (Bến Tre). — *Hồ Hải (Hà Nội)*
