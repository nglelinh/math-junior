---
layout: thtt_article
title: "Tiếng Anh qua các bài toán — Bài số 41 & Bài dịch số 38"
slug: "11-tieng-anh-qua-cac-bai-toan-41"
section: "Tiếng Anh qua các bài toán"
author: "Nguyễn Phú Hoàng Lan & Hồ Hải"
issue: 500
month: 2
year: 2019
magazine_pages: "43"
lang: vi
permalink: /thtt/500/11-tieng-anh-qua-cac-bai-toan-41/
---

## Bài số 41

**Problem.** *There are $9$ cards: one card with number $1$, one card with number $2$, ..., one card with number $9$. Choose randomly two cards, one by one and without replacement, and then compute the sum of two numbers on them. Compute the probability that the sum is a $1$-digit number.*

**Solution.** Consider the following table:

| | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ | $7$ | $8$ | $9$ |
|---|---|---|---|---|---|---|---|---|---|
| **$1$** | $\times$ | $3$ | $4$ | $5$ | $6$ | $7$ | $8$ | $9$ | |
| **$2$** | $3$ | $\times$ | $5$ | $6$ | $7$ | $8$ | $9$ | | |
| **$3$** | $4$ | $5$ | $\times$ | $7$ | $8$ | $9$ | | | |
| **$4$** | $5$ | $6$ | $7$ | $\times$ | $9$ | | | | |
| **$5$** | $6$ | $7$ | $8$ | $9$ | | | | | |
| **$6$** | $7$ | $8$ | $9$ | | | | | | |
| **$7$** | $8$ | $9$ | | | | | | | |
| **$8$** | $9$ | | | | | | | | |
| **$9$** | | | | | | | | | |

Notice that there are $9 \times 8 = 72$ ways to choose $2$ cards. And from the table we see that the required probability is equal to $\frac{32}{72} = \frac{4}{9}$.

### Từ vựng

| Từ tiếng Anh | Nghĩa tiếng Việt |
|---|---|
| *Card* | thẻ |
| *Table* | bảng (số) |
| *$1$-digit number* | số có một chữ số |
| *Replacement* | đặt trở lại |

*Translated by **NGUYEN PHU HOANG LAN** (College of Science – Vietnam National University, Hanoi)*

---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/500/photos/sec-bai-dich-38.webp' | relative_url }}" alt="Bài dịch số 38">
</figure>

## Bài dịch số 38

**Bài toán.** *Tìm giá trị trung bình, số xuất hiện nhiều lần, trung vị và độ lệch chuẩn của: $5, 2, 5, 1, 2, 1, 1, 1, 5, 3, 2, 3, 4, 5, 5$. Từ đó, không cần phải suy nghĩ nhiều hãy viết giá trị trung bình, số xuất hiện nhiều lần, trung vị và độ lệch chuẩn của: $15, 12, 15, 11, 12, 11, 11, 11, 15, 13, 12, 13, 14, 15, 15$.*

**Lời giải.** Ta sắp xếp lại thứ tự của dãy dữ liệu thứ nhất:
$$1, 1, 1, 1, 2, 2, 2, 3, 3, 4, 5, 5, 5, 5, 5.$$

Khi đó *trung vị* của dãy dữ liệu này là $3$. *Giá trị trung bình* $\bar{x} = 3$. *Số xuất hiện nhiều lần* là $5$. Áp dụng công thức tính độ lệch chuẩn ta có $sd(x) \approx 1{,}63$.

Dãy dữ liệu thứ hai nhận được từ dữ liệu thứ nhất bằng cách cộng thêm $10$ vào mỗi số hạng. Vì vậy, rõ ràng không cần tính toán nhiều ta thấy *trung vị* của dữ liệu thứ hai là $13$, *giá trị trung bình* $\bar{x} = 13$, *số xuất hiện nhiều lần* là $15$. Và không khó để nhận thấy rằng hai tập hợp dữ liệu nói trên có độ lệch chuẩn như nhau (tại sao?). $\square$

**Lưu ý.** Độ lệch chuẩn của dữ liệu được tính bởi công thức
$$sd(x) = \sqrt{\frac{(x_1 - \bar{x})^2 + (x_2 - \bar{x})^2 + \dots + (x_n - \bar{x})^2}{n}}$$
trong đó $\bar{x}$ là giá trị trung bình của dãy dữ liệu đã cho, đó là số cho biết độ lệch chuẩn của dãy dữ liệu so với giá trị trung bình của chúng.

**Nhận xét.** Các bạn *Lê Ngô Nhật Huy*, 12A1, THPT Lạc Long Quân, TP. Bến Tre, **Bến Tre**; *Nguyễn Phúc Thịnh*, 10CT1, THPT chuyên Lê Hồng Phong, **TP. Hồ Chí Minh** có bài dịch đúng gửi về Tòa soạn.

*HỒ HẢI (Hà Nội)*
