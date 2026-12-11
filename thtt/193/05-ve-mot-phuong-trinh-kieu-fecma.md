---
layout: thtt_article
title: "Về một phương trình «kiểu» Fecma"
slug: "05-ve-mot-phuong-trinh-kieu-fecma"
section: "Tin học"
author: "Hoàng Đức Tân"
issue: 193
month: "7"
year: 1993
magazine_pages: "5"
pages: "5"
lang: vi
permalink: /thtt/193/05-ve-mot-phuong-trinh-kieu-fecma/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/193/photos/tin-hoc.webp' | relative_url }}" alt="Biểu trưng chuyên mục Tin học">
</figure>

Một bài toán số học được rất nhiều người quan tâm từ lâu là bài toán sau đây.

Xét phương trình «kiểu» Fecma:

$$x_1^n + x_2^n + \dots + x_n^n = \overline{x_1 x_2 \dots x_n} \quad (x_1 \ne 0,\; n \ge 2) \tag{1}$$

(Tức là một số tự nhiên có $n$ chữ số bằng tổng các lũy thừa bậc $n$ của từng chữ số của số tự nhiên đó.)

Trong trường hợp $n = 2$ ta dễ dàng chứng minh được rằng phương trình $(1)$ không có nghiệm trong các số tự nhiên. Tuy nhiên với $n > 2$ thì người ta vẫn chưa biết rằng:

1. *Phương trình $(1)$ có nghiệm hay không?*
2. *Phương trình $(1)$ có nghiệm trong trường hợp nào, và nghiệm có duy nhất hay không?*

Năm 1975 N.P. Liapkin (nhà toán học Liên Xô) đã có nghiên cứu bài toán trên, và ông đã chỉ ra các nghiệm sau đây:

- Với $n = 3$ đó là các số: $153,\; 370,\; 371,\; 407$.
- Với $n = 4$ là các số: $1634,\; 8208,\; 9474$.
- Với $n = 5$ là các số: $54748,\; 92727$.
- Với $n = 6$ là số: $548834$.

Xuất phát từ ý tưởng sử dụng máy vi tính để tìm các nghiệm của phương trình $(1)$, bằng một giải thuật đơn giản sau đây:

- **Bước 1:** Đưa vào số tự nhiên $n \ge 3$.
- **Bước 2:** $A = 10^{n - 1}$.
- **Bước 3:** Gồm $2$ bước nhỏ sau:
  - **a.** Tách $n$ chữ số của $A$ thành các số: $x_1, x_2, \dots, x_n$ ($0 \le x_i \le 9$).
  - **b.** Kiểm tra xem đẳng thức $x_1^n + x_2^n + \dots + x_n^n = A$ có đúng hay không?
    - Nếu đúng thì in ra số $A$. Sau đó chuyển sang bước 4.
    - Nếu sai thì chuyển sang bước 4.
- **Bước 4:** Gán $A = A + 1$ và kiểm tra điều kiện $A < 10^n$:
  - Nếu đúng thì quay lại bước 3.
  - Nếu sai thì dừng điều khiển chương trình.

Kết quả của việc chạy chương trình cho ta tất cả các nghiệm mà N.P. Liapkin đã chỉ ra, ngoài ra nó còn «phát hiện» thêm một nghiệm mới đối với trường hợp $n = 5$ là số $93084$. Từ giải thuật trên rõ ràng là với trường hợp $3 \le n \le 6$ thì phương trình $(1)$ chỉ có các nghiệm đó mà thôi!

Giải thuật trên đây đơn giản, dễ viết song rất tiếc là nó lại rất «tồi tệ» về mặt thời gian thực hiện chương trình. Bởi lẽ đối với mỗi $n$ ta phải xét tới $9 \cdot 10^{n - 1}$ số tự nhiên và đối với mỗi số tự nhiên đó ta lại phải tiến hành tách từng chữ số của nó ra và kiểm tra xem đẳng thức $(1)$ có đúng hay không (tức là Bước 3 được lặp lại đến $9 \cdot 10^{n - 1}$ lần) và đó là một công việc đòi hỏi mất rất nhiều thời gian thực hiện. Vì vậy về mặt thời gian giải thuật trên đây chỉ nên dùng với những $n \le 6$ mà thôi!

Bằng một giải thuật tổ hợp phức tạp hơn, nhưng lại tránh được thủ tục tách các chữ số và cũng không phải duyệt toàn bộ các số tự nhiên trên đoạn $[10^{n - 1},\; 10^n)$ tôi đã phát hiện thêm được các nghiệm khác của phương trình $(1)$. Đó là các nghiệm sau đây:

- Với $n = 7$ là số $9.926.315$.
- Với $n = 8$ là các số $24.678.050,\; 24.678.051,\; 63.645.890,\; 63.645.891$ và $73.495.876$.

Tuy nhiên chương trình lại không cho một nghiệm nào của phương trình $(1)$ đối với $n \ge 9$ cả (*Phải chăng với $n \ge 9$ thì phương trình $(1)$ là vô nghiệm?*)

Việc nghiên cứu bài toán trên đây vẫn chưa kết thúc. Rất mong các Bạn trẻ yêu toán hãy tiếp tục nghiên cứu để phát hiện thêm các nghiệm mới của phương trình $(1)$ hoặc xem xét xem liệu có thể xây dựng được một thuật toán hữu hiệu (ít nhất là về mặt thời gian thực hiện) để chỉ ra rằng phương trình $(1)$ với $n \ge 9$ có nghiệm hay không. Rất mong đợi kết quả của các Bạn.

Xin chúc các Bạn thành công!
