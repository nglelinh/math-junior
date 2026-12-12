---
layout: thtt_article
title: "Sai lầm ở đâu?"
issue: 584
order: 13
section: "Sai lầm ở đâu?"
author: "Kihivi – Nguyễn Thanh Giang"
pages: "47"
permalink: /thtt/584/sai-lam-o-dau/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/584/photos/sec-sai-lam.webp' | relative_url }}" alt="Sai lầm ở đâu?">
</figure>

## Giải đáp: Thật hoàn hảo và ngắn gọn!

*(Đề đăng trên TH&TT số 580, tháng 10 năm 2025)*

**Phân tích sai lầm.** Việc áp dụng tính chất của hàm số bậc nhất cho hàm $$f(a)$$ trên đoạn $$[1; 3]$$ là không chính xác. Chẳng hạn nếu áp dụng lập luận tương tự để tìm giá trị nhỏ nhất của $$Q = a^2 + b^2 + c^2 + 2abc$$ thì sẽ ra $$Q \ge \min\{g(1); g(3)\} = 5$$ với $$g(a) = 2(bc - b - c)a + 9 - 2bc$$ trên $$[1; 3]$$; tuy nhiên tại $$a = b = \dfrac{3}{2}, c = 0$$ ta có $$Q = \dfrac{9}{2} < 5$$. Nguyên nhân sai lầm là do $$a + b + c = 3$$ và $$a \ge b \ge c$$ nên khi $$a$$ thay đổi trên $$[1; 3]$$ thì $$b, c$$ cũng thay đổi theo, khiến các hệ số của $$f(a)$$ phụ thuộc vào $$a$$ chứ không phải hằng số; vì thế tính chất $$\min\{f(1); f(3)\} \le f(a) \le \max\{f(1); f(3)\}$$ không còn đúng nữa.

**Lời giải đúng.** Với $$a + b + c = 3$$, ta có:

$$a^2 + b^2 + c^2 = 9 - 2(ab + bc + ca), \qquad a^3 + b^3 + c^3 = 3abc + 3\left[9 - 3(ab + bc + ca)\right].$$

Do vậy $$P = 6abc - 13(ab + bc + ca) + 45$$. Không mất tính tổng quát giả sử $$a \ge b \ge c \ge 0$$, khi đó $$0 \le c \le 1$$ và $$0 \le ab \le \dfrac{(a + b)^2}{4} = \dfrac{(3 - c)^2}{4}$$.

Xét hàm số trên đoạn $$\left[0;\; \dfrac{(3 - c)^2}{4}\right]$$:

$$f(ab) = (6c - 13)ab - 13c(3 - c) + 45.$$

Vì $$6c - 13 < 0$$ với mọi $$c \in [0; 1]$$ nên $$f(ab)$$ nghịch biến, suy ra $$f\!\left(\dfrac{(3 - c)^2}{4}\right) \le f(ab) \le f(0)$$. Ta có:

$$f(0) = 13c^2 - 39c + 45 \le 45, \qquad \forall c \in [0; 1],$$

$$f\!\left(\dfrac{(3 - c)^2}{4}\right) = \dfrac{3}{4}(2c + 5)(c - 1)^2 + 12 \ge 12, \qquad \forall c \in [0; 1].$$

Do vậy $$12 \le P \le 45$$. Khi $$a = b = c = 1$$ thì $$P = 12$$; khi $$a = 3, b = c = 0$$ thì $$P = 45$$. Vậy $$\min P = 12$$, $$\max P = 45$$.

*Nhận xét.* Không có bạn nào phát hiện được sai lầm trong bài này.

*KIHIVI*

## Đề mới: Sao không có điểm?

Trong đề kiểm tra có bài toán: *Cho hai đường thẳng song song $$d_1$$ và $$d_2$$. Trên $$d_1$$ có $$6$$ điểm phân biệt màu đỏ, trên $$d_2$$ có $$4$$ điểm phân biệt màu xanh. Xét tất cả các tam giác được tạo thành khi nối các điểm đó với nhau. Lấy ngẫu nhiên một tam giác, tính xác suất lấy được tam giác có hai đỉnh màu đỏ.*

**Bạn Hưng giải như sau:**

- *TH1:* Lấy $$1$$ điểm thuộc $$d_1$$, lấy $$2$$ điểm thuộc $$d_2$$. Có $$6$$ cách chọn $$1$$ điểm đỏ, $$4$$ cách chọn điểm xanh thứ nhất và $$3$$ cách chọn điểm xanh thứ hai; trường hợp này có $$6 \times 4 \times 3 = 72$$ tam giác.
- *TH2:* Lấy $$1$$ điểm thuộc $$d_2$$, lấy $$2$$ điểm thuộc $$d_1$$. Có $$4$$ cách chọn $$1$$ điểm xanh, $$6$$ cách chọn điểm đỏ thứ nhất và $$5$$ cách chọn điểm đỏ thứ hai; trường hợp này có $$4 \times 6 \times 5 = 120$$ tam giác.
- Số phần tử không gian mẫu là $$n(\Omega) = 72 + 120 = 192$$. Gọi $$A$$ là biến cố "Lấy được tam giác có hai đỉnh màu đỏ", ta có $$n(A) = 120$$, suy ra xác suất cần tìm là $$P(A) = \dfrac{120}{192} = \dfrac{5}{8}$$.

Khi trả bài kiểm tra, Hưng thấy thầy giáo không cho điểm bài này và phê *"Tìm sai lầm trong cách giải"*, dù bạn Bình ngồi cạnh cũng ra đáp số $$\dfrac{5}{8}$$. Theo bạn, lời giải trên của bạn Hưng sao không có điểm?

*Nguyễn Thanh Giang (Trường THPT Chuyên Hưng Yên)*
