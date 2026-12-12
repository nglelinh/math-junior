---
layout: thtt_article
title: "Tiếng Anh qua các bài toán — Bài số 5 & Bài dịch số 2"
slug: 13-tieng-anh-qua-cac-bai-toan-bai-so-5
section: "Tiếng Anh qua các bài toán"
author: "Nguyễn Phú Hoàng Lân (Trường ĐHKHTN, ĐHQG Hà Nội) & Lê Mai (Hà Nội)"
issue: 464
month: "02"
year: 2016
magazine_pages: "38"
pages: [40]
lang: vi
permalink: /thtt/464/13-tieng-anh-qua-cac-bai-toan-bai-so-5/
---

## Bài số 5

**Problem.** Let $f(x)$ be a non-negative continuous function on the closed interval $[0, 1]$ such that $\displaystyle\int_0^1 f(x)\,dx = 0$. Prove that $f(x) = 0\;\; \forall x \in [0, 1]$.

**Solution.** Suppose that there exists a point $c \in [0, 1]$ such that $f(c) > 0$. First, we consider the case $c \in (0, 1)$. By the continuity of the function $f(x)$, there exists a number $\delta > 0$ such that

$$|f(x) - f(c)| < \frac{f(c)}{2} \quad \forall x \in [c - \delta, c + \delta].$$

Furthermore, we can make $\delta$ smaller so that $[c - \delta, c + \delta] \subset [0, 1]$. In particular, we have

$$f(x) > f(c) - \frac{f(c)}{2} = \frac{f(c)}{2} > 0$$

for every $x \in [c - \delta, c + \delta] \subset [0, 1]$. Now from the non-negativity of $f(x)$, we have

$$\int_0^1 f(x)\,dx \ge \int_{c-\delta}^{c+\delta} \frac{f(c)}{2}\,dx = \delta f(c) > 0.$$

This is a contradiction.

For the case $c = 0$ and the case $c = 1$, we can handle similarly but instead using the neighborhood $[c - \delta, c + \delta]$ we use the neighborhood $[0, \delta]$ and the neighborhood $[1 - \delta, 1]$ respectively (q.e.d.).

### Từ vựng

| Tiếng Anh | Nghĩa tiếng Việt |
| :--- | :--- |
| *continuous* | liên tục (tính từ) |
| *continuity* | liên tục (danh từ) |
| *closed interval* | khoảng đóng |
| *furthermore* | hơn nữa |
| *contradiction* | mâu thuẫn |
| *handle* | xử lý |
| *instead* | thay vì |
| *neighborhood* | lân cận |

*Nguyễn Phú Hoàng Lân (Trường ĐHKHTN, ĐHQG Hà Nội)*

*(Hạn gửi bài dịch: Muộn nhất là hai tháng sau khi đăng bài.)*

---

## Bài dịch số 2

**Bài toán.** Cho $2$ số nguyên dương $d$ và $n$. Có bao nhiêu cách có thể viết $d$ dưới dạng tổng của một dãy gồm $n$ số tự nhiên?

*Chú ý.* Chúng ta dùng từ "dãy" nghĩa là thứ tự của các số hạng được tính đến.

**Lời giải.** Chúng ta sẽ dùng lập luận mang tên *ngôi sao và vách ngăn*, một lập luận đã được biết đến trong tổ hợp. Gọi mỗi một cách viết $d$ dưới dạng tổng của một dãy gồm $n$ số tự nhiên là một $n$-phân tích của $d$. Chúng ta hình dung mỗi một $n$-phân tích $d = i_1 + i_2 + \dots + i_n$ theo cách sau: Trong một hàng ngang gồm $d$ ngôi sao, ta chèn $1$ vách ngăn vào giữa hai ngôi sao thứ $i_1, i_1 + 1$; chèn $1$ vách ngăn vào giữa hai ngôi sao thứ $i_1 + i_2,\; i_1 + i_2 + 1; \dots$; và chèn $1$ vách ngăn vào giữa hai ngôi sao thứ $i_1 + \dots + i_{n-1},\; i_1 + \dots + i_{n-1} + 1$ (tổng cộng có $n - 1$ vách ngăn). Ví dụ, với $d = 3,\; n = 3$, $3$-phân tích $3 = 1 + 0 + 2$ tương ứng với `* | | * *`, $3$-phân tích $3 = 2 + 0 + 1$ tương ứng với `* * | | *`, và $3$-phân tích $3 = 0 + 0 + 3$ tương ứng với `| | * * *`. Nói một cách khác, việc xây dựng một $n$-phân tích của $d$ tương đương với việc chọn $n - 1$ vị trí trong $d + (n - 1)$ vị trí để đặt các vách ngăn. Do đó, số các $n$-phân tích của $d$ bằng $C_{d+n-1}^{n-1}$.

*Nhận xét.* Các bạn có lời giải dịch tốt: *Lê Đức Thái* (Vĩnh Phúc), *Hoàng Ngọc Dũng* (Yên Bái), *Nguyễn Hải Yến* (Hà Nội), *Nguyễn Việt Đức* (Hưng Yên), *Trần Nhân Trung* (Đà Nẵng).

*Lê Mai (Hà Nội)*
