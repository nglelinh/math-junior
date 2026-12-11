---
layout: thtt_article
title: "Về bài toán phương trình kiểu Ferma"
slug: "06-ve-bai-toan-phuong-trinh-kieu-ferma"
section: "Trao đổi toán học"
author: "Tạ Hồng Quảng"
issue: 201
month: "3"
year: 1994
magazine_pages: "9"
pages: "9"
lang: vi
permalink: /thtt/201/06-ve-bai-toan-phuong-trinh-kieu-ferma/
---

Trên tạp chí *Toán học và Tuổi trẻ* số 193 năm 1993 bạn Hoàng Đức Tân đã giới thiệu với đông đảo bạn đọc một bài toán thú vị được nhiều người quan tâm: tìm nghiệm tự nhiên của một phương trình kiểu Ferma

$$x_1^n + x_2^n + \dots + x_n^n = \overline{x_1 x_2 \dots x_n} \quad (x_1 \ne 0,\ n \ge 2). \qquad (1)$$

Trong bài báo của mình bạn Hoàng Đức Tân đã tìm thêm một số nghiệm mới bổ sung các nghiệm mà nhà toán học Liên Xô N.P. Liapkin tìm ra năm 1975. Đây quả thật là một bài toán hấp dẫn. Là người chuyên về toán lí thuyết nhưng tôi cũng thử đề ra một thuật toán chạy trên máy vi tính cá nhân AT386 và nhận được một số điều thú vị:

- Đúng như bạn Hoàng Đức Tân đã viết, với $n < 7$ mọi nghiệm của phương trình $(1)$ đã được liệt kê trong bài báo 193.
- Ngoài ra máy còn chỉ ra thêm một số nghiệm mới, đó là các nghiệm sau:
  - $n = 7$: $1.741.725$, $4.210.818$, $9.800.817$;
  - $n = 8$: $88.593.477$;
  - $n = 9$: $146.511.208$, $472.335.975$, $534.494.836$, $912.985.153$.
- Hơn thế nữa còn chỉ ra các nghiệm sau đây mà bạn Hoàng Đức Tân tìm ra cho trường hợp $n = 8$ là **sai**: $63.645.890$, $63.645.891$, $73.495.876$ (bạn đọc cũng dễ dàng kiểm tra được các số trên không thỏa mãn phương trình $(1)$ vì tính chẵn lẻ của hai vế phương trình $(1)$ không trùng nhau! Thí dụ $63.645.890$ là số chẵn nhưng nếu thay các chữ số của nó vào vế trái của $(1)$ thì kết quả là một số lẻ!).

Như vậy với mọi $n < 10$ các nghiệm của $(1)$ đã được tìm hết. Tôi tin rằng phương trình $(1)$ còn nhiều nghiệm nữa. Ai sẽ là người tìm được nghiệm tiếp theo lớn hơn $912.985.153$?
