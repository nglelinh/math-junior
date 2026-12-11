---
layout: thtt_article
title: "Máy tính song song là gì?"
slug: "03-may-tinh-song-song-la-gi"
section: "Khoa học tính toán"
author: "Nguyễn Văn Ngọc (ĐH Mỏ Địa chất)"
issue: 301
month: "07"
year: 2002
magazine_pages: "5"
pages: "5"
lang: vi
permalink: /thtt/301/03-may-tinh-song-song-la-gi/
---

Hằng ngày chúng ta phải đối diện với rất nhiều các bài toán. Việc giải các bài toán có thể thực hiện bởi một hoặc nhiều người. Tuy vậy lao động tập thể của nhiều người được tổ chức tốt ngày càng khẳng định sức mạnh lớn lao của nó. Trong lao động tập thể, mỗi người thực hiện phần việc của mình, có trao đổi thông tin với người khác theo một cấu trúc nhất định.

Tương tự, để giải các bài toán, máy tính có thể có một hoặc nhiều bộ xử lí. Máy tính có một bộ xử lí, tại mỗi thời điểm chỉ xử lí được một chỉ thị, được gọi là *máy tính nối tiếp*, và thuật giải tương ứng gọi là *thuật giải nối tiếp*. Máy tính có nhiều bộ xử lí, thực hiện nhiều chỉ thị tại mỗi thời điểm, gọi là *máy tính song song*. Thuật toán tương ứng gọi là *thuật toán song song*. Các bộ xử lí phải được tổ chức theo một cấu trúc nhất định.

Người ta mô hình hóa tổ chức của các bộ xử lí song song bằng một đồ thị (graph) $G = (V, E)$, trong đó:
- Tập đỉnh $V$ là tập hữu hạn các bộ xử lí.
- Hai đỉnh $a, b$ thuộc $V$ được nối với nhau (gọi là một cạnh) khi và chỉ khi hai bộ xử lí $a, b$ trao đổi thông tin trực tiếp được với nhau. Tập các cạnh của $V$ kí hiệu là $E$.

Dĩ nhiên, $G$ tối thiểu phải là một đồ thị liên thông, nghĩa là với hai đỉnh bất kì $a, b$ thuộc $V$ thì có ít nhất một đường đi qua các cạnh nối $a$ và $b$.

Như vậy, hai đỉnh kề nhau trao đổi thông tin trực tiếp với nhau, còn hai đỉnh không kề nhau phải trao đổi thông tin gián tiếp qua một dãy các đỉnh khác. Nói chung một mô hình xử lí song song nên có chu trình Ha-min-tơn (Hamilton), nghĩa là tồn tại đường đi từ một đỉnh qua tất cả các đỉnh của $V$, mỗi đỉnh đúng một lần, và đến được đỉnh xuất phát (đường đi khép kín).

Một mô hình xử lí song song đã được nghiên cứu nhiều là *$n$-khối lập phương*. Nó có cấu trúc được xác định như sau:
- Tập đỉnh $V$ có $2^n$ đỉnh, được đánh số từ $0$ đến $2^n - 1$ theo hệ đếm nhị phân. Tức là mỗi đỉnh là một dãy nhị phân với độ dài $n$.
- Tập cạnh $E$ gồm những cạnh nối hai dãy nhị phân chỉ khác nhau đúng một chữ cái nhị phân.

Với $n = 2$ thì $2$-khối lập phương gồm 4 đỉnh $A, B, C, D$, 4 cạnh $AB, BC, CD, DA$ và 1 chu trình Hamilton gồm 4 cạnh đó (h.1).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/301/figures/hinh-1-2-khoi-lap-phuong.svg' | relative_url }}" alt="Hình 1: 2-khối lập phương">
  <figcaption>Hình 1: 2-khối lập phương với 4 đỉnh đánh số nhị phân 00, 01, 11, 10</figcaption>
</figure>

Với $n = 3$ thì $3$-khối lập phương được xây dựng từ hai $2$-khối lập phương $ABCD$ và $A'B'C'D'$, nó gồm 8 đỉnh, 12 cạnh (h.2). Đường đi $ABCDD'C'B'A'A$ là chu trình Hamilton của nó.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/301/figures/hinh-2-3-khoi-lap-phuong.svg' | relative_url }}" alt="Hình 2: 3-khối lập phương">
  <figcaption>Hình 2: 3-khối lập phương gồm 8 đỉnh và 12 cạnh</figcaption>
</figure>

Tương tự ta xây dựng $(n+1)$-khối lập phương từ hai $n$-khối lập phương bằng cách:
- Mỗi dãy nhị phân (gọi là một từ nhị phân), đỉnh của $n$-khối lập phương thứ nhất được thêm vào kí tự $0$ bên trái (để được dãy kí tự nhị phân độ dài $n+1$), còn đỉnh của $n$-khối lập phương thứ hai thì được thêm vào kí tự $1$ bên trái.
- Nối mỗi đỉnh của khối lập phương thứ nhất với đỉnh tương ứng (có cùng dãy kí tự độ dài $n$ bên phải) của khối lập phương thứ hai.

Giả sử đã xác định được chu trình Hamilton của $n$-khối lập phương. Khi đó một chu trình Hamilton của $(n+1)$-khối lập phương được xác định theo hai $n$-khối lập phương tạo thành nó như sau: Giả sử $v_1^1, \dots, v_i^1, v_{i+1}^1, \dots, v_{2^n}^1, v_1^1$ là chu trình Hamilton của $n$-khối lập phương thứ nhất, và $v_1^2, \dots, v_i^2, v_{i+1}^2, \dots, v_{2^n}^2, v_1^2$ là chu trình Hamilton của $n$-khối lập phương thứ hai. Khi đó rõ ràng
$$v_1^1, \dots, v_i^1, v_i^2, v_{i-1}^2, \dots, v_1^2, v_{2^n}^2, \dots, v_{i+1}^2, v_{i+1}^1, \dots, v_{2^n}^1, v_1^1$$
là chu trình Hamilton của $(n+1)$-khối lập phương. (Có thể tìm được nhiều chu trình Hamilton).

Cách xây dựng chu trình Hamilton của $n$-khối lập phương trên đây là nội dung cơ bản của phương pháp xây dựng mã Gray để tìm ra dãy $2^n$ từ nhị phân độ dài $n$ sao cho hai từ liên tiếp, cũng như từ đầu tiên và từ cuối cùng chỉ khác nhau đúng một kí tự nhị phân.

Đôi điều trên đây về máy tính song song và xử lí song song hi vọng giúp các bạn hình dung được một lĩnh vực mới của việc xây dựng cấu trúc máy tính phức tạp — một bước đi tất yếu của khoa học tính toán.
