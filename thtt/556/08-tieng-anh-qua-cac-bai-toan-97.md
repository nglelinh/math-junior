---
layout: thtt_article
title: "Tiếng Anh qua các bài toán – Bài số 97 – Bài dịch số 95"
slug: "tieng-anh-qua-cac-bai-toan-97"
section: "Tiếng Anh qua các bài toán"
author: "Nguyễn Phú Hoàng Lan, Hồ Hải"
issue: 556
month: 10
year: 2023
magazine_pages: "43"
pages: "43"
lang: vi
permalink: /thtt/556/tieng-anh-qua-cac-bai-toan-97/
---

## Bài số 97

**PROBLEM.** *Twenty-four volunteers will be allocated to three schools. The rule is that each school will accept at least one volunteer and all the schools will accept different numbers of volunteers. Then there are different ways of allocating volunteers.*

**Solution:** The answer is $222$.

First, we focus on the condition that each school receives at least one volunteer. We can assign one volunteer to each school first and then the problem is reduced to the problem "How many ways we can distribute $21$ volunteers to three schools and some school might receive no volunteer?".

We can place $21$ stars `*` on a line and place two bars `|` in any two spaces. For example, `|****|** ... ***` means the first school receives no volunteer, the second receives four volunteers and the last receives $17$ volunteers. The number of ways is

$$C_{23}^2 = \frac{23 \times 22}{2} = 253 \text{ (ways)}.$$

Second, we focus on the condition that all schools will accept different numbers of volunteers.

There is one case that all three schools receive the same number of volunteers which is $(8, 8, 8)$.

And from $1$ to $24$, there are $10$ even numbers, excluding $16$ and $24$:

$$2, 4, 6, 8, 10, 12, 14, 18, 20, 22.$$

Each of them corresponds to three ways to allocating volunteers. For examples, number $10$ will give three ways $(5, 5, 14)$, $(5, 14, 5)$, $(14, 5, 5)$. Therefore there are $30$ ways in which exactly two schools receive the same number of volunteers. *(Can you explain why we exclude number $16$ and number $24$ from the above list?)*

Thus, there are $253 - 1 - 30 = 222$ (ways).

*(Notice: We consider all volunteers are the same and hence we are only interested in the number of volunteers each school will receive).*

**Remark:** The exercise is selected from a China Mathematical Olympiad test.

### Từ vựng

| Từ tiếng Anh | Nghĩa tiếng Việt |
| --- | --- |
| *allocate* | phân phối, phân phát |
| *assign* | phân công, ấn định |

*NGUYEN PHU HOANG LAN (College of Science – Vietnam National University, Hanoi)*

## Bài dịch số 95

**BÀI TOÁN 95.** *Nếu tổng chiều dài hai đường chéo của một tứ giác hình con diều bằng $100$ thì giá trị lớn nhất của diện tích tứ giác hình con diều đó bằng bao nhiêu?*

**Lưu ý:** Bài toán này được sưu tầm từ một Kì thi Olimpic Toán học Singapore.

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/556/figures/fig-08-1.svg' | relative_url }}" alt="Tứ giác hình con diều ABCD có hai đường chéo AC, BD cắt nhau tại O">
</figure>

Diện tích tứ giác hình con diều là

$$S = S_{ABD} + S_{CBD} = \frac{1}{2} AO \times BD + \frac{1}{2} CO \times BD = \frac{1}{2}(AO + CO) \times BD = \frac{1}{2} AC \times BD.$$

Ta có: $(AC + BD)^2 \ge 4 AC \cdot BD$.

Nhưng $AC + BD = 100$, từ đó giá trị lớn nhất của diện tích hình con diều bằng

$$\frac{1}{2} \times \frac{100^2}{4} = 1250.$$

Dấu đẳng thức xảy ra khi $AC = BD = 50$.

*Nhận xét.* Kỳ này có hai bạn đọc gửi bài dịch tốt và sớm về Tòa soạn: Nguyễn Quốc Hoàng Anh (Nghệ An) và Cao Minh An (Gia Lai).

*HỒ HẢI (Hà Nội)*
