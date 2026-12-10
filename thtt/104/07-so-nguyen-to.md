---
layout: thtt_article
title: "Thử tìm hiểu vài điều về số nguyên tố"
slug: "07-so-nguyen-to"
section: "Tìm hiểu sâu thêm Toán học phổ thông"
author: "Lê Thống Nhất"
issue: 104
month: 10
year: 1978
magazine_pages: "14–15"
lang: vi
permalink: /thtt/104/07-so-nguyen-to/
---

Việc nghiên cứu những tính chất của tập hợp các số nguyên tố đến nay đã có rất nhiều kết quả hay, tuy nhiên vẫn còn nhiều «bí mật» chưa được khám phá. Ở bài này, tôi muốn bước đầu giới thiệu với các bạn một vài tính chất thú vị của số nguyên tố.

Trước hết, chắc nhiều bạn đã biết định lý khá đẹp sau đây về số nguyên tố:

**Định lý.** *Có vô hạn các số nguyên tố.*

*Chứng minh:* Chúng ta giả sử chỉ có hữu hạn các số nguyên tố: $p_1, p_2, \dots, p_k$. Vậy hãy xét số:

$$N = p_1 p_2 \dots p_k + 1$$

rõ ràng $N$ không chia hết cho một số nguyên tố $p_i$ ($1 \le i \le k$) nào bởi vì khi chia $N$ cho $p_i$ ($1 \le i \le k$) đều có số dư là $1$.

Bởi vì $N \neq \pm 1$ nên ít nhất $N$ phải chia hết cho một số nguyên tố $p$ nào đó, mà như ta nói ở trên $p \neq p_i$ ($1 \le i \le k$). Vậy mâu thuẫn với giả thiết chỉ có $k$ số nguyên tố $p_1, \dots, p_k$.

Vậy số các số nguyên tố là vô hạn.

Sở dĩ tôi muốn giới thiệu với các bạn phép chứng minh trên bởi vì phương pháp đó có thể sử dụng để giải một số bài toán về số nguyên tố.

Như vậy tập hợp các số tự nhiên chứa vô hạn các số nguyên tố. Ta hãy nhìn tập hợp các số tự nhiên dưới góc độ là một cấp số cộng với $u_1 = 0$ và $d = 1$.

Vậy có phải chỉ có cấp số cộng đó mới chứa vô hạn các số nguyên tố hay sao? Liệu một cấp số cộng bất kỳ có thể chứa vô hạn các số nguyên tố được không?

Năm 1837, nhà Toán học Đi-ric-lê (nhà toán học người Đức đã có nhiều công trình đóng góp cho giải tích toán học và lý thuyết số ở thế kỷ thứ XIX) đã chứng minh được rằng: *«Nếu một cấp số cộng có số hạng đầu và công sai nguyên tố cùng nhau thì cấp số cộng đó chứa vô hạn các số nguyên tố»*. Kết quả đó với trường hợp $u_1 = 1$ đã được Ơ-le chứng minh từ năm 1775. Nhà toán học Lơ-giăng-đơ cũng đã chứng minh điều khẳng định của Đi-ric-lê; phép chứng minh dựa vào một mệnh đề phụ, nhưng tiếc thay mệnh đề phụ đó sau này được kiểm tra lại mới biết là sai.

Phép chứng minh của Đi-ric-lê khá phức tạp dựa vào hàm số số học đặc biệt là chuỗi, sau đó Xe-be-rơ (Selberg) đã chứng minh được một cách hoàn toàn sơ cấp. (Các bạn thử nghĩ xem).

Ở đây tôi chỉ giới thiệu phép chứng minh đối với vài cấp số cộng đặc biệt và mong các bạn hãy tìm cách chứng minh cho các cấp số cộng đặc biệt khác thỏa mãn điều kiện của Đi-ric-lê.

## Số nguyên tố trong một số cấp số cộng đặc biệt

**Bài toán.** Có vô hạn các số nguyên tố dạng $4t + 3$ (với $t$ là số tự nhiên).

*Lời giải:* Ở đây ta xét cấp số cộng

$$3,\; 7,\; 11,\; 15,\; \dots$$

($u_1 = 3$; $d = 4$ thỏa mãn điều kiện Đi-ric-lê). Ta phải chứng minh cấp số cộng này chứa vô hạn các số nguyên tố.

Ta giả sử ngược lại: chỉ tồn tại hữu hạn các số nguyên tố dạng $4t + 3$. Xét $N$ là tích của tất cả các số nguyên tố dạng đó.

Ta biết rằng nếu $x \equiv 1 \pmod 4$ và $y \equiv 1 \pmod 4$ thì $xy \equiv 1 \pmod 4$. Vậy tích các số nguyên tố nào đó dạng $4t + 1$ không thể là số $4N - 1$. Do đó số $4N - 1$ phải có ít nhất một ước số nguyên tố dạng $4t + 3$, giả sử đó là $p$. Ta có $p$ là ước của $N$ và $p$ cũng là ước của $4N - 1$. Suy ra $p$ là ước của $-1$. Nhưng $p \ge 3$, vậy mâu thuẫn, và ta có kết quả cần chứng minh.

Các bạn sẽ có kết quả đối với các số nguyên tố dạng $6t + 5$, $10t + 1$ nếu dùng phương pháp tương tự.

Nhưng lời giải cho các số nguyên tố dạng $4t + 1$, $6t + 1$ thì lại phức tạp hơn nhiều.

Xin gợi ý các bạn có thể đi theo con đường thông qua bài toán phụ sau:

- **Bài toán phụ 1.** Chứng minh rằng: nếu tồn tại số nguyên $x$ sao cho $x^2 + 1$ chia hết cho số nguyên tố $p$ ($p > 2$) thì $p$ phải có dạng $4t + 1$.

Sau đó xét $N$ là tích các số nguyên tố dạng $4t + 1$ (với giả sử số các số nguyên tố dạng $4t + 1$ là hữu hạn) và số $4N^2 + 1$, các bạn sẽ dẫn tới một mâu thuẫn.

- **Bài toán phụ 2.** Chứng minh rằng: nếu tồn tại số nguyên $x$ sao cho $x^2 + 3$ chia hết cho số nguyên tố $p$ ($p > 3$) thì $p$ có dạng $6t + 1$.

Từ bài toán phụ 2, các bạn sẽ giải quyết được bài toán cho các số nguyên tố dạng $6t + 1$, bằng phương pháp như đối với những số nguyên tố dạng $4t + 1$.

## Mở rộng và 6 bài toán mở về số nguyên tố

Bây giờ các bạn hãy phát triển suy nghĩ theo một khía cạnh khác. Chúng ta hãy nhìn cấp số cộng:

$$u_1,\; u_1 + d,\; u_1 + 2d,\; \dots,\; u_1 + kd,\; \dots$$

như là dãy các giá trị của hàm số $f(k) = u_1 + kd$ tại lần lượt các giá trị của đối số $k = 0, 1, 2, \dots$ Hàm số $f(k)$ là hàm số bậc nhất. Nếu thay hàm số đó bởi một hàm số bất kỳ khác $g(x)$ thì ta hãy xét dãy số:

$$g(0),\; g(1),\; \dots,\; g(k),\; \dots$$

Liệu nó có chứa vô hạn các số nguyên tố hay không?

Thí dụ: $g(x) = x^2 + 1$ ta có dãy số:

$$1,\; 2,\; 5,\; 10,\; 17,\; \dots$$

liệu có vô hạn các số nguyên tố trong đó hay không? Nếu xét $3000$ số hạng đầu tiên các bạn sẽ có $300$ số nguyên tố. Còn câu trả lời cho câu hỏi đã đặt ra thì đến nay vẫn chưa được giải quyết. Chỉ riêng xét với $g(x)$ là một đa thức bậc $n$ nào đó thì vấn đề cũng đã khá hóc búa rồi. Mong rằng các bạn hãy tìm tòi và sáng tạo để có những kết quả tốt dù chỉ là còn bé nhỏ so với bài toán tổng quát.

Cuối cùng xin gửi tới các bạn 6 bài toán về số nguyên tố (mà theo tôi biết) đến nay vẫn chưa có lời giải để các bạn thử suy nghĩ một cách mạnh dạn:

**Bài toán 1.** Chứng minh tồn tại hằng số $k$ sao cho có vô hạn các số nguyên tố $p$ và $p'$ thỏa mãn $p' - p < k$.

**Bài toán 2.** Tìm hằng số $k$ sao cho tồn tại vô số cặp số nguyên tố $p$ và $p'$ thỏa mãn $p' - p = k$.

**Bài toán 3.** Chứng minh rằng với mỗi số tự nhiên chẵn đều có thể biểu diễn thành hiệu của $2$ số nguyên tố nào đó.

**Bài toán 4.** Chứng minh rằng có vô số các số nguyên tố $p$ sao cho $p' = \dfrac{p - 1}{2}$ cũng là số nguyên tố.

**Bài toán 5.** Chứng minh rằng tồn tại ít nhất một tam thức bậc hai $f(x) = ax^2 + bx + c$ với $a, b, c$ là các số nguyên để dãy

$$f(1),\; f(2),\; \dots,\; f(k),\; \dots$$

chứa vô hạn các số nguyên tố.

**Bài toán 6.** Chứng minh rằng tồn tại vô hạn các số nguyên tố biểu diễn được dưới dạng tổng các lập phương của ba số tự nhiên.
