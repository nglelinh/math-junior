---
layout: thtt_article
title: "Về dấu hiệu chia hết cho 7, cho 13 & Thể lệ gửi bài cho THTT"
issue: 346
order: 10
section: "Bạn đọc tìm tòi"
author: "Nguyễn Thiện (Hà Nội), THTT"
magazine_pages: "28"
lang: vi
permalink: /thtt/346/10-ve-dau-hieu-chia-het-cho-7-cho-13/
---

Trong bài này trình bày chứng minh dấu hiệu chia hết cho $7, 13$ và các thí dụ áp dụng với mong muốn giúp học sinh lớp $6$ biết thêm một số dấu hiệu chia hết chưa trình bày trong SGK.

Ta thấy $10^6 - 1 = 9 \cdot 111111 = 3^3 \cdot 7 \cdot 11 \cdot 13 \cdot 37$ là số chia hết cho mỗi số $7, 11, 13$. Vì vậy để xét một số $K = \overline{a_{6n+6} a_{6n+5} \dots a_3 a_2 a_1}$ có chia hết cho $7, 11, 13$ hay không có thể quy về xét tổng các số $A_0 + A_1 + \dots + A_n$, mỗi số gồm $6$ chữ số là

$$A_0 = \overline{a_6 a_5 \dots a_2 a_1}, \quad A_1 = \overline{a_{12} a_{11} \dots a_7}, \dots, \quad A_n = \overline{a_{6n+6} a_{6n+5} \dots a_{6n+1}}$$

có chia hết cho $7, 11, 13$ hay không? Thực vậy

$$K = A_0 + A_1 \cdot 10^6 + \dots + A_n \cdot 10^{6n} = A_0 + A_1 + \dots + A_n + A_1(10^6 - 1) + \dots + A_n(10^{6n} - 1) = A_0 + A_1 + \dots + A_n + (10^6 - 1)t$$

trong đó $t$ là số tự nhiên.

Chú ý rằng nếu số chữ số của số đang xét không là bội của $6$ thì có thể thêm các chữ số $0$ vào đầu bên trái của số đó.

Bây giờ ta tìm dấu hiệu chia hết cho $7, 13$ của số $A = \overline{a_6 a_5 a_4 a_3 a_2 a_1}$.

### Dấu hiệu chia hết cho 7

Ta thấy $10 = 7 + 3$; $10^2 = 7 \cdot 14 + 2$; $10^3 = 7 \cdot 142 + 6$; $10^4 = 7 \cdot 1428 + 4$; $10^5 = 7 \cdot 14285 + 5$ nên

$$A = a_6 \cdot 10^5 + a_5 \cdot 10^4 + a_4 \cdot 10^3 + a_3 \cdot 10^2 + a_2 \cdot 10 + a_1 = 7t + a_1 + 3a_2 + 2a_3 + 6a_4 + 4a_5 + 5a_6 \quad (t \in \mathbb{N})$$

hay $A = 7t + B$ với $B = a_1 + 3a_2 + 2a_3 + 6a_4 + 4a_5 + 5a_6$.

*Kết luận.* $A \mathrel{\vdots} 7$ khi và chỉ khi $B \mathrel{\vdots} 7$, hơn nữa $A$ và $B$ khi chia cho $7$ có cùng số dư.

- *Thí dụ 1.* Xét số $A = 250430$. Ta tính được $B = 47$ mà $47 = 7 \cdot 6 + 5$ nên số $250430$ chia cho $7$ có dư là $5$.
- *Thí dụ 2.* Xét số $A = 14319748170 = 14319 \cdot 10^6 + 748170 = A_1 \cdot 10^6 + A_0$. Tính được $B = B_0 + B_1 = 122 + 46 = 168$ mà $168 \mathrel{\vdots} 7$ nên $A \mathrel{\vdots} 7$.

### Dấu hiệu chia hết cho 13

Ta thấy $10^2 = 13 \cdot 7 + 9$, $10^3 = 13 \cdot 76 + 12$, $10^4 = 13 \cdot 769 + 3$, $10^5 = 13 \cdot 7692 + 4$ nên

$$A = a_6 \cdot 10^5 + a_5 \cdot 10^4 + a_4 \cdot 10^3 + a_3 \cdot 10^2 + a_2 \cdot 10 + a_1 = 13t + a_1 + 10a_2 + 9a_3 + 12a_4 + 3a_5 + 4a_6 \quad (t \in \mathbb{N})$$

hay $A = 13t + D$ với $D = a_1 + 10a_2 + 9a_3 + 12a_4 + 3a_5 + 4a_6$.

*Kết luận.* $A \mathrel{\vdots} 13$ khi và chỉ khi $D \mathrel{\vdots} 13$, hơn nữa $A$ và $D$ khi chia cho $13$ có cùng số dư.

- *Thí dụ 3.* Xét số $A = 145327$. Tính được $D = 130$ mà $130 \mathrel{\vdots} 13$ nên $145327 \mathrel{\vdots} 13$.
- *Thí dụ 4.* Xét số $A = 48325$. Tính được $D = 160 = 13 \cdot 12 + 4$ nên số $48325$ khi chia cho $13$ có số dư là $4$.

Tương tự như trên ta cũng tìm lại được dấu hiệu chia hết cho $11$ như nhiều bạn đã biết.

*Nguyễn Thiện (Hà Nội)*

## Thể lệ gửi bài cho tạp chí Toán học & Tuổi trẻ

- Bài cần đánh máy hoặc viết tay sạch sẽ, không dập xóa, trên một mặt giấy. Hình vẽ rõ ràng. Không gửi bản photocopy. Nếu bài đã chế bản nên gửi kèm file. Phông chữ nên là unicode.
- Mỗi bài dài không quá 2000 chữ hoặc không quá 4 trang A4 chế bản vi tính.
- Bài dịch cần gửi kèm bản photocopy bài gốc.
- Mỗi đề ra đều có kèm lời giải và không ghi 2 đề trên cùng 1 tờ giấy. Không nhận đề ra của học sinh phổ thông.
- Bài viết cho mục *Học sinh tìm tòi* cần có thẩm định của thầy giáo toán và xác nhận của Hiệu trưởng.
- Ghi đầy đủ họ và tên thật, địa chỉ để tiện liên hệ. Mỗi bài chỉ gửi một lần. Bài không đăng không trả lại bản thảo.
- Ảnh tập thể gửi đăng phải là ảnh màu, cỡ nhỏ nhất $9 \times 12$. Sau ảnh ghi rõ nội dung ảnh và tên người chụp.
- Đối với bài giải gửi dự thi, mỗi bài viết trên một tờ giấy riêng. Phía trên bên trái ghi số thứ tự của bài, bên phải ghi rõ họ tên, trường lớp, địa chỉ gia đình. Bài chỉ gửi về một địa chỉ: *Tạp chí Toán học và Tuổi trẻ, 187B Giảng Võ, Hà Nội*. Ngoài phong bì ghi rõ: *Dự thi giải toán số tạp chí ...* Không gửi bài giải của nhiều số tạp chí trong cùng một phong bì. Bài gửi có dán tem. Không cần gửi thư bảo đảm.
- Thời hạn nhận bài giải *Đề ra kì này* là hai tháng tính từ cuối tháng số tạp chí đó. Các bài giải khác là 1 tháng.
- Bài đã gửi cho TH&TT thì không gửi cho các tạp chí khác.

*THTT*
