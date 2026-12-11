---
layout: thtt_article
title: "Tiếng Anh qua các bài toán — Bài số 12 & Bài dịch số 9"
slug: "12-tieng-anh-qua-cac-bai-toan-12"
section: "Tiếng Anh qua các bài toán"
author: "Nguyễn Phú Hoàng Lân & Hồ Hải"
issue: 471
month: 9
year: 2016
magazine_pages: "38"
lang: vi
permalink: /thtt/471/12-tieng-anh-qua-cac-bai-toan-12/
---

## Bài số 12

**Problem.** *Given a closed curve with equation $(x + 2y)^2 + 3(x - y)^2 = 27$. Find the tangent lines to the curve at the $y$-intercepts of it.*

**Solution.** First we find the $y$-intercepts of the curve. When $x = 0$, we get $4y^2 + 3y^2 = 27$. Thus two $y$-intercepts are $\left(0; 3\sqrt{\frac{3}{7}}\right)$ and $\left(0; -3\sqrt{\frac{3}{7}}\right)$.

Now, we need to find the gradient of the lines. In this case it is not easy to express $y$ as a function of $x$ explicitly, but we can use the technique which is called implicit differentiation.

Differentiating both sides of the given equation with respect to $x$, we get:
$$2(x + 2y)(1 + 2y') + 6(x - y)(1 - y') = 0$$
(notice that we used the chain rule). Thus $y' = \dfrac{4x - y}{x - 7y}$. Therefore the values of $y'$ at the points $\left(0; 3\sqrt{\frac{3}{7}}\right)$ and $\left(0; -3\sqrt{\frac{3}{7}}\right)$ both equal to $\dfrac{1}{7}$.

So the tangent lines are
$$y = \frac{1}{7}x + 3\sqrt{\frac{3}{7}} \quad \text{and} \quad y = \frac{1}{7}x - 3\sqrt{\frac{3}{7}}.$$

### Từ vựng

| Từ tiếng Anh | Nghĩa tiếng Việt |
|---|---|
| *closed curve* | đường cong đóng |
| *tangent line* | đường tiếp tuyến |
| *$y$-intercept* | giao điểm với trục tung (của một đường cong) |
| *gradient of a line* | hệ số góc của một đường thẳng |
| *explicitly* | một cách tường minh |
| *implicit differentiation* | quá trình lấy đạo hàm hàm ẩn |
| *differentiating both sides* | đạo hàm hai vế (của một phương trình) |
| *the chain rule* | quy tắc đạo hàm hàm hợp |

*NGUYỄN PHÚ HOÀNG LÂN (Trường ĐHKHTN, ĐHQG Hà Nội)*

---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/471/photos/sec-bai-dich-9.webp' | relative_url }}" alt="Bài dịch số 9">
</figure>

## Bài dịch số 9

**Bài toán.** *Tìm tất cả các đa thức $P(x)$ thỏa mãn $P(0) = 0$ và $P(x^2 + 1) = P(x)^2 + 1$.*

**Lời giải.** Xét dãy số sau: $a_0 = 0$, và $a_{i+1} = a_i^2 + 1$ với $i > 0$. Chúng ta sẽ chứng minh rằng $P(a_i) = a_i$ với mọi $i$. Từ đó có thể kết luận $P(x) = x$ vì chúng bằng nhau tại vô hạn điểm.

Từ giả thiết có $P(a_0) = a_0$, giả sử $P(a_i) = a_i$. Khi đó:
$$P(a_{i+1}) = P(a_i^2 + 1) = P(a_i)^2 + 1 = a_i^2 + 1 = a_{i+1}.$$

Do đó, theo nguyên lý quy nạp ta có $P(a_i) = a_i$ với mọi $i$. Vậy $P(x) = x$.

**Nhận xét.** Các bạn sau có bài dịch tốt, gửi bài sớm đến Tòa soạn:
- **Vĩnh Phúc:** *Lê Đức Thái*, 8A2, THCS Yên Lạc, Yên Lạc.
- **Hưng Yên:** *Hoàng Văn Thái*, 10A3, THPT Dương Quảng Hàm, Văn Giang.
- **Nghệ An:** *Tăng Văn Minh Hùng*, 9A, THCS Lý Nhật Quang, Đô Lương; *Dương Văn Minh*, 9A, THCS Đặng Thai Mai, TP. Vinh.
- **Bình Định:** *Lê Phạm Thủy Tiên*, 10 Toán, THPT chuyên Lê Quý Đôn, TP. Quy Nhơn.
- **Vĩnh Long:** *Lê Minh Quân*, 11T1, THPT chuyên Nguyễn Bỉnh Khiêm, TP. Vĩnh Long.

*HỒ HẢI (Hà Nội)*
