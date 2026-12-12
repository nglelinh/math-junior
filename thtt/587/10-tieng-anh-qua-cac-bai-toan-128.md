---
layout: thtt_article
title: "Tiếng Anh qua các bài toán – Bài số 128 – Bài dịch số 126"
slug: "tieng-anh-qua-cac-bai-toan-128"
section: "Tiếng Anh qua các bài toán"
author: "Nguyễn Phú Hoàng Lan – Như Hoàng"
issue: 587
month: 5
year: 2026
magazine_pages: "43"
pages: "43"
lang: vi
permalink: /thtt/587/tieng-anh-qua-cac-bai-toan-128/
---

## Bài số 128

**PROBLEM.** *Given two sequences $$a_1, \dots, a_n$$ and $$b_1, \dots, b_n$$ which satisfy $$a_1 \ge a_2 \ge \dots \ge a_n \ge 0$$ and $$b_1 \ge 0$$, $$b_1 + b_2 \ge 0, \dots, b_1 + b_2 + \dots + b_n \ge 0$$. Show that $$a_1b_1 + \dots + a_nb_n \ge 0$$.*

**Solution:** Let $$B_1 = b_1$$, $$B_2 = b_1 + b_2, \dots, B_n = b_1 + b_2 + \dots + b_n$$. By the Abel transformation, which was introduced in the 585 issue, we get:

$$a_1b_1 + \dots + a_nb_n = (a_1 - a_2)B_1 + (a_2 - a_3)B_2 + \dots + (a_{n-1} - a_n)B_{n-1} + a_nB_n.$$

By hypotheses, every term in the right hand side is non-negative and hence so is the left hand side.

### Từ vựng / Kí hiệu

- *transformation*: phép biến đổi
- *term*: số hạng

*Nguyen Phu Hoang Lan (University of Education, VNU, Hanoi)*

## Bài dịch số 126

**BÀI TOÁN.** *Cho hai dãy số $$a_1, \dots, a_n$$ và $$b_1, \dots, b_n$$. Đặt $$B_1 = b_1$$, $$B_2 = b_1 + b_2, \dots, B_n = b_1 + b_2 + \dots + b_n$$. Chứng minh rằng:*

$$a_1b_1 + \dots + a_nb_n = (a_1 - a_2)B_1 + (a_2 - a_3)B_2 + \dots + (a_{n-1} - a_n)B_{n-1} + a_nB_n.$$

**Lời giải.** Chúng ta khai triển và nhóm lại vế phải từ phía cuối. Ví dụ:

$$(a_{n-1} - a_n)B_{n-1} + a_nB_n = a_{n-1}B_{n-1} + a_n(B_n - B_{n-1}) = a_{n-1}B_{n-1} + a_nb_n.$$

Sau đó, ta tiếp tục làm tương tự để thu được đẳng thức:

$$(a_{n-2} - a_{n-1})B_{n-2} + a_{n-1}B_{n-1} + a_nb_n = a_{n-2}B_{n-2} + a_{n-1}(B_{n-1} - B_{n-2}) + a_nb_n = a_{n-2}B_{n-2} + a_{n-1}b_{n-1} + a_nb_n.$$

Cứ tiếp tục như vậy, ta có thể biến đổi vế phải thành vế trái.

**Chú ý.** Đẳng thức trên thường được gọi là **biến đổi Abel**, đóng vai trò quan trọng trong việc chứng minh một số bất đẳng thức.

*Nhận xét.* Các bạn Lê Bạch Hải Đăng (lớp 3B, Trường Quốc tế Song ngữ cấp 2, 3 GIBS, TP. Graz, Cộng hòa Áo) và Trương Quốc Minh (11B2, THPT Tây Thạnh, TP. Hồ Chí Minh) đã có bài dịch tốt.

*Như Hoàng (Hà Nội)*
