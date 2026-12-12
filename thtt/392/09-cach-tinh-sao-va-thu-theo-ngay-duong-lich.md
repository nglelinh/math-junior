---
layout: thtt_article
title: "Cách tính Sao và Thứ theo ngày dương lịch"
slug: "09-cach-tinh-sao-va-thu-theo-ngay-duong-lich"
section: "Toán học & Đời sống"
author: "Nguyễn Văn Thang (Hà Nội)"
issue: 392
month: "02"
year: 2010
magazine_pages: "14–15, 27"
pages: "14–15, 27"
lang: vi
permalink: /thtt/392/09-cach-tinh-sao-va-thu-theo-ngay-duong-lich/
---

Khi quan sát những vì sao, các nhà thiên văn Phương Đông thời cổ đã tìm ra 28 chòm sao (*Nhị thập bát tú*) gần như hợp thành một vòng tròn trên bầu trời, dường như đứng yên và nằm sát đường Hoàng Đạo (đường đi của Trái Đất quay quanh Mặt Trời), do đó có thể chọn những chòm sao này để xác định các tiết khí của bốn mùa trong một năm. 28 chòm sao này được chia thành bốn nhóm, mỗi nhóm gồm 7 chòm sao gần nhau.

Nhóm sao **Huyền Vũ** (Rùa Đen) ứng với phương Bắc, mùa Đông, có đường viền quanh giống hình con rùa; nhóm sao **Bạch Hổ** (Hổ Trắng) ứng với phương Tây, mùa Thu, có đường viền quanh giống hình con hổ; nhóm sao **Chu Tước** (Sẻ Đỏ) ứng với phương Nam, mùa Hạ, có đường viền quanh giống hình con chim; nhóm sao **Thanh Long** (Rồng Xanh) ứng với phương Đông, mùa Xuân, có đường viền quanh giống hình con Rồng.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/392/photos/so-do-nhi-thap-bat-tu.webp' | relative_url }}" alt="Sơ đồ Nhị thập bát tú trích Ngọc hạp Thông thư">
  <figcaption>Sơ đồ Nhị thập bát tú (Trích Ngọc hạp Thông thư).</figcaption>
</figure>

Mỗi chòm sao được minh họa bằng một vị tiên và về sau còn gắn với biểu tượng một loại cầm thú đồng thời phân ra thành 15 sao tốt (Cát tinh) và 13 sao xấu (Hung tinh). Khi sắp xếp tên các chòm sao trong *Nhị thập bát tú* với các số thứ tự (gọi là mã số $m_d$ với $1 \le m_d \le 28$) và với các ngày (theo thời gian), với các Thứ trong tuần lễ như ở Bảng 1, ta có *Phép ghi Lịch theo Nhị thập bát tú*.

Cứ sau 28 ngày thì Ngày Sao (ngày mang tên Sao) được lặp lại, chẳng hạn các ngày dương lịch sau có Ngày Sao như nhau: 1/3, 29/3, 26/4, 24/5, 21/6, 19/7, 16/8, 13/9, 11/10, 8/11, 6/12, 3/1, 31/1, 28/2. Từ đó có thể tìm được các Ngày Sao còn lại trong một năm.

28 chòm sao tương ứng với 28 ngày, tức là 4 tuần lễ. Năm dương lịch tương ứng với 13 chu kì của Nhị thập bát tú ($28 \times 13 = 364$) và còn dư 1 ngày nếu năm không nhuận, hoặc dư 2 ngày nếu là năm nhuận. Như vậy nếu biết Ngày Sao mã số $m_d$ của một ngày dương lịch (lấy làm mốc, chẳng hạn ngày 1/3) của năm trước thì ngày đó (1/3) năm sau là Ngày Sao có mã số $m_d + 1$ nếu năm không nhuận, hoặc là $m_d + 2$ nếu là năm nhuận.

### Bảng 1. Mã số $m_d$ của Ngày Sao và Thứ trong tuần lễ

| Thanh Long | Huyền Vũ | Bạch Hổ | Chu Tước | Thứ |
| :--- | :--- | :--- | :--- | :--- |
| 1. Giác (Giao Long) | 8. Đẩu (Giai) | 15. Khuê (Sói) | 22. Tỉnh (Tuần lộc) | Năm |
| 2. Cang (Rồng) | 9. Ngưu (Trâu) | 16. Lâu (Chó) | 23. Quỷ (Dê) | Sáu |
| 3. Đê (Chồn) | 10. Nữ (Dơi) | 17. Vị (Trĩ) | 24. Liễu (Hoẵng) | Bảy |
| 4. Phòng (Thỏ) | 11. Hư (Chuột) | 18. Mão (Gà) | 25. Tinh (Ngựa) | Chủ nhật |
| 5. Tâm (Cáo) | 12. Nguy (Yến) | 19. Tất (Quạ) | 26. Trương (Hươu) | Hai |
| 6. Vĩ (Hổ) | 13. Thất (Lợn) | 20. Chủy (Khỉ) | 27. Dực (Rắn) | Ba |
| 7. Cơ (Báo) | 14. Bích (Lợn rừng) | 21. Sâm (Vượn) | 28. Chẩn (Giun) | Tư |

### Bảng 2. Mã số $h_t$ ứng với Tháng $t$

| Tháng $t$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Năm thường ($h_t$) | 0 | 3 | 3 | 6 | 8 | 11 | 13 | 16 | 19 | 21 | 24 | 26 |
| Năm nhuận | 0 | 3 | $h_t + 1$ | $h_t + 1$ | $h_t + 1$ | $h_t + 1$ | $h_t + 1$ | $h_t + 1$ | $h_t + 1$ | $h_t + 1$ | $h_t + 1$ | $h_t + 1$ |

### Bảng 3. Mã số $S_n$ ứng với năm có hai số cuối là $n$ trong sáu thế kỉ (1900 – 2499)

| Năm trong thế kỉ $n$ | 1900–1999 | 2000–2099 | 2100–2199 | 2200–2299 | 2300–2399 | 2400–2499 |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| 00 (nhuận), 22, 67, 89 | — | 16 | — | — | — | 9 |
| 00 (thường), 23, 45, 68, 90 | 4 | 17 | 1 | 13 | 25 | 10 |
| 01, 24, 46, 91 | 5 | 18 | 2 | 14 | 26 | 11 |
| 02, 47, 69, 92 | 6 | 19 | 3 | 15 | 27 | 12 |
| 03, 25, 48, 70 | 7 | 20 | 4 | 16 | 28 | 13 |
| 04, 26, 71, 93 | 8 | 21 | 5 | 17 | 1 | 14 |
| 27, 49, 72, 94 | 9 | 22 | 6 | 18 | 2 | 15 |
| 05, 28, 50, 95 | 10 | 23 | 7 | 19 | 3 | 16 |
| 06, 51, 73, 96 | 11 | 24 | 8 | 20 | 4 | 17 |
| 07, 29, 52, 74 | 12 | 25 | 9 | 21 | 5 | 18 |
| 08, 30, 75, 97 | 13 | 26 | 10 | 22 | 6 | 19 |
| 31, 53, 76, 98 | 14 | 27 | 11 | 23 | 7 | 20 |
| 09, 32, 54, 99 | 15 | 28 | 12 | 24 | 8 | 21 |
| 10, 55, 77 | 16 | 1 | 13 | 25 | 9 | 22 |
| 11, 33, 56, 78 | 17 | 2 | 14 | 26 | 10 | 23 |
| 12, 34, 79 | 18 | 3 | 15 | 27 | 11 | 24 |
| 35, 57, 80 | 19 | 4 | 16 | 28 | 12 | 25 |
| 13, 36, 58 | 20 | 5 | 17 | 1 | 13 | 26 |
| 14, 59, 81 | 21 | 6 | 18 | 2 | 14 | 27 |
| 15, 37, 60, 82 | 22 | 7 | 19 | 3 | 15 | 28 |
| 16, 38, 83 | 23 | 8 | 20 | 4 | 16 | 1 |
| 39, 61, 84 | 24 | 9 | 21 | 5 | 17 | 2 |
| 17, 40, 62 | 25 | 10 | 22 | 6 | 18 | 3 |
| 18, 63, 85 | 26 | 11 | 23 | 7 | 19 | 4 |
| 19, 41, 64, 86 | 27 | 12 | 24 | 8 | 20 | 5 |
| 20, 42, 87 | 28 | 13 | 25 | 9 | 21 | 6 |
| 43, 65, 88 | 1 | 14 | 26 | 10 | 22 | 7 |
| 21, 44, 66 | 2 | 15 | 27 | 11 | 23 | 8 |
| 22, 67, 89 | 3 | 16 | 28 | 12 | 24 | 9 |

*(Ghi chú: $n = 00$ ở dòng đầu ứng với các năm nhuận 2000, 2400; $n = 00$ ở dòng hai ứng với các năm không nhuận 1900, 2100, 2200, 2300.)*

### Công thức tính nhanh

Kí hiệu $d$ là số của ngày dương lịch ($1 \le d \le 31$); $t$ là số của tháng ($1 \le t \le 12$); $h_t$ là mã số của tháng $t$ trong Bảng 2; $n$ là hai số cuối của năm ($00 \le n \le 99$); $S_n$ là mã số của năm trong Bảng 3; $S_{t/n}$ là mã số ứng với tháng $t$ của năm có hai số cuối là $n$:

$$S_{t/n} = \begin{cases} S_n + h_t & \text{với năm không nhuận, hoặc năm nhuận mà } 1 \le t \le 2, \\ S_n + h_t + 1 & \text{với năm nhuận mà } 3 \le t \le 12. \end{cases}$$

$$m_d = S_{t/n} + d - 28k,$$

trong đó $k \in \{0, 1, 2, 3\}$ sao cho $1 \le m_d \le 28$ (nói cách khác $m_d$ là số dư khác $0$ khi chia $S_{t/n} + d$ cho $28$, còn $m_d = 28$ khi số dư đó bằng $0$).

### Các thí dụ

**Thí dụ 1.** *Ngày 26/02/2010 là ngày Thứ mấy và ứng với Sao gì?*

*Lời giải.* Bước 1: Tìm $S_{10}$ ở giao của cột (2000–2099) và dòng $n = 10$ trong Bảng 3 được $S_{10} = 1$. Bước 2: Tìm $h_2 = 3$ ở Bảng 2, do đó $S_{2/10} = S_{10} + h_2 = 1 + 3 = 4$. Bước 3: Tính $m_{26} = S_{2/10} + 26 - 28k = 4 + 26 - 28 = 2$. Tìm mã số $m_{26} = 2$ ở Bảng 1 ta thấy ngày 26/02/2010 là ngày **thứ Sáu** và ứng với **Sao Cang**.

**Thí dụ 2.** *Ngày Sao Khuê trong tháng 2/2010 là ngày mấy dương lịch?*

*Lời giải.* Sao Khuê có $m_d = 15$. Theo kết quả trên có $15 = S_{2/10} + d - 28k$, hay $15 = 4 + d - 28k$, hay $d = 11 + 28k$. Vì $1 \le d \le 31$ nên $d = 11$. Vậy Sao Khuê ứng với ngày **11/2/2010**.
