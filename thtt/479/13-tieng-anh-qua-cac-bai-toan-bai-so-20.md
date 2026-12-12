---
layout: thtt_article
title: "Tiếng Anh qua các bài toán — Bài số 20 & Bài dịch số 17"
slug: 13-tieng-anh-qua-cac-bai-toan-bai-so-20
section: "Tiếng Anh qua các bài toán"
author: "Nguyễn Phụ Hoàng Lân (ĐH KHTN, ĐHQG Hà Nội) & Hồ Hải (Hà Nội)"
issue: 479
month: "05"
year: 2017
magazine_pages: "38"
pages: [40]
lang: vi
permalink: /thtt/479/13-tieng-anh-qua-cac-bai-toan-bai-so-20/
---

## Bài số 20

**Problem.** *Construct a function which is determined on $(0, 1)$ but is discontinuous at any point on that interval.*

**Solution.** Consider the following function

$$f(x) = \begin{cases} 1 & \text{if } x \in \mathbb{Q} \cap (0, 1) \\ 0 & \text{otherwise.} \end{cases}$$

If $x_0 = q \in \mathbb{Q} \cap (0, 1)$ then $f(x_0) = 1$. We choose an irrational sequence $\{x_n\} \in \mathbb{R} \setminus \mathbb{Q}$ where $x_n = x_0 - \dfrac{1}{\sqrt{n^2 + 1}}$. It is not difficult to see that $x_n$ is irrational for every $n$ and $x_n \to x_0$. Also for all $n$ large enough $x_n \in (0, 1)$. But by the above construction $f(x_n) = 0$ and the sequence $\{f(x_n)\}$ does not tend to $f(x_0) = 1$.

If $x_0 \in (0, 1)$ and $x_0$ is irrational then $f(x_0) = 0$. Suppose that $x_0 = 0.a_1 a_2 \dots a_n \dots$ is the decimal expansion of $x_0$. We choose a rational sequence $\{x_n\} \in \mathbb{Q}$ as follows $x_1 = 0.a_1$, $x_2 = 0.a_1 a_2$, $x_3 = 0.a_1 a_2 a_3$, ..., $x_n = 0.a_1 a_2 \dots a_n$, ... By the above construction $f(x_n) = 1$ and the sequence $\{f(x_n)\}$ does not tend to $f(x_0) = 0$. Therefore, we have shown that $f(x)$ is discontinuous at any point $x_0 \in (0, 1)$.

**Question:** Can we construct a function $f(x)$ with the above requirements but $|f(x)|$ is continuous on $(0, 1)$?

**Từ vựng:**
- *discontinuous*: không liên tục
- *rational*: hữu tỉ
- *irrational*: vô tỉ

*NGUYỄN PHỤ HOÀNG LÂN (Trường ĐHKHTN, ĐHQG Hà Nội)*

---

## Bài dịch số 17

**Bài toán.** *Không sử dụng máy tính cầm tay, so sánh hai số $e^\pi$ và $\pi^e$.*

**Lời giải.** Đặt $a = e^\pi$ và $b = \pi^e$. Việc lấy lôgarit tự nhiên giữ nguyên chiều bất đẳng thức, do đó $a > b$ khi và chỉ khi $\ln a > \ln b$ $(1)$.

Nhưng bất đẳng thức $(1)$ tương đương với $\pi\ln e > e\ln\pi$ hay tương đương với $\dfrac{\ln e}{e} > \dfrac{\ln\pi}{\pi}$.

Xét hàm số $f(x) = \dfrac{\ln x}{x}$. Ta có $f'(x) = \dfrac{1 - \ln x}{x^2}$ luôn nhỏ hơn $0$, khi $x > e$. Do đó hàm $f(x)$ nghịch biến với $x > e$. Từ đó bất đẳng thức $\dfrac{\ln e}{e} > \dfrac{\ln\pi}{\pi}$ đúng. Vì vậy $e^\pi > \pi^e$.

*Nhận xét (Hồ Hải, Hà Nội):* Tuyên dương các bạn có lời dịch tốt và gửi bài sớm đến từ Hà Nội, Nam Định, Thừa Thiên Huế, Quảng Nam, Bến Tre, Vĩnh Long.
