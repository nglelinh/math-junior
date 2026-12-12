---
layout: thtt_article
title: "Phương pháp tìm ngày Can Chi tương ứng với ngày Dương lịch trong mười thế kỉ"
slug: "11-phuong-phap-tim-ngay-can-chi-tuong-ung-voi-ngay-duong-lich-trong-muoi-the-ki"
section: "Toán học và đời sống"
author: "Nguyễn Văn Thang (Hà Nội)"
issue: 427
month: "01"
year: 2013
magazine_pages: "28–30"
pages: "28–30"
lang: vi
permalink: /thtt/427/11-phuong-phap-tim-ngay-can-chi-tuong-ung-voi-ngay-duong-lich-trong-muoi-the-ki/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/427/photos/header-toan-hoc-doi-song.webp' | relative_url }}" alt="Toán học và đời sống">
</figure>

Hệ Can Chi là hệ đếm định vị thời gian truyền thống ở Á Đông, ghép 10 Can với 12 Chi thành chu kì 60 tên Can Chi (Bảng I). Mỗi tên Can Chi ứng với một mã số $C$ ($1 \le C \le 60$): Giáp Tý ứng với $C = 1$, Quý Hợi ứng với $C = 60$; khi giá trị vượt quá $60$ ta trừ đi $60$ để đưa về $1 \le C \le 60$.

Sử dụng ba bảng dưới đây cùng các phép cộng trừ đơn giản, ta có thể tìm ngày Can Chi tương ứng với mọi ngày Dương lịch (Lịch Gregorius) trong mười thế kỉ, từ năm $1600$ đến năm $2599$. Mỗi năm $n$ có mã số $Y_n$ (Bảng II — chính là mã số Can Chi ngày cuối cùng $31/12$ của năm $n - 1$) và mỗi tháng $t$ ($1 \le t \le 12$) có mã số $M_t$ (Bảng III — mã số ngày cuối cùng của tháng liền trước).

## Bảng I. Mã số Can Chi $C$

| Can \ Chi | I Tý | II Sửu | III Dần | IV Mão | V Thìn | VI Tỵ | VII Ngọ | VIII Mùi | IX Thân | X Dậu | XI Tuất | XII Hợi |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **1. Giáp** | 1 | | 51 | | 41 | | 31 | | 21 | | 11 | |
| **2. Ất** | | 2 | | 52 | | 42 | | 32 | | 22 | | 12 |
| **3. Bính** | 13 | | 3 | | 53 | | 43 | | 33 | | 23 | |
| **4. Đinh** | | 14 | | 4 | | 54 | | 44 | | 34 | | 24 |
| **5. Mậu** | 25 | | 15 | | 5 | | 55 | | 45 | | 35 | |
| **6. Kỷ** | | 26 | | 16 | | 6 | | 56 | | 46 | | 36 |
| **7. Canh** | 37 | | 27 | | 17 | | 7 | | 57 | | 47 | |
| **8. Tân** | | 38 | | 28 | | 18 | | 8 | | 58 | | 48 |
| **9. Nhâm** | 49 | | 39 | | 29 | | 19 | | 9 | | 59 | |
| **10. Quý** | | 50 | | 40 | | 30 | | 20 | | 10 | | 60 |

## Bảng II. Mã số $Y_n$ của năm $n$

| Hai chữ số cuối năm $n$ | 1600–1699 | 1700–1799 | 1800–1899 | 1900–1999 | 2000–2099 | 2100–2199 | 2200–2299 | 2300–2399 | 2400–2499 | 2500–2599 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **00 (Nhuận)** | 57 | | | | 54 | | | | 51 | |
| **00 (Thường)** | | 42 | 26 | 10 | | 39 | 23 | 7 | | 36 |
| **01 / 81** | 3 | 47 | 31 | 15 | 60 | 44 | 28 | 12 | 57 | 41 |
| **05 / 85** | 24 | 8 | 52 | 36 | 21 | 5 | 49 | 33 | 18 | 2 |
| **09 / 89** | 45 | 29 | 13 | 57 | 42 | 26 | 10 | 54 | 39 | 23 |
| **13 / 93** | 6 | 50 | 34 | 18 | 3 | 47 | 31 | 15 | 60 | 44 |
| **17 / 97** | 27 | 11 | 55 | 39 | 24 | 8 | 52 | 36 | 21 | 5 |
| **21** | 48 | 32 | 16 | 60 | 45 | 29 | 13 | 57 | 42 | 26 |
| **25** | 9 | 53 | 37 | 21 | 6 | 50 | 34 | 18 | 3 | 47 |
| **29** | 30 | 14 | 58 | 42 | 27 | 11 | 55 | 39 | 24 | 8 |
| **33** | 51 | 35 | 19 | 3 | 48 | 32 | 16 | 60 | 45 | 29 |
| **37** | 12 | 56 | 40 | 24 | 9 | 53 | 37 | 21 | 6 | 50 |
| **41** | 33 | 17 | 1 | 45 | 30 | 14 | 58 | 42 | 27 | 11 |
| **45** | 54 | 38 | 22 | 6 | 51 | 35 | 19 | 3 | 48 | 32 |
| **49** | 15 | 59 | 43 | 27 | 12 | 56 | 40 | 24 | 9 | 53 |
| **53** | 36 | 20 | 4 | 48 | 33 | 17 | 1 | 45 | 30 | 14 |
| **57** | 57 | 41 | 25 | 9 | 54 | 38 | 22 | 6 | 51 | 35 |
| **61** | 18 | 2 | 46 | 30 | 15 | 59 | 43 | 27 | 12 | 56 |
| **65** | 39 | 23 | 7 | 51 | 36 | 20 | 4 | 48 | 33 | 17 |
| **69** | 60 | 44 | 28 | 12 | 57 | 41 | 25 | 9 | 54 | 38 |
| **73** | 21 | 5 | 49 | 33 | 18 | 2 | 46 | 30 | 15 | 59 |
| **77** | 42 | 26 | 10 | 54 | 39 | 23 | 7 | 51 | 36 | 20 |

Theo Lịch Gregorius, năm chia hết cho $4$ là năm nhuận, trừ năm chia hết cho $100$ mà không chia hết cho $400$ (nên $1600, 2000, 2400$ là năm nhuận; $1700, 1800, 1900, 2100, 2200, 2300, 2500$ không nhuận). Nếu các năm $n, n + 1, n + 2$ không nhuận và $n + 3$ là năm nhuận thì:

$$Y_{n+1} = Y_n + 5, \qquad Y_{n+2} = Y_n + 10, \qquad Y_{n+3} = Y_n + 15, \qquad Y_{n+4} = Y_n + 21$$

(trừ $60$ nếu kết quả lớn hơn $60$).

## Bảng III. Mã số $M_t$ của tháng $t$

| Tháng | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **$M_t$ năm thường** | 0 | 31 | $-1$ | 30 | 0 | 31 | 1 | 32 | 3 | 33 | 4 | 34 |
| **$M_t$ năm nhuận** | 0 | 31 | 0 | 31 | 1 | 32 | 2 | 33 | 4 | 34 | 5 | 35 |

## Công thức tính

Mã số Can Chi $C$ của ngày $d$ tháng $t$ năm $n$ Dương lịch được tính bởi

$$C = Y_n + M_t + d - 60k,$$

với $k \in \{0, 1, 2\}$ được chọn sao cho $1 \le C \le 60$.

**Thí dụ.** Xác định tên Can Chi của ngày $20/11/2012$.

*Giải đáp.* Ta có $d = 20$, $t = 11$, $n = 2012$ (năm nhuận). Tra Bảng II có $Y_{2009} = 42 \Rightarrow Y_{2012} = 42 + 15 = 57$. Tra Bảng III (hàng năm nhuận) có $M_{11} = 5$. Tính $C = 57 + 5 + 20 - 60 = 22$. Tra Bảng I, mã số $22$ ứng với **Ất Dậu**. Vậy ngày $20/11/2012$ là ngày Ất Dậu.
