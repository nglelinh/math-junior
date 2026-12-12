---
layout: thtt_article
title: "Tiếng Anh qua các bài toán — Bài số 24 & Bài dịch số 21"
slug: 13-tieng-anh-qua-cac-bai-toan-bai-so-24
section: "Tiếng Anh qua các bài toán"
author: "Nguyễn Phú Hoàng Lân, Hồ Hải"
issue: 483
month: "09"
year: 2017
magazine_pages: "42"
pages: [44]
lang: vi
permalink: /thtt/483/13-tieng-anh-qua-cac-bai-toan-bai-so-24/
---

## Bài số 24 *(Nguyễn Phú Hoàng Lân, Trường ĐHKHTN, ĐHQG Hà Nội)*

**Problem.** Prove or disprove the statement: *"The function $f(x) = \sin x^2$ is periodic."*

**Remark.** For this problem, we use two facts about a differentiable periodic function $f: \mathbb{R} \to \mathbb{R}$:
- (i) $f$ is bounded, i.e., there exists $M$ such that $|f(x)| \le M$ for all $x$;
- (ii) $f'$ is also a periodic function.

**Solution.** We show that $f(x) = \sin x^2$ is not periodic. Suppose it were periodic. By (ii), its derivative $f'(x) = 2x \cos x^2$ would also be periodic, and hence by (i) $f'(x)$ would be bounded. However, taking $x_n = \sqrt{2n\pi}$ gives $f'(x_n) = 2\sqrt{2n\pi}\cos(2n\pi) = 2\sqrt{2n\pi}$, which is unbounded. Therefore $f(x) = \sin x^2$ is not periodic.

**Từ vựng:** *disprove* (bác bỏ), *statement* (phát biểu / mệnh đề), *section* (mục, chuyên mục), *issue* (số báo), *unbounded* (không bị chặn).

## Bài dịch số 21 *(Hồ Hải, Hà Nội)*

**Bài toán.** Hãy xây dựng một hàm số $f(x)$ sao cho đồ thị của nó có đúng $4$ đường tiệm cận: $y = -3$, $y = 2$, $x = 0$ và $x = 1$.

**Lời giải.** Ta đặt $f(x) = 2$ khi $x \ge 1$ và $f(x) = -3$ khi $x \le 0$, nhờ đó $\lim_{x \to +\infty} f(x) = 2$ và $\lim_{x \to -\infty} f(x) = -3$ (cho hai tiệm cận ngang $y = 2$ và $y = -3$).

Để tạo hai tiệm cận đứng $x = 0$ và $x = 1$, ta dùng hàm $y = \tan x$ trên $\left(-\frac{\pi}{2}; \frac{\pi}{2}\right)$ rồi biến đổi về khoảng $(0; 1)$ bằng phép thay $y = \tan\pi(x - 0{,}5)$. Vậy hàm số cần tìm là:
$$f(x) = \begin{cases} 2 & \text{nếu } x \ge 1, \\ -3 & \text{nếu } x \le 0, \\ \tan\pi(x - 0{,}5) & \text{nếu } 0 < x < 1. \end{cases}$$

**Câu hỏi mở rộng:** Có thể xây dựng hàm số $f(x)$ có vô số đường tiệm cận đứng trên đoạn $[0; 1]$ hay không?
*(Tuyên dương các bạn có bài dịch tốt tại Yên Bái, Hưng Yên, Thừa Thiên Huế, Quảng Nam, Đồng Nai, Vĩnh Long, Bến Tre, Đồng Tháp.)*
