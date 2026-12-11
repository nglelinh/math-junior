---
layout: thtt_article
title: "Máy tính giúp bạn giải toán như thế nào"
slug: "11-may-tinh-giup-ban-giai-toan-nhu-the-nao"
section: "Chuyên đề toán học"
author: "Nguyễn Văn Ngọc (ĐH Mỏ – Địa chất Hà Nội)"
issue: 258
month: "12"
year: 1998
magazine_pages: "23"
pages: "23"
lang: vi
permalink: /thtt/258/11-may-tinh-giup-ban-giai-toan-nhu-the-nao/
---

Máy vi tính đang ngày càng khẳng định vai trò của mình trong mọi hoạt động của con người. Từ lĩnh vực quản lí, khoa học kĩ thuật, giáo dục đến giải trí; máy vi tính đã làm thay đổi cách nghĩ, cách làm và nâng cao hiệu quả công việc lên một bước chưa từng thấy. Ở đây thông qua một ví dụ cụ thể, góp một phần nhỏ giúp các bạn hình dung máy tính có thể giúp ta giải một bài toán như thế nào.

**Bài toán.** *Có $n$ trưởng đoàn, mỗi trưởng đoàn có một thư kí riêng cùng ngồi họp quanh một bàn tròn. Giả sử mỗi trưởng đoàn đều cách thư kí của mình là $k$ chỗ ($k \ge 0$). Với $n$ và $k$ thế nào thì ý định trên có thể thực hiện được?*

Các em thử đóng vai trò nhà tổ chức thực hiện bằng tay công việc xếp bàn đó xem! Với $n$ không lớn lắm ($n = 10$ chẳng hạn) công việc đã khá vất vả. Tuy nhiên công việc trở thành đơn giản nếu các em biết lập chương trình giải trên máy tính. Với $n$ cho tùy ý (dĩ nhiên $n$ quá lớn cũng không dễ cho cả máy tính vì khi đó số phép tính quá nhiều), chạy chương trình ta sẽ nhận thấy rằng:

- **Nếu $n$ là số lẻ** thì $k$ luôn là các số chẵn. Cụ thể lấy $n = 13$, ta thấy $k$ có thể là $2, 4, 6, 8, 10, 12$ đều được cả. Vậy điều đó gợi ý ta đến bài toán sau:

**Bài toán 1.** *Không thể xếp một số lẻ trưởng đoàn, mỗi trưởng đoàn có một thư kí riêng ngồi quanh một bàn tròn sao cho giữa trưởng đoàn và thư kí của mình cùng có một số chỗ và số đó là lẻ.*

Quả vậy, khẳng định này là đúng và ta có thể chứng minh như sau:

Giả sử có thể xếp vào bàn được, chọn chiều thuận để đánh số thứ tự $2n$ người, bắt đầu từ một chỗ nào đó. Giả sử số thứ tự của $n$ trưởng đoàn là:
$$b_1, b_2, \dots, b_n$$
và các thư kí tương ứng là:
$$b_1 + k + 1,\ b_2 + k + 1,\ \dots,\ b_n + k + 1.$$

Tính tổng các số trên bằng $2$ cách theo môđun $2n$ ta có:
$$b_1 + \dots + b_n + (b_1 + k + 1) + \dots + (b_n + k + 1) = 1 + 2 + \dots + n + (n + 1) + (n + 2) + \dots + 2n + 2nt$$
($t$ là một số nguyên nào đó).

Tức là:
$$2(b_1 + \dots + b_n - nt) = n(2n - k).$$
Điều này vô lí vì $n$ lẻ và $(2n - k)$ cũng là số lẻ. Vậy ta có điều phải chứng minh.

**Bài toán 2.** *Luôn luôn có thể xếp một số lẻ trưởng đoàn, mỗi trưởng đoàn có một thư kí riêng ngồi quanh một bàn tròn, sao cho giữa trưởng đoàn và thư kí của mình có cùng một số chỗ và là một số chẵn bất kì (nhỏ hơn số trưởng đoàn).*

- **Nếu $n$ chẵn**, cụ thể lấy $n = 14$, chạy chương trình ta thấy có lời giải tương ứng với $k$ là $1, 2, 4, 5, 6, 8, 9, 10, 12, 13$ và dĩ nhiên với $k = 0$ thì lúc nào cũng xếp được (trưởng đoàn kèm thư kí bên phải mình chẳng hạn). Như vậy kết quả máy tính gợi ý đến bài toán sau:

**Bài toán 3.** *Có thể xếp một số chẵn trưởng đoàn, mỗi trưởng đoàn có một thư kí riêng, vào một bàn tròn, sao cho giữa trưởng đoàn và thư kí của mình có cùng một số chỗ khi và chỉ khi số chỗ đó không có dạng $4m - 1$ (và nhỏ hơn số trưởng đoàn).*

Xin nhắc lại rằng, các bài toán 1, 2, 3 đều được rút ra từ việc chạy chương trình với $n = 13$ và $n = 14$. Sự đúng đắn của bài toán 1 đã được chứng minh. Bài toán 2 và bài toán 3 xin dành cho bạn đọc phán xét. Rất hoan nghênh sự tham gia giải quyết của bạn đọc.

Như vậy máy tính đã giúp ta công việc gì ở đây? Thực nghiệm! Giống như các lĩnh vực khác, toán học cũng cần phải thử, chỉ có điều các phép thử toán học thường rất phức tạp. Nhưng ngày nay công việc phức tạp đó đã có máy tính hỗ trợ. Máy tính giúp chúng ta làm toán như thế đó.

Bạn nào đã được học lập trình hãy thử lập chương trình giải bài toán ban đầu.
