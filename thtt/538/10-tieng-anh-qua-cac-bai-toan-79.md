---
layout: thtt_article
title: "Tiếng Anh qua các bài toán — Bài số 79 & Bài dịch số 77"
slug: "10-tieng-anh-qua-cac-bai-toan-79"
section: "Tiếng Anh qua các bài toán"
author: "Nguyễn Phú Hoàng Lan, Hồ Hải"
issue: 538
month: 4
year: 2022
magazine_pages: "43"
pages: "43"
lang: vi
permalink: /thtt/538/10-tieng-anh-qua-cac-bai-toan-79/
---

## Bài số 79

**PROBLEM.** *Find the general term of the following sequence:*
$$1,\ 7,\ 17,\ 31,\ 49,\ \dots$$

**Solution.** The gaps are $6, 10, 14, 18, \dots$ which is an arithmetic progression with the common difference $4$.

We can rewrite the gap sequence in the form $6,\ 6 + 4,\ 6 + 4 + 4,\ 6 + 4 + 4 + 4,\ \dots$

Hence we get the pattern:
$$49 = a_5 = 1 + 6 \cdot (5 - 1) + 4 \cdot \left[1 + 2 + (5 - 2)\right].$$
And the general term:
$$a_n = 1 + 6(n - 1) + 4\left[1 + 2 + \dots + (n - 2)\right]$$
$$= 1 + 6(n - 1) + 4\cdot\frac{(n - 2)(n - 2 + 1)}{2}$$
$$= 1 + 6(n - 1) + 2(n - 2)(n - 1) = 1 + (n - 1)\left[6 + 2(n - 2)\right] = 1 + 2(n - 1)(n + 1) = 2n^2 - 1.$$

### Từ vựng

- *general term*: số hạng tổng quát
- *arithmetic progression*: cấp số cộng
- *gap*: khoảng cách, khoảng trống (giữa 2 số hạng)
- *common difference*: công sai

*Translated by Nguyễn Phú Hoàng Lan (College of Science – Vietnam National University, Hanoi).*

## Bài dịch số 77

**BÀI TOÁN.** *Trên một dây chuyền sản xuất thiết bị điện tử, xác suất ngẫu nhiên của một thiết bị không đạt tiêu chuẩn là $0{,}045$. Kiểm tra ngẫu nhiên một mẫu chọn gồm $200$ thiết bị. Tìm xác suất để có hơn $190$ thiết bị đạt tiêu chuẩn.*

**Lời giải.** Gọi $X$ là số thiết bị đạt tiêu chuẩn trong mẫu chọn. Ta cần tìm $P(X > 190)$. Ta có:
$$P(X > 190) = P(X = 191) + P(X = 192) + \dots + P(X = 200)$$
$$= C_{200}^{191} \times (0{,}045)^9 \times (0{,}955)^{191} + C_{200}^{192} \times (0{,}045)^8 \times (0{,}955)^{192} + \dots + C_{200}^{199} \times (0{,}045) \times (0{,}955)^{199} + (0{,}955)^{200}.$$

*Lưu ý:* Trên thực tế, việc tính trực tiếp một tổng có nhiều số hạng như trên có thể không thuận tiện; người ta thường dùng phân bố chuẩn xấp xỉ để ước tính các tổng như vậy.

*Nhận xét:* Các bạn có bài dịch tốt, gửi sớm về Tòa soạn: Cao Thị Khánh Chi, Nguyễn Văn Lâm (Nghệ An); Trần Văn Quân (Hưng Yên); Trần Thị Thanh Thư (Thừa Thiên Huế). — *Hồ Hải (Hà Nội)*
