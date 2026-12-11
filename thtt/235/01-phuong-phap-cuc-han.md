---
layout: thtt_article
title: "Phương pháp cực hạn"
slug: "01-phuong-phap-cuc-han"
section: "Dành cho các bạn Trung học cơ sở"
author: "Ngô Hân (Hà Bắc)"
issue: 235
month: "01"
year: 1997
magazine_pages: "1, 10"
pages: "1, 10"
lang: vi
permalink: /thtt/235/01-phuong-phap-cuc-han/
---

Khi giải một số bài toán có các yếu tố rời rạc hoặc hữu hạn, nếu ta dùng *phương pháp cực hạn* để chứng minh nhiều khi rất thuận lợi.

Nội dung của phương pháp này là phải chọn được *phần tử cực hạn* (nhỏ nhất hoặc lớn nhất) của một tập hợp đã cho.

Đặc biệt nếu tập hợp đã cho là một tập con của tập hợp các số thực hoặc tập hợp đã cho có quan hệ với một tập con của tập hợp các số thực thì có thể sử dụng một tính chất (hay nguyên lí) của các số thực (xem bài *Nguyên lí khởi đầu cực trị*, báo TH và TT, số 138).

Tính chất đó như sau:

*Trong một tập hợp hữu hạn khác rỗng các số thực luôn chọn được số nhỏ nhất và số lớn nhất.*

Để các bạn làm quen với phương pháp cực hạn, xin giới thiệu một số bài toán thí dụ.

### Bài toán 1

$7$ người vào rừng hái nấm được tất cả $100$ cái. Số nấm hái được của mỗi người đều khác nhau. Chứng minh rằng có $3$ người hái được tổng số nấm không ít hơn $50$ cái.

**Giải.** Gọi số nấm hái được của mỗi người là $a_1, a_2, \dots, a_7$ được sắp xếp từ nhỏ đến lớn:
$$a_1 < a_2 < a_3 < a_4 < a_5 < a_6 < a_7. \tag{1}$$

Xét $2$ trường hợp:

1. $a_5 \ge 16$. Gọi $M$ là tập hợp gồm $3$ số nguyên $a_5, a_6, a_7$. Khi đó theo $(1)$ thì $a_5$ là số nhỏ nhất của $M$:
   $$a_5 \ge 16 \Rightarrow a_6 \ge 17; \quad a_7 \ge 18.$$
   Do đó ta có:
   $$a_5 + a_6 + a_7 \ge 51. \tag{2}$$

2. $a_5 < 16$ hay $a_5 \le 15$. Gọi $N$ là tập hợp gồm $4$ số nguyên $a_1, a_2, a_3, a_4$. Khi đó theo $(1)$ ta có:
   $$a_4 \le 14 \quad (\text{vì } a_5 \le 15).$$
   Mặt khác $a_4$ là số lớn nhất của $N$:
   $$a_4 \le 14 \Rightarrow a_3 \le 13; \quad a_2 \le 12; \quad a_1 \le 11.$$
   Ta có:
   $$a_1 + a_2 + a_3 + a_4 \le 50.$$
   Suy ra:
   $$a_5 + a_6 + a_7 \ge 50. \tag{3}$$

Các bất đẳng thức $(2)$ và $(3)$ chứng tỏ bài toán được chứng minh.

### Bài toán 2

Chứng minh rằng phương trình
$$x^2 + y^2 = 3z^2$$
chỉ có một nghiệm nguyên duy nhất.

**Giải.** Dễ thấy phương trình đã cho có nghiệm tầm thường $(0, 0, 0)$ tức là:
$$x = y = z = 0.$$

Giả sử phương trình còn có nghiệm nguyên $(x, y, z)$ khác với nghiệm $(0, 0, 0)$. Nhận thấy nghiệm này phải có $x$ và $y$ không đồng thời bằng $0$. Suy ra $z \ne 0$.

Xét $2$ trường hợp:

1. $z > 0$. Gọi $M$ là tập hợp các số nguyên $z > 0$ có được từ các nghiệm nguyên $(x, y, z)$ của phương trình.

   $M$ có số nhỏ nhất $z_0$ ứng với nghiệm $(x_0, y_0, z_0)$. Ta có:
   $$x_0^2 + y_0^2 = 3z_0^2. \tag{1}$$

   Vì $(x_0^2 + y_0^2)$ chia hết cho $3$ nên $x_0$ và $y_0$ cùng chia hết cho $3$. Thật vậy, nếu $x_0$ và $y_0$ đều không chia hết cho $3$ thì $x_0^2$ và $y_0^2$ khi chia cho $3$ sẽ có số dư là $1$, do đó $(x_0^2 + y_0^2)$ không chia hết cho $3$. *(Tương tự nếu chỉ một trong hai số chia hết cho $3$ thì $x_0^2 + y_0^2$ chia $3$ dư $1$.)*

   Đặt $x_0 = 3x_1$; $y_0 = 3y_1$, trong đó $x_1$ và $y_1$ là các số nguyên không đồng thời bằng $0$. Ta có:
   $$9x_1^2 + 9y_1^2 = 3z_0^2$$
   hay:
   $$3(x_1^2 + y_1^2) = z_0^2.$$

   Vì $z_0^2$ chia hết cho $3$ nên $z_0$ cũng chia hết cho $3$. Đặt $z_0 = 3z_1$ trong đó $z_1$ là số nguyên dương. Ta có:
   $$x_1^2 + y_1^2 = 3z_1^2. \tag{2}$$

   Đẳng thức $(2)$ chứng tỏ $(x_1, y_1, z_1)$ là nghiệm nguyên của phương trình. Nhưng vì $z_1 < z_0$ nên không thỏa mãn với $z_0$ là số nhỏ nhất.

   Như vậy phương trình không có nghiệm nguyên với $z > 0$.

2. $z < 0$. Nhận thấy nếu $(x, y, z)$ là nghiệm của phương trình thì $(x, y, -z)$ cũng là nghiệm. Do đó suy ra phương trình đã không có nghiệm nguyên $(x, y, z)$ với $z > 0$ thì cũng không có nghiệm nguyên $(x, y, z)$ với $z < 0$.

Tóm lại phương trình đã cho có một nghiệm nguyên duy nhất là $(0, 0, 0)$.

### Bài toán 3

Trong mặt phẳng cho $n$ đường thẳng ($n \ge 3$) trong đó không có $2$ đường thẳng nào song song và không có $3$ đường thẳng nào đồng quy. Chứng minh rằng tồn tại một tam giác được tạo thành từ $3$ đường thẳng đã cho mà tam giác này không bị cắt bởi bất kì đường thẳng nào trong các đường thẳng còn lại.

**Giải.** Giả sử $l_1$ là một trong các đường thẳng đã cho. Xét tất cả các giao điểm của $n - 1$ đường thẳng còn lại. Gọi $M$ là tập hợp các khoảng cách (số đo là số thực dương) từ các giao điểm đó đến đường thẳng $l_1$. $M$ có số nhỏ nhất là $d_0$.

Giả sử $P$ là giao điểm của $2$ đường thẳng $l_2$ và $l_3$ có khoảng cách đến $l_1$ bằng $d_0$. Các đường thẳng $l_2$ và $l_3$ cắt $l_1$ tại các điểm $Q$ và $R$ tương ứng (vì không có $2$ đường thẳng nào song song). Nhận thấy tam giác $PQR$ được tạo thành từ $3$ đường thẳng $l_1, l_2, l_3$ và không bị cắt bởi bất kì đường thẳng nào.

Thật vậy, giả sử có đường thẳng $l_4$ cắt tam giác $PQR$ thì $l_4$ phải cắt $l_2$ hoặc $l_3$ tại điểm $T \ne P$ (vì không có $3$ đường thẳng đồng quy). Khoảng cách từ $T$ đến $l_1$ là $d_1$. Rõ ràng $d_1 < d_0$. Điều này trái với $d_0$ là khoảng cách nhỏ nhất. *(Các bạn hãy tự vẽ lấy hình.)*
