---
layout: thtt_article
title: "Một số sai lầm thường gặp khi giải toán đại số tổ hợp (Kỳ 2)"
slug: "04-mot-so-sai-lam-thuong-gap-khi-giai-toan-dai-so-to-hop-ky-2"
section: "Diễn đàn dạy học toán"
author: "Nguyễn Thanh Giang (GV THPT chuyên Hưng Yên)"
issue: 552
month: 6
year: 2023
magazine_pages: "13–17"
pages: "13–17"
lang: vi
permalink: /thtt/552/04-mot-so-sai-lam-thuong-gap-khi-giai-toan-dai-so-to-hop-ky-2/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/552/photos/sec-dien-dan.webp' | relative_url }}" alt="Chuyên mục Diễn đàn dạy học toán">
</figure>

*(Tiếp theo Kỳ 1 — Số 551)*

## 3. Sai lầm khi áp dụng cách giải dạng bài tập này cho bài tập khác có nội dung tương tự

**Bài toán 1.** *Từ $20$ câu hỏi trắc nghiệm gồm $9$ câu dễ, $7$ câu trung bình và $4$ câu khó. Người ta chọn ra $10$ câu để làm đề kiểm tra $15$ phút sao cho phải có đủ cả $3$ loại dễ, trung bình và khó. Hỏi có thể lập được bao nhiêu đề kiểm tra?*

**Lời giải (gián tiếp).** Chọn $10$ câu tùy ý có $C_{20}^{10}$ cách. Chọn $10$ câu có không quá $2$ loại: dễ & TB có $C_{16}^{10}$, dễ & khó có $C_{13}^{10}$, TB & khó có $C_{11}^{10}$ (không có trường hợp chỉ $1$ loại vì $10 > 9, 7, 4$). Vậy có $C_{20}^{10} - (C_{16}^{10} + C_{13}^{10} + C_{11}^{10}) = 176451$ đề kiểm tra.

**Thí dụ 6.** *Từ $20$ câu hỏi trắc nghiệm gồm $9$ câu dễ, $7$ câu trung bình và $4$ câu khó. Người ta chọn ra $7$ câu để làm đề kiểm tra sao cho phải có đủ cả $3$ loại. Hỏi có thể lập được bao nhiêu đề kiểm tra?*

- **Sai lầm thường mắc.**
  - *Cách 1:* Tính $C_{20}^7 - (C_{16}^7 + C_{13}^7 + C_{11}^7) = 64034$ (trừ lặp $2$ lần các trường hợp $7$ câu toàn dễ $C_9^7$ và $7$ câu toàn trung bình $1$).
  - *Cách 2:* Tính $C_{20}^7 - (1 + C_9^7 + C_{16}^7 + C_{13}^7 + C_{11}^7) = 63997$ (cộng thêm thay vì trừ đi phần giao lặp).
- **Lời giải đúng.** Số cách chọn $7$ câu có không quá $2$ loại là $C_{16}^7 + C_{13}^7 + C_{11}^7 - C_9^7 - 1$. Do đó số đề kiểm tra là:
$$C_{20}^7 - (C_{16}^7 + C_{13}^7 + C_{11}^7 - C_9^7 - 1) = 64071.$$

**Bài toán 2.** *Cho tập hợp $A = \{ 0; 1; 2; 3; 4; 5 \}$, từ $A$ có thể lập được bao nhiêu số tự nhiên gồm $5$ chữ số khác nhau, trong đó nhất thiết phải có mặt chữ số $0$ và $1$?*

**Lời giải.** Tổng số có $5$ chữ số khác nhau: $5\cdot A_5^4 = 600$. Số không có chữ số $0$: $P_5 = 120$. Số không có chữ số $1$: $4\cdot P_4 = 96$ (không có số nào thiếu cả $0$ lẫn $1$ vì còn lại chỉ $4$ chữ số). Vậy có $600 - (120 + 96) = 384$ số.

**Thí dụ 7.** *Cho tập hợp $A = \{ 0; 1; 2; 3; 4 \}$, từ $A$ có thể lập được bao nhiêu số tự nhiên gồm $3$ chữ số khác nhau, trong đó nhất thiết phải có mặt chữ số $0$ và $1$?*

- **Sai lầm thường gặp.** Áp dụng y hệt Bài toán 2: $4\cdot A_4^2 - (A_4^3 + 3\cdot A_3^2) = 48 - (24 + 18) = 6$ số.
- **Phân tích sai lầm.** Khi bỏ cả $0$ và $1$ vẫn còn $3$ chữ số $2, 3, 4$, lập được $P_3 = 6$ số bị trừ $2$ lần.
- **Lời giải đúng.** Xếp chữ số $0$ vào $1$ trong $2$ vị trí cuối ($2$ cách), xếp chữ số $1$ vào $2$ vị trí còn lại ($2$ cách), chọn $1$ trong $3$ chữ số còn lại xếp vào vị trí cuối ($3$ cách): có $2\cdot 2\cdot 3 = 12$ số.

## 4. Sai lầm liên quan đến những kiến thức khác

**Thí dụ 8.** *Gọi $S$ là tập hợp các số tự nhiên có $6$ chữ số khác nhau $\overline{a_1a_2a_3a_4a_5a_6}$ lập từ $\{ 0, 1, 2, 3, 4, 5, 6 \}$ thỏa mãn $a_1 + a_2 = a_3 + a_4 = a_5 + a_6 = c$ với $c$ lẻ. Tìm số phần tử của $S$.*

- **Sai lầm thường gặp.** TH1 ($c = 7$): các cặp $(6; 1), (5; 2), (4; 3)$ cho $3!\cdot 2^3 = 48$ số. TH2 ($c = 5$): các cặp $(5; 0), (4; 3), (3; 2)$ (chú ý cặp phải là $(5; 0), (4; 1), (3; 2)$) cũng tính thành $48$ số, tổng $96$ (quên loại trường hợp chữ số $0$ đứng đầu).
- **Lời giải đúng.** TH2 kể cả số $0$ đứng đầu có $48$ số; số có $0$ đứng đầu (cặp $(0; 5)$ ở vị trí đầu) có $2!\cdot 2\cdot 2 = 8$ số, nên TH2 có $48 - 8 = 40$ số. Tổng: $48 + 40 = 88$ số.

**Thí dụ 9.** *Sau khi sử dụng công thức khai triển nhị thức Newton và rút gọn $P = \left(x - \dfrac{1}{x^2}\right)^{20} + \left(x^3 - \dfrac{1}{x}\right)^{10} - 400x^{14}$ thì biểu thức $P$ sẽ có bao nhiêu số hạng?*

- **Sai lầm thường gặp.** Chỉ xét số hạng $x^{14}$ bị triệt tiêu ($C_{20}^2 + C_{10}^4 - 400 = 0$) nên kết luận còn $21 + 11 - 2 = 30$ số hạng, quên kiểm tra các lũy thừa trùng nhau khác giữa hai khai triển $Q$ và $R$.
- **Lời giải đúng.** Giải $20 - 3k = 30 - 4m$ với $0 \le k \le 20,\ 0 \le m \le 10$ được $k \in \{ 2; 6; 10 \}$:
  - $k = 2, m = 4$: hệ số $x^{14}$ bằng $0$ (giảm $2$ số hạng).
  - $k = 6, m = 7$: hệ số $x^2$ là $C_{20}^6 - C_{10}^7 \neq 0$ (gộp $2$ thành $1$, giảm $1$ số hạng).
  - $k = 10, m = 10$: hệ số $x^{-10}$ là $C_{20}^{10} + C_{10}^{10} \neq 0$ (giảm $1$ số hạng).
  Vậy $P$ có $21 + 11 - 2 - 1 - 1 = 28$ số hạng.

## Bài tập tự luyện

1. Có bao nhiêu số tự nhiên gồm $6$ chữ số khác nhau, trong đó có mặt chữ số $0$ nhưng không có mặt chữ số $1$? *(ĐS: $33600$)*
2. Chọn từ $9$ nữ và $7$ nam ra $3$ nam, $3$ nữ để ghép thành $3$ cặp nhảy nam–nữ. Có bao nhiêu cách ghép? *(ĐS: $17640$)*
3. Từ $8$ chữ số $0, 1, 2, 3, 4, 5, 6, 7$ lập được bao nhiêu số gồm $6$ chữ số khác nhau nhất thiết có mặt chữ số $4$? *(ĐS: $13320$)*
4. Với các chữ số $0, 1, 2, 3, 4, 5, 6$ lập được bao nhiêu số gồm $5$ chữ số khác nhau nhất thiết có mặt chữ số $5$? Nhất thiết có mặt cả $2$ và $5$? *(ĐS: $1560;\ 1056$)*
5. Có $5$ tem thư khác nhau và $6$ bì thư khác nhau. Chọn $3$ tem và $3$ bì để dán mỗi bì $1$ tem. Có bao nhiêu cách? *(ĐS: $1200$)*
6. Có bao nhiêu số tự nhiên gồm $6$ chữ số khác nhau mà tổng các chữ số bằng $18$? Có bao nhiêu số lẻ thỏa mãn? *(ĐS: $1800;\ 768$)*
7. Biết tổng tất cả các hệ số của khai triển $(x^2 + 1)^n$ bằng $1024$, tìm hệ số của $x^{12}$. *(ĐS: $210$)*
8. Tìm hệ số của $x^{31}$ trong khai triển $\left(\dfrac{1}{x^2} + x\right)^{40}$. *(ĐS: $9880$)*
