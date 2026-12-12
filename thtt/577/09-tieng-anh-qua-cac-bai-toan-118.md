---
layout: thtt_article
title: "Tiếng Anh qua các bài toán – Bài số 118 – Bài dịch số 116"
slug: "tieng-anh-qua-cac-bai-toan-118"
section: "Tiếng Anh qua các bài toán"
author: "Nguyễn Phú Hoàng Lan – Như Hoàng"
issue: 577
month: 7
year: 2025
magazine_pages: "43"
pages: "43"
lang: vi
permalink: /thtt/577/tieng-anh-qua-cac-bai-toan-118/
---

## Bài số 118

*Nguyễn Phú Hoàng Lan (University of Education, VNU, Hanoi)*

**Problem.** Find all real numbers $$x$$ for which

$$10^x + 11^x + 12^x = 13^x + 14^x.$$

**Solution.** It is easy to check that $$x = 2$$ is a solution. We claim that it is the only one. In fact, dividing by $$13^x$$ on both sides gives

$$\left(\frac{10}{13}\right)^x + \left(\frac{11}{13}\right)^x + \left(\frac{12}{13}\right)^x = 1 + \left(\frac{14}{13}\right)^x.$$

The left hand side is a decreasing function of $$x$$ and the right hand side is an increasing function of $$x$$. Therefore their graphs can have at most one point of intersection.

**Comment:** More generally, $$a^2 + (a+1)^2 + \dots + (a+k)^2 = (a+k+1)^2 + (a+k+2)^2 + \dots + (a+2k)^2$$ for $$a = k(2k+1)$$, $$k \in \mathbb{N}$$.

**Remark:** Selected from *101 Problems in Algebra from the Training of the USA IMO Team* — T. Andreescu, Z. Feng.

### Từ vựng

- *solution*: lời giải, nghiệm
- *real number*: số thực
- *function*: hàm số
- *graph*: đồ thị
- *point*: điểm

## Bài dịch số 116

*Như Hoàng (Hà Nội)*

**Bài toán.** Lập công thức truy hồi để tính số các số có $$n$$ chữ số, được tạo thành từ các chữ số $$1, 2$$ và $$3$$, không có hai chữ số $$1$$ đứng cạnh nhau.

**Lời giải.** Ký hiệu $$x_n$$ là số các số cần tìm. Rõ ràng $$x_1 = 3$$ và $$x_2 = 3^2 - 1 = 8$$. Với $$n \ge 3$$, chia tập các số thỏa mãn thành hai tập con rời nhau: tập $$A$$ gồm các số có chữ số đầu tiên là $$1$$ và chữ số thứ hai là $$2$$ hoặc $$3$$; tập $$B$$ gồm các số có chữ số đầu tiên là $$2$$ hoặc $$3$$. Dễ thấy $$\lvert A \rvert = 2x_{n-2}$$ và $$\lvert B \rvert = 2x_{n-1}$$, suy ra công thức truy hồi

$$x_n = 2x_{n-1} + 2x_{n-2} \quad (n \ge 3), \qquad x_1 = 3,\; x_2 = 8.$$

*(Lưu ý: Bài toán xây dựng từ Mathematical Olympiad Series, tập 4. Bạn Nguyễn Hùng Cường, Bình Định có bài dịch tốt).*
