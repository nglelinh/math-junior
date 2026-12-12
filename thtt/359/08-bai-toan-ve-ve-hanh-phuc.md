---
layout: thtt_article
title: "Bài toán về vé hạnh phúc"
slug: "08-bai-toan-ve-ve-hanh-phuc"
section: "Toán học và đời sống"
author: "Trần Nam Dũng (ĐHKHTN TP. Hồ Chí Minh)"
issue: 359
month: "05"
year: 2007
magazine_pages: "13–15"
pages: "13–15"
lang: vi
permalink: /thtt/359/08-bai-toan-ve-ve-hanh-phuc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/359/photos/banner-doi-song.webp' | relative_url }}" alt="Chuyên mục Toán học và Đời sống">
</figure>

> *Thượng đế có một cuốn sách chứa tất cả những lời giải ngắn nhất và hay nhất của mọi bài toán.* — P. Erdős

Trong bài viết nhỏ này, chúng ta sẽ làm quen với bài toán về những chiếc vé hạnh phúc và những lời giải rất khác nhau của nó. Qua đó, chúng ta sẽ thấy con đường đi để tìm được một lời giải đẹp chông gai thế nào và để hiểu hơn một chân lí khác: *Bài toán hay nào cũng có lời giải đẹp.*

### 1. Bài toán

Sinh viên thời học ở Liên Xô ai cũng biết thế nào là một chiếc vé hạnh phúc và ai cũng từng đếm thử xem chiếc vé xe buýt (hoặc xe điện, xe buýt điện...) mình mới mua có phải là vé hạnh phúc hay không. Một chiếc vé được đánh số từ `000000` đến `999999` và vé được gọi là *hạnh phúc* nếu tổng ba chữ số đầu bằng tổng ba chữ số cuối. Ai mua được vé hạnh phúc thì ngày hôm đó sẽ gặp nhiều may mắn (như thi đạt điểm cao, có bạn đến thăm...). Ngay cả những người không tin cũng không dưới một lần cộng thử. Một hệ quả cũng rõ ràng là nếu có vé hạnh phúc thì chắc chắn sẽ không bị phạt (vì có vé thì không bị phạt!). Đó chẳng phải là hạnh phúc sao!

Sinh viên khoa Toán còn quan tâm đến một vấn đề tổng quát hơn: *Xác suất để gặp một chiếc vé hạnh phúc là bao nhiêu?* Nếu ai có biết đến xác suất cổ điển thì có thể hiểu ngay rằng bài toán này tương đương với bài toán đếm số các số hạnh phúc từ `000000` đến `999999`. Xác suất cần tìm sẽ là kết quả của số tìm được chia cho $10^6$.

### 2. Cách giải quyết thứ nhất

Như vậy vé hạnh phúc là vé mang số $\overline{a_1a_2a_3a_4a_5a_6}$ với $a_1 + a_2 + a_3 = a_4 + a_5 + a_6$. Vì $a_i$, $i = 1, 2, \dots, 6$ là các chữ số trong hệ đếm thập phân nên ta có điều kiện $0 \le a_i \le 9$. Như vậy, ta cần:

*Tìm số nghiệm nguyên của phương trình*

$$a_1 + a_2 + a_3 = a_4 + a_5 + a_6, \qquad 0 \le a_i \le 9, \; i = 1, 2, \dots, 6.$$

Ta nhận thấy rằng do $0 \le a_i \le 9$ nên $0 \le a_1 + a_2 + a_3 \le 27$. Với mỗi số nguyên $k$ ($0 \le k \le 27$), gọi $c_k$ là số nghiệm của phương trình $x_1 + x_2 + x_3 = k$ ($0 \le x_i \le 9$) thì rõ ràng số nghiệm của hệ phương trình

$$\begin{cases} a_1 + a_2 + a_3 = a_4 + a_5 + a_6 = k \\ 0 \le a_i \le 9, \; i = 1, 2, \dots, 6 \end{cases}$$

sẽ bằng $c_k^2$ và số vé hạnh phúc sẽ bằng

$$C = c_0^2 + c_1^2 + c_2^2 + \dots + c_{27}^2.$$

Đây là hướng giải quyết mà hầu như ai cũng nghĩ đến đầu tiên. Vấn đề tiếp theo là tính các $c_k$ ($0 \le k \le 27$). Việc giải quyết bài toán phụ này dẫn chúng ta đến bài toán chia kẹo của Euler.

### 3. Phương trình $x_1 + x_2 + \dots + x_n = k$ hay bài toán chia kẹo Euler

Có bao nhiêu cách chia $k$ viên kẹo cho $n$ người? Đó chính là cách phát biểu thực tế của bài toán chia kẹo Euler. Ở đây điều kiện duy nhất đối với số kẹo $x_i$ mà người thứ $i$ nhận được là $x_i$ là số nguyên không âm (ta không có ý định bẻ cây kẹo làm đôi, cũng như chia cho một người nào đó một số âm cây kẹo!). Hai cách chia kẹo khác nhau là hai bộ $(x_1, x_2, \dots, x_n)$ và $(x'_1, x'_2, \dots, x'_n)$ với $x_1 + x_2 + \dots + x_n = k$, $x'_1 + x'_2 + \dots + x'_n = k$, trong đó hai bộ này khác nhau ở ít nhất một vị trí.

Như thế, bài toán chia kẹo Euler có thể phát biểu thành:

*Cho $n$ là một số nguyên dương và $k$ là một số nguyên không âm. Tìm số nghiệm nguyên không âm của phương trình*

$$x_1 + x_2 + \dots + x_n = k \qquad (*).$$

**Cách giải thứ nhất** *(dựa trên phương pháp quan hệ đệ quy).* Gọi số nghiệm nguyên không âm của phương trình $(*)$ là $S(n, k)$. Dễ dàng thấy rằng $S(1, k) = 1$. Để tính $S(n, k)$, ta chú ý rằng $(*)$ tương đương với

$$x_1 + x_2 + \dots + x_{n-1} = k - x_n \qquad (**).$$

Suy ra với $x_n$ cố định thì số nghiệm của $(**)$ là $S(n - 1, k - x_n)$. Từ đó ta được công thức:

$$S(n, k) = S(n - 1, k) + S(n - 1, k - 1) + \dots + S(n - 1, 0).$$

Đây có thể coi là công thức truy hồi tính $S(n, k)$. Tuy nhiên, công thức này chưa thật tiện lợi. Viết công thức trên cho $(n, k - 1)$ ta được:

$$S(n, k - 1) = S(n - 1, k - 1) + S(n - 1, k - 2) + \dots + S(n - 1, 0).$$

Từ đây, trừ các đẳng thức trên theo vế, ta được $S(n, k) - S(n, k - 1) = S(n - 1, k)$, hay $S(n, k) = S(n, k - 1) + S(n - 1, k)$. Từ công thức này, bằng quy nạp ta có thể chứng minh được rằng $S(n, k) = C_{n + k - 1}^k$.

**Cách giải thứ hai** *(dựa trên một phương pháp hiện đại của giải tích tổ hợp là phương pháp hàm sinh).*

**Định nghĩa.** Cho dãy số $a_0, a_1, a_2, \dots, a_n, \dots$ Chuỗi hình thức

$$A(x) = a_0 + a_1 x + a_2 x^2 + \dots + a_n x^n + \dots$$

được gọi là *hàm sinh* của dãy $(a_n)$.

Ta minh họa cách sử dụng phương pháp hàm sinh cho bài toán chia kẹo Euler: Gọi $c_n(k)$ là số nghiệm của phương trình $(*)$. Xét tích của $n$ tổng vô hạn:

$$(1 + x + x^2 + \dots)(1 + x + x^2 + \dots)\dots(1 + x + x^2 + \dots) = (1 + x + x^2 + \dots)^n.$$

Ta nhận xét rằng nếu khai triển tích trên thành chuỗi lũy thừa của $x$:

$$(1 + x + x^2 + \dots)^n = c_0 + c_1 x + \dots + c_k x^k + \dots$$

thì $c_k = c_n(k)$ (Vì sao? Hãy thử giải thích). Nhưng

$$(1 + x + x^2 + \dots)^n = (1 - x)^{-n} = 1 + nx + \dots + n(n + 1)\dots(n + k - 1)\frac{x^k}{k!} + \dots$$

Suy ra $c_n(k) = \dfrac{n(n + 1)\dots(n + k - 1)}{k!} = C_{n + k - 1}^k$.

### 4. $C = 55252$. Kết thúc lời giải thứ nhất

Quay trở lại bài toán. Nhắc lại, ta cần tìm $c_k$ là số nghiệm của bài toán sau: *Tìm số nghiệm nguyên của phương trình $x_1 + x_2 + x_3 = k$ thỏa mãn điều kiện $0 \le x_1, x_2, x_3 \le 9$.*

Rõ ràng, với $k \le 9$ thì điều kiện $x_i \le 9$ hiển nhiên được thỏa mãn, do đó $c_k = S(3, k) = C_{k + 2}^2 = \dfrac{(k + 1)(k + 2)}{2}$. Khi $k > 9$, $c_k < S(3, k)$ vì có một số nghiệm của bài toán chia kẹo không thỏa mãn điều kiện $x_i \le 9$. Để tính $c_k$, ta cần tìm số các nghiệm "không hợp lệ" này.

- Với $k = 10$, nghiệm không hợp lệ là nghiệm có $x_i = 10$ với $i$ nào đó. Rõ ràng chỉ có ba nghiệm như thế là $(10, 0, 0), (0, 10, 0)$ và $(0, 0, 10)$. Vậy $c_{10} = S(3, 10) - 3$.
- Với $k = 11$, có $9$ nghiệm không hợp lệ gồm $(11, 0, 0)$, $(10, 1, 0)$, $(10, 0, 1)$, $(0, 11, 0)$, $(0, 10, 1)$, $(1, 10, 0)$, $(0, 0, 11)$, $(0, 1, 10)$, $(1, 0, 10)$.

Nhận xét rằng với $k < 20$ thì sự không hợp lệ chỉ có thể xảy ra ở một $x_i$. Ta chỉ cần xét số nghiệm với $x_1 > 9$, sau đó nhân $3$ thì được số nghiệm không hợp lệ. Số nghiệm nguyên của phương trình $x_1 + x_2 + x_3 = k$ với $x_1 > 9, x_2, x_3 \ge 0$ lại chính là số nghiệm nguyên của phương trình $y_1 + x_2 + x_3 = k - 10$ với $y_1, x_2, x_3 \ge 0$ (đặt $y_1 = x_1 - 10$), do đó số nghiệm không hợp lệ bằng:

$$3S(3, k - 10) = 3C_{k - 8}^2 = \frac{3(k - 8)(k - 9)}{2}.$$

Và như thế $c_k = S(3, k) - 3S(3, k - 10)$.

Khi $k \ge 20$ thì sự không hợp lệ có thể xảy ra đồng thời ở hai vị trí và vì vậy khi ta trừ đi các nghiệm không hợp lệ, có một số nghiệm sẽ bị trừ đi hai lần (ví dụ, khi $k = 20$ thì nghiệm $(10, 10, 0)$ bị trừ đi hai lần!). Ta cần đếm số các nghiệm bị trừ "nhầm" như thế để bù lại. Với $k = 20$, có $3$ nghiệm "nhầm" là $(10, 10, 0), (0, 10, 10)$ và $(10, 0, 10)$. Vậy $c_{20} = S(3, 20) - 3S(3, 10) + 3$.

Tổng quát, số nghiệm nguyên của $x_1 + x_2 + x_3 = k$ với $x_1 > 9, x_2 > 9, x_3 \ge 0$ chính là số nghiệm nguyên không âm của $y_1 + y_2 + x_3 = k - 20$ và bằng $S(3, k - 20) = C_{k - 18}^2$. Vậy với $k \ge 20$ ta có:

$$c_k = S(3, k) - 3S(3, k - 10) + 3S(3, k - 20).$$

Sử dụng các công thức trên ta lần lượt tìm được: $c_0 = 1, c_1 = 3, c_2 = 6, c_3 = 10, c_4 = 15, c_5 = 21, c_6 = 28, c_7 = 36, c_8 = 45, c_9 = 55, c_{10} = 63, c_{11} = 69, c_{12} = 73, c_{13} = 75, c_{14} = 75, c_{15} = 73, c_{16} = 69, c_{17} = 63, c_{18} = 55, c_{19} = 45, c_{20} = 36, c_{21} = 28, c_{22} = 21, c_{23} = 15, c_{24} = 10, c_{25} = 6, c_{26} = 3, c_{27} = 1$. Từ đó tính được $C = 55252$ và xác suất mua được vé hạnh phúc là $\approx 0{,}055$, tức là khoảng $\dfrac{1}{18}$.

### 5. Những nhận xét tiếp theo

Nhìn vào giá trị của các $c_i$, bằng mắt thường chúng ta cũng có thể nhận thấy là $c_0 = c_{27}, c_1 = c_{26}, c_2 = c_{25}, \dots$ Ta dự đoán $c_k = c_{27 - k}$ và tìm được một chứng minh tổ hợp đẹp mắt cho kết quả này.

**Mệnh đề 1.** *Với mọi $0 \le k \le 27$ ta có $c_k = c_{27 - k}$.*

*Chứng minh.* Giả sử $x_1, x_2, x_3$ với $0 \le x_i \le 9$ là nghiệm của phương trình $x_1 + x_2 + x_3 = k$ thì $y_i = 9 - x_i$ cũng thỏa mãn điều kiện $0 \le y_i \le 9$ ($i = 1, 2, 3$) và là nghiệm của phương trình $y_1 + y_2 + y_3 = 27 - k$. Dễ thấy tương ứng này là tương ứng $1\text{–}1$, từ đó suy ra đpcm.

Với nhận xét này, chúng ta giảm được một nửa số lượng tính toán. Tuy nhiên, điều quan trọng hơn cả là từ ý tưởng chứng minh mệnh đề 1, ta tìm ra một lời giải tuyệt đẹp cho bài toán về những chiếc vé hạnh phúc.

**Mệnh đề 2.** *Số nghiệm nguyên của phương trình*

$$a_1 + a_2 + a_3 = a_4 + a_5 + a_6, \qquad 0 \le a_i \le 9, \; i = 1, 2, \dots, 6 \qquad (1)$$

*bằng số nghiệm nguyên của phương trình*

$$a_1 + a_2 + a_3 + a_4 + a_5 + a_6 = 27, \qquad 0 \le a_i \le 9, \; i = 1, 2, \dots, 6 \qquad (2).$$

*Chứng minh.* Song ánh $(a_1, a_2, a_3, a_4, a_5, a_6) \mapsto (a_1, a_2, a_3, 9 - a_4, 9 - a_5, 9 - a_6)$ từ tập nghiệm của (1) vào tập nghiệm của (2) chứng minh mệnh đề của chúng ta.

Từ mệnh đề này, suy ra số vé hạnh phúc bằng số nghiệm của (2) và lí luận tương tự như trong phần tìm $c_k$, ta tìm được:

$$C = S(6, 27) - 6S(6, 17) + 15S(6, 7) = C_{32}^5 - 6C_{22}^5 + 15C_{12}^5 = 55252.$$

Như vậy bài toán đã được giải quyết hoàn toàn, một cách ngắn gọn và đẹp. Phương pháp trên vẫn có thể tiếp tục áp dụng cho các trường hợp vé là một số có $2n$ chữ số viết trong một hệ đếm cơ số $q$ bất kì.
