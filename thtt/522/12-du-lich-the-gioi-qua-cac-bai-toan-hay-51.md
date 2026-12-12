---
layout: thtt_article
title: "Du lịch thế giới qua các bài toán hay — Bài toán 51, Bài toán 53 & Giải đáp Đố vui T12.2019"
slug: "12-du-lich-the-gioi-qua-cac-bai-toan-hay-51"
section: "Du lịch thế giới qua các bài toán hay"
author: "Như Hoàng, Khánh Hữu & Nguyễn Việt Hải"
issue: 522
month: 12
year: 2020
magazine_pages: "46"
pages: "46"
lang: vi
permalink: /thtt/522/12-du-lich-the-gioi-qua-cac-bai-toan-hay-51/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/522/photos/sec-dltg.webp' | relative_url }}" alt="Chuyên mục Du lịch thế giới qua các bài toán hay">
</figure>

### Bài toán 51 (2002 Romanian Team Selection Test for JBMO)

*Bốn chữ số cuối của một số chính phương bằng nhau. Chứng minh tất cả các chữ số đó bằng $0$.*

**Lời giải.** Ký hiệu $k^2$ là số chính phương và $a$ là chữ số xuất hiện trong 4 chữ số cuối của nó. Dễ thấy $a$ là một trong các chữ số: $0, 1, 4, 5, 6, 9$.

Ta có: $k^2 \equiv a \cdot 1111 \pmod{16} \quad (1)$.

1) Nếu $a = 0$ thì ta có ngay điều cần chứng minh.
2) Giả sử rằng $a \in \{1, 5, 9\}$. Do $k^2 \equiv 0 \pmod{8}$, $k^2 \equiv 1 \pmod{8}$, $k^2 \equiv 4 \pmod{8}$ và $1111 \equiv 7 \pmod{8}$ nên ta có: $1 \cdot 1111 \equiv 7 \pmod{8}$, $5 \cdot 1111 \equiv 3 \pmod{8}$, $9 \cdot 1111 \equiv 7 \pmod{8}$. Vậy (1) không đúng.
3) Giả sử $a \in \{4, 6\}$. Do $1111 \equiv 7 \pmod{16}$ nên $4 \cdot 1111 \equiv 12 \pmod{16}$ và $6 \cdot 1111 \equiv 10 \pmod{16}$. Như vậy trong trường hợp này (1) cũng không đúng.

*Kết luận:* Từ các trường hợp trên ta có điều phải chứng minh.

*Nhận xét.* Các bạn tham gia đều có cách giải đúng cho bài này với những đánh giá khác nhau (tuyên dương 4 bạn ở Bà Rịa – Vũng Tàu, Thừa Thiên Huế, Hà Nội, Bình Định).  
**NHƯ HOÀNG (Hà Nội)**

---

### Bài tập đề nghị

Sau đây là bài tập đề nghị. Bạn đọc hãy gửi lời giải về Tòa soạn trước ngày 30.1.2021.

**BÀI TOÁN 53.** *Tam giác nguyên được định nghĩa là tam giác có số đo các cạnh là các số nguyên. Hãy tìm tất cả các tam giác nguyên có chu vi bằng diện tích (không tính đến đơn vị đo).*  
**KHÁNH HỮU (Hà Nội)**

---

### Giải đáp: Đố vui T12.2019

**Đề bài.** *Cho hình vuông $ABCD$ gồm 16 ô vuông như hình vẽ. Bạn hãy điền tiếp vào mỗi ô vuông còn trống của hình vuông đó một số gồm ba chữ số với các chữ số đó thuộc tập hợp các chữ số $\{3, 4, 5, 6\}$ sao cho các số trong các ô vuông đều khác nhau mà tổng các số theo mỗi hàng ngang, tổng các số theo mỗi cột dọc, tổng các số theo mỗi đường chéo $AC$ và $BD$ đều bằng nhau và bằng $2019$.*

**Lời giải.** Tổng các số theo đường chéo $AC$ bằng $346 + 464 + 545 + 664 = 2019$. Gọi $a, b, c, d$ là các chữ số hàng đơn vị của 4 số thuộc một cột thì phải có $12 = 3 \cdot 4 \le a + b + c + d \le 6 \cdot 4 = 24$ nên $a + b + c + d = 19$. Từ $19 = 3 + 4 + 6 + 6 = 3 + 5 + 5 + 6 = 4 + 4 + 5 + 6 = 4 + 5 + 5 + 5$ ta tạo được ma phương $4 \times 4$ sao cho tổng các số theo mỗi hàng ngang, tổng các số theo mỗi cột dọc, tổng các số theo mỗi đường chéo $AC$ và $BD$ đều bằng nhau và bằng $19$. Làm tương tự khi $a, b, c, d$ là các chữ số hàng chục của 4 số thuộc một cột thì phải có $a + b + c + d = 20$, khi $a, b, c, d$ là các chữ số hàng trăm của 4 số thuộc một cột thì phải có $a + b + c + d = 18$. Tổ hợp ba ma phương đó ta được ma phương $4 \times 4$ mà mỗi ô vuông là một số có ba chữ số với các chữ số thuộc tập hợp $\{3, 4, 5, 6\}$ thỏa mãn yêu cầu về tổng các số, chỉ còn xét tất cả 16 số đó phải khác nhau. Một cách điền số thỏa mãn đề bài như hình bên.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/522/figures/fig-12-ma-phuong.svg' | relative_url }}" alt="Ma phương 4x4 Đố vui T12.2019 — đề bài và đáp án">
  <figcaption>Hình vuông $ABCD$ đề bài và một cách điền số thỏa mãn (tổng hàng, cột, đường chéo bằng $2019$)</figcaption>
</figure>

Hoan nghênh bạn Nguyễn Ngọc Diệp, 7A3, THCS Pom Lót, huyện Điện Biên, Điện Biên đã cho một đáp án đúng.  
**NGUYỄN VIỆT HẢI (Hà Nội)**
