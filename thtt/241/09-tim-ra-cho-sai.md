---
layout: thtt_article
title: "Tìm ra ... chỗ sai"
slug: "09-tim-ra-cho-sai"
section: "Tìm hiểu sâu thêm toán học phổ thông"
author: "Lê Thống Nhất"
issue: 241
month: "07"
year: 1997
magazine_pages: "Bìa 4"
pages: "Bìa 4"
lang: vi
permalink: /thtt/241/09-tim-ra-cho-sai/
---

Trước hết, xin nhắc lại bài toán (xem thêm số 237):

*"Cho phương trình bậc hai $x^2 - (2k + 1)x + k^2 + 2 = 0$ ($k \in \mathbb{R}$). Hãy xác định $k$ để $x_1^2 + x_2^2$ nhỏ nhất ($x_1, x_2$ là các nghiệm của phương trình)."*

Lời giải (trong số 237) cho kết quả là $A = x_1^2 + x_2^2$ đạt giá trị nhỏ nhất là $-5$ khi $k = -1$.

Không cần xem lời giải cũng thấy là kết quả sai vì $A = x_1^2 + x_2^2$ không thể nhận giá trị âm!

Nguyên nhân sai là lời giải thiếu điều kiện để phương trình có nghiệm. Tham số $k$ phải thỏa mãn:
$$\Delta \ge 0 \Leftrightarrow (2k + 1)^2 - 4(k^2 + 2) \ge 0 \Leftrightarrow 4k - 7 \ge 0 \Leftrightarrow k \ge \frac{7}{4}.$$
*(Chú thích: bản in gốc in nhầm $k \ge \frac{7}{2}$ ở dòng này, nhưng bảng biến thiên và kết luận ngay dưới đều dùng đúng $k \ge \frac{7}{4}$.)*

Xét $A = 2k^2 + 4k - 3$ với $k \ge \dfrac{7}{4}$. Lập bảng biến thiên của $A$:

| $k$ | $-\infty$ | | $-1$ | | $\frac{7}{4}$ | | $+\infty$ |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| $A$ | $+\infty$ | $\searrow$ | $-5$ | $\nearrow$ | $\dfrac{81}{8}$ | $\nearrow$ | $+\infty$ |

Từ đó, có kết quả đúng là $A$ đạt giá trị nhỏ nhất bằng $\dfrac{81}{8}$ khi và chỉ khi $k = \dfrac{7}{4}$.

**Nhận xét.** Nhiều bạn chỉ nêu ra chỗ sai mà không góp phần sửa chữa lời giải. Có bạn giải nhưng vẫn tiếp tục sai. Các bạn Đào Phan Thoại, 8T, trường Năng khiếu Triệu Sơn, Thanh Hóa và Phạm Lê Minh, 9 Lý, trường Năng khiếu Bắc Giang có nhận xét tốt và giải chính xác.
