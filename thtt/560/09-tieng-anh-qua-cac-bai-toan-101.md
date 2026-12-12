---
layout: thtt_article
title: "Tiếng Anh qua các bài toán — Bài số 101 & Bài dịch số 99"
slug: "09-tieng-anh-qua-cac-bai-toan-101"
section: "Tiếng Anh qua các bài toán"
author: "TS. Nguyễn Phú Hoàng Lan & Hồ Hải"
issue: 560
month: 2
year: 2024
magazine_pages: "43"
pages: "43"
lang: vi
permalink: /thtt/560/09-tieng-anh-qua-cac-bai-toan-101/
---

## Bài số 101

**PROBLEM:** *Prove that in any set of $27$ different odd numbers, all less than $100$, there is a pair of numbers whose sum is $102$.*

**Solution.** We list the odd numbers which are less than $100$ in the following pattern:

$$1;\; (3, 99);\; (5, 97);\; \dots;\; (n, 102 - n);\; \dots;\; (49, 53);\; 51,$$

where $n$ is an odd number and $n < 100$.

There are two numbers $1; 51$; and $24$ pairs.

By pigeonhole principle, if we choose $27$ odd numbers which is less than $100$, there must be two numbers of the form $n$ and $102 - n$; and hence we are done.

**Remark:** The exercise is selected from the book *"A first step to Mathematical Olympiad Problems"* – Derek Holton.

### Từ vựng

| Tiếng Anh | Nghĩa tiếng Việt |
| --- | --- |
| *pigeonhole* | lồng chim, hòm thư |
| *principle* | nguyên lý |

*Nguyen Phu Hoang Lan (University of Education, VNU, Hanoi)*

## Bài dịch số 99

**BÀI TOÁN.** *Biểu đồ hộp và ria ở bên dưới mô tả thông tin về cỡ các đôi giày của những người trong một cộng đồng. Xác định tứ phân vị thứ nhất và tứ phân vị thứ ba, đồng thời xác định những phần tử ngoại biên theo tiêu chuẩn $1{,}5\,\mathrm{IQR}$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/560/figures/fig-09-1.svg' | relative_url }}" alt="Biểu đồ hộp và ria (Shoes sizes)">
  <figcaption>Biểu đồ hộp và ria (Shoes sizes)</figcaption>
</figure>

**Lời giải.** Từ biểu đồ hộp và ria ta có:

- Tứ phân vị thứ nhất $Q_1 = 4$;
- Tứ phân vị thứ ba $Q_3 = 10$;
- Khi đó $1{,}5\,\mathrm{IQR} = 1{,}5(Q_3 - Q_1) = 9$.

Các đôi giày có cỡ nhỏ hơn $Q_1 - 1{,}5\,\mathrm{IQR}$ hoặc lớn hơn $Q_3 + 1{,}5\,\mathrm{IQR}$ được xem là những phần tử ngoại biên. Trong trường hợp này những đôi giày có cỡ lớn hơn $19$ là những phần tử ngoại biên.

*Nhận xét.* Hai bạn Nguyễn Quốc Hoàng Anh (9A, THCS Lý Nhật Quang, Đô Lương, Nghệ An) và Nguyễn Hùng Cường (xã Nhơn Mỹ, TX. An Nhơn, Bình Định) có bài dịch tốt, gửi bài về Tòa soạn sớm. Xin hoan nghênh hai bạn.

*Hồ Hải (Hà Nội)*
