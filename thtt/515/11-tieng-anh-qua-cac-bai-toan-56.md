---
layout: thtt_article
title: "Tiếng Anh qua các bài toán — Bài số 56, Bài dịch số 53 & Math Jokes"
slug: "11-tieng-anh-qua-cac-bai-toan-56"
section: "Tiếng Anh qua các bài toán"
author: "Nguyễn Phú Hoàng Lan – Hồ Hải"
issue: 515
month: 5
year: 2020
magazine_pages: "43"
lang: vi
permalink: /thtt/515/11-tieng-anh-qua-cac-bai-toan-56/
---

## Bài số 56

**Problem.** Find the stationary points of the function $y(x)$ which is given implicitly as follows:
$$x^2 - 4xy - y^2 + 20 = 0 \quad (y > 0). \tag{1}$$

**Solution.** We need to solve the equation $y'(x) = 0$.
Differentiating both sides of $(1)$ with respect to $x$ gives:
$$2x - 4(y + xy') - 2y \cdot y' = 0,$$
using the product rule and chain rule. Hence $y' = \frac{x - 2y}{2x + y}$.
Then $y' = 0$ implies $x = 2y$ $(2)$. Substituting $(2)$ into $(1)$ yields $4y^2 - 8y^2 - y^2 + 20 = 0 \implies y = 2$ (since $y > 0$), so the unique stationary point is $(x; y) = (4; 2)$.

**Từ vựng:**
- *stationary point*: điểm dừng
- *implicitly*: ẩn (cho dưới dạng ẩn)
- *deriviate / differentiate*: lấy đạo hàm
- *chain rule*: quy tắc đạo hàm hàm hợp

*Translated by Nguyễn Phú Hoàng Lan (College of Science, Vietnam National University, Hanoi)*

---

## Bài dịch số 53

**Bài toán.** Trong một phép thử xác suất có hai biến cố $A$ và $B$ với $P(A) = \frac{1}{3}, \; P(B) = \frac{1}{4}$ và $P(A' \cap B') = \frac{3}{5}$. Tìm $P(A \cap B)$.

*Lưu ý.* $A'$ là phần bù của biến cố $A$.

**Lời giải.** Ta có:
$$P(A \cup B) = 1 - P\big((A \cup B)'\big) = 1 - P(A' \cap B') = 1 - \frac{3}{5} = \frac{2}{5}.$$
Từ $P(A \cup B) = P(A) + P(B) - P(A \cap B)$, suy ra:
$$P(A \cap B) = P(A) + P(B) - P(A \cup B) = \frac{1}{3} + \frac{1}{4} - \frac{2}{5} = \frac{7}{12} - \frac{2}{5} = \frac{11}{60}.$$

*Hồ Hải (Hà Nội)*

---

## Math Jokes

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/515/photos/ill-math-jokes.webp' | relative_url }}" alt="Chuyên mục Math Jokes">
</figure>

Một giáo sư toán học người Texas được sinh viên hỏi: *"Toán học dùng để làm gì ạ?"*. Ông đáp: *"Câu hỏi này làm tôi phát ngán! Nếu lần đầu tiên anh dẫn ai đó đến Grand Canyon mà người ta lại hỏi 'Cảnh này dùng để làm gì?', anh sẽ làm gì? Đẩy anh ta xuống vách đá chứ sao!"*
