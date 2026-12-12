---
layout: thtt_article
title: "Sử dụng GeoGebra để phân tích số dạng 10...01 ra thừa số nguyên tố"
slug: "07-su-dung-geogebra-de-phan-tich-so-dang-1001-ra-thua-so-nguyen-to"
section: "Bạn đọc tìm tòi"
author: "Nguyễn Thị Hồng Hạnh (GV THPT Quang Trung, Thanh Xuân, Hà Nội), Đỗ An Khánh (GV THPT Trần Đại Nghĩa, Chương Mỹ, Hà Nội), Bùi Thị Hằng Mơ (GV TTGDTX Tin học - Ngoại ngữ tỉnh Ninh Bình), Tạ Duy Phượng (Viện Toán học)"
issue: 517
month: 7
year: 2020
magazine_pages: "15–21"
pages: "15–21"
lang: vi
permalink: /thtt/517/07-su-dung-geogebra-de-phan-tich-so-dang-1001-ra-thua-so-nguyen-to/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/517/photos/sec-ban-doc-tim-toi.webp' | relative_url }}" alt="Chuyên mục Bạn đọc tìm tòi">
</figure>

**1. Dẫn nhập.** Trong *Toán học và Tuổi trẻ* số 28 (tháng 1-1967, trang 15), cố Giáo sư Lại Đức Thịnh đã viết: *"Số nguyên tố dạng $100\dots 001$ gồm bao nhiêu chữ số $0$, là một bài toán chưa giải được"*. Theo tìm hiểu của chúng tôi, hơn 50 năm nay chưa có phản hồi nào trên *Toán học và Tuổi trẻ* về câu hỏi này, có lẽ cũng vì không ai đủ sức (bằng tay) để phân tích các số dạng $10\dots 01$ với $n$ (đủ lớn) số $0$, ra thừa số nguyên tố.

Bài viết này trình bày cách sử dụng *GeoGebra* như một *công cụ thí nghiệm* trong phân tích số $10\dots 01$ ra thừa số nguyên tố, và góp phần trả lời câu hỏi trên, trừ một trường hợp cuối cùng.

**2. Giới thiệu về *GeoGebra*.** *GeoGebra* là một công cụ hữu ích trong dạy và học theo chương trình và sách giáo khoa mới. Bạn đọc có thể tìm hiểu cài đặt và sử dụng *GeoGebra* theo [1].

**3. Sử dụng *GeoGebra* trong phân tích số tự nhiên ra thừa số nguyên tố.** Một số tự nhiên lớn hơn $1$ chỉ chia hết cho $1$ và chính nó được gọi là *số nguyên tố*. Với những số lớn, thuật toán Euclid (và các thuật toán khác) ở thời điểm hiện nay chưa thể cho kết quả trong thời gian thực (thời gian đủ ngắn). Vì vậy, việc phân tích một số ra thừa số nguyên tố vẫn còn là bài toán rất khó, ngay cả với hệ thống máy tính song song cỡ lớn và các phần mềm chuyên dụng.

Mặt khác, với phần mềm thương mại *Maple* hoặc phần mềm free (lấy tự do trên mạng) *GeoGebra*, có thể phân tích được số tự nhiên bất kì với khoảng 30 chữ số chỉ trong vài giây.

Để phân tích một số ra thừa số nguyên tố nhờ *GeoGebra*, ta mở *GeoGebra*, chọn **CAS** (Computer Algebra System – hệ tính toán đại số). Sau đó chỉ cần khai báo duy nhất một lệnh *phân tích một số nguyên ra thừa số* **`IFactor()`**, với số cần phân tích được khai báo trong ngoặc, thí dụ, số dạng $10\dots 01$, máy sẽ cho ra ngay kết quả như trong Bảng 1.

**Bảng 1:** *Phân tích các số dạng $10^{n+1} + 1$ với $n = 2, \dots, 49$ chữ số $0$ ra thừa số nguyên tố.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/517/photos/geogebra-bang1-a.webp' | relative_url }}" alt="Bảng 1 GeoGebra: IFactor(10^3+1) đến IFactor(10^10+1)">
  <figcaption>Bảng 1 (phần 1): Phân tích $10^3+1$ đến $10^{10}+1$ trong GeoGebra CAS</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/517/photos/geogebra-bang1-b.webp' | relative_url }}" alt="Bảng 1 GeoGebra: IFactor(10^11+1) đến IFactor(10^30+1)">
  <figcaption>Bảng 1 (phần 2): Phân tích $10^{11}+1$ đến $10^{30}+1$</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/517/photos/geogebra-bang1-c.webp' | relative_url }}" alt="Bảng 1 GeoGebra: IFactor(10^31+1) đến IFactor(10^50+1)">
  <figcaption>Bảng 1 (phần 3): Phân tích $10^{31}+1$ đến $10^{50}+1$</figcaption>
</figure>

Quan sát Bảng 1, ta rút ra qui luật sau:

**Khẳng định 1.** *Các số dạng $N_n := 100\dots 001$ với $n = 2k$ chữ số $0$ chia hết cho $11$.*

**Nhận xét 1.** Với $k = 0$ thì $11$ là số nguyên tố.

**Chứng minh 1.** Làm phép nhân trực tiếp ta được (với $k - 1$ cặp số $90$):
$$1\underbrace{00\dots 00}_{2k}1 = 9090\dots 9091 \times 11.$$

**Chứng minh 2.** Ta có:
$$1\underbrace{00\dots 00}_{2k}1 = 10^{2k+1} + 1 = (10 + 1)(10^{2k} - 10^{2k-1} + 10^{2k-2} - \dots + 1) = 11 \cdot (10^{2k} - 10^{2k-1} + 10^{2k-2} - \dots + 1).$$

Như vậy, câu hỏi của cố Giáo sư Lại Đức Thịnh *đã được trả lời một nửa*. Có thể thấy rõ hơn trong Phụ lục 1 dưới đây.

**Phụ lục 1:**
- $1001 = 10^3 + 1 = 11 \times 91$;
- $100001 = 10^5 + 1 = 11 \times 9091$;
- $10000001 = 10^7 + 1 = 11 \times 909091$;
- $1000000001 = 10^9 + 1 = 11 \times 90909091$;
- $10^{11} + 1 = 11 \times 9090909091$;
- $10^{13} + 1 = 11 \times 909090909091$;
- $10^{15} + 1 = 11 \times 90909090909091$;
- $10^{17} + 1 = 11 \times 9090909090909091$;
- $\dots$ (tương tự cho $10^{19}+1, 10^{21}+1, \dots, 10^{49}+1$, mỗi thương gồm các cặp $90$ liên tiếp và tận cùng là $91$).

**Áp dụng.** Mặc dù với $n$ đủ lớn, thí dụ, với $n = 36, 40, 42, 46, 50$, *GeoGebra* không thể phân tích được các số đó ra thừa số (*GeoGebra* cho dấu `?`, xem Bảng 1). Nhưng ta vẫn khẳng định được nó chia hết cho $11$. Ta có thể kiểm tra điều này nhờ *GeoGebra* bằng phép chia (sử dụng lệnh chia `/`): `(10^37+1)/11`, `(10^41+1)/11`, `(10^43+1)/11`, `(10^47+1)/11`, `(10^51+1)/11` đều cho thương nguyên có dạng $9090\dots 9091$.

Vậy chỉ còn chưa biết các số dạng $N_{2k+1}$ có là số nguyên tố hay không.

Quan sát Bảng 1 ta đi đến:

**Khẳng định 2.** *Các số dạng $N_n := 10\dots 01$ với $n = 4k + 1$ chữ số $0$ chia hết cho $101$.*

**Nhận xét 2.** Với $k = 0$ thì $101$ là số nguyên tố.

**Chứng minh 1.** Phép nhân trực tiếp cho:
$$1\underbrace{00\dots 00}_{4k+1}1 = 99009900\dots 99009901 \times 101$$
với $k - 1$ bộ bốn $9900$ và một bộ $9901$ ở cuối.

**Chứng minh 2.** Ta có:
$$1\underbrace{00\dots 00}_{4k+1}1 = 10^{4k+2} + 1 = (10^2 + 1)(10^{4k} - 10^{4k-2} + 10^{4k-4} - \dots - 10^2 + 1) = 101 \times 99009900\dots 99009901.$$

Các số lẻ $n = 2k + 1$ chỉ có thể là $n = 4k_1 + 1$ (khi $k = 2k_1$), hoặc $n = 4k_1 + 3$ ($k = 2k_1 + 1$). Ta đã thấy rằng, nếu $n = 4k_1 + 1$ thì $N_n$ chia hết cho $101$. Vậy câu hỏi của Giáo sư Lại Đức Thịnh *đã được trả lời thêm một phần tư* (tổng cộng đã bằng $3/4$). Chỉ còn các số dạng $n = 4k_1 + 3$. Có thể thấy rõ hơn trong Phụ lục 2 dưới đây.

**Phụ lục 2:**
- $10^6 + 1 = 101 \times 9901$;
- $10^{10} + 1 = 101 \times 99009901$;
- $10^{14} + 1 = 101 \times 990099009901$;
- $10^{18} + 1 = 101 \times 9900990099009901$;
- $\dots$ (tương tự cho $10^{22}+1, 10^{26}+1, 10^{30}+1, 10^{34}+1, 10^{42}+1, 10^{50}+1$).

**Áp dụng.** Mặc dù *GeoGebra* không phân tích được $N_{37}, N_{45}$ ra thừa số (xem Bảng 1), nhưng $n = 37 = 4 \times 9 + 1$ và $n = 45 = 4 \times 11 + 1$ nên ta khẳng định $N_{37}, N_{45}$ chia hết cho $101$. Kiểm tra `(10^38+1)/101` và `(10^46+1)/101` đều cho thương nguyên có dạng $9900\dots 9901$.

Quan sát tiếp Bảng 1, ta thấy nếu $n = 8k + 3$ thì $N_n$ chia hết cho $10001 = 73 \times 137$. Ta có:

**Khẳng định 3.** *Các số dạng $N_n := 100\dots 001$ với $n = 8k + 3$ chữ số $0$ chia hết cho $10001$.*

**Nhận xét 3.** Với $k = 0$ thì $10001 = 73 \times 137$ là hợp số.

**Chứng minh 1.** Phép nhân trực tiếp cho:
$$1\underbrace{00\dots 00}_{8k+3}1 = 9999000099990000\dots 9999000099990001 \times 10001.$$

**Chứng minh 2.** Ta có:
$$1\underbrace{00\dots 00}_{8k+3}1 = 10^{8k+4} + 1 = (10^4 + 1)(10^{8k} - 10^{8k-4} + 10^{8k-8} - \dots - 10^4 + 1) = 10001 \times 99990000\dots 99990001.$$

Các số lẻ $n = 4k + 3$ chỉ có thể là $n = 8k_1 + 3$ (khi $k = 2k_1$) hoặc $n = 8k_1 + 7$ (khi $k = 2k_1 + 1$). Vậy chỉ còn trường hợp $n = 8k_1 + 7$ là chưa có câu trả lời, nói cách khác, câu hỏi của Giáo sư Lại Đức Thịnh *đã được trả lời thêm một phần tám* (tổng cộng bằng $7/8$).

**Phụ lục 3:**
- $10^{12} + 1 = 10001 \times 99990001$;
- $10^{20} + 1 = 10001 \times 9999000099990001$;
- $10^{28} + 1 = 10001 \times 999900009999000099990001$;
- $10^{36} + 1 = 10001 \times 99990000999900009999000099990001$;
- $10^{44} + 1 = 10001 \times 9999000099990000999900009999000099990001$.

Quan sát tiếp Bảng 1, ta có thể nhận thấy nếu $n = 16k + 7$ thì $N_n$ chia hết cho số $100000001 = 17 \times 5882353$. Ta có:

**Khẳng định 4.** *Các số dạng $N_n := 100\dots 001$ với $n = 16k + 7$ chữ số $0$ chia hết cho $100000001$.*

**Nhận xét 4.** Với $k = 0$ thì $100000001 = 17 \times 5882353$ là hợp số.

**Chứng minh 1.** Phép nhân trực tiếp cho:
$$1\underbrace{00\dots 00}_{16k+7}1 = 100000001 \times 9999999900000000\dots 9999999900000001$$
với $k - 1$ bộ $16$ số $9999999900000000$ và một bộ số $9999999900000001$ ở cuối.

**Chứng minh 2.** Ta có:
$$1\underbrace{00\dots 00}_{16k+7}1 = 10^{16k+8} + 1 = (10^8 + 1)(10^{16k} - 10^{16k-8} + \dots - 10^8 + 1) = 100000001 \times 9999999900000000\dots 9999999900000001.$$

**Phụ lục 4:**
- $10^{24} + 1 = 100000001 \times 9999999900000001$;
- $10^{40} + 1 = 100000001 \times 99999999000000009999999900000001$.

Vì $n = 8k + 7$ chỉ có thể là $n = 16k_1 + 7$ (khi $k = 2k_1$) hoặc $n = 16k_1 + 15$ (khi $k = 2k_1 + 1$) nên chỉ còn các số với $n = 16k_1 + 15$ là chưa biết.

Tổng quát hóa từ bốn khẳng định trên, ta đi đến:

**Định lí 1.** *Các số $N_n$, $n = 2^p k + 2^{p-1} - 1$, chia hết cho $10\dots 01$ với $2^{p-1} - 1$ số $0$, với $p = 1, 2, \dots$*

**Chứng minh 1.** Nhân trực tiếp ta được:
$$1\underbrace{00\dots 00}_{2^p k + 2^{p-1} - 1}1 = 1\underbrace{0\dots 0}_{2^{p-1} - 1}1 \times \underbrace{\underbrace{9\dots 9}_{2^{p-1}}\underbrace{0\dots 0}_{2^{p-1}}\dots \underbrace{9\dots 9}_{2^{p-1}}\underbrace{0\dots 0}_{2^{p-1}}}_{k-1}\underbrace{9\dots 9}_{2^{p-1}}\underbrace{0\dots 0}_{2^{p-1}-1}1.$$

**Chứng minh 2.** Ta có:
$$\begin{aligned}
1\underbrace{00\dots 00}_{2^p k + 2^{p-1} - 1}1 &= 10^{2^p k + 2^{p-1}} + 1 \\
&= (10^{2^{p-1}} + 1)\left(10^{2^p k} - 10^{2^p k - 2^{p-1}} + 10^{2^p k - 2 \cdot 2^{p-1}} - 10^{2^p k - 3 \cdot 2^{p-1}} \dots + 1\right) \\
&= 1\underbrace{00\dots 0}_{2^{p-1}-1}1 \times \underbrace{\underbrace{9\dots 9}_{2^{p-1}}\underbrace{0\dots 0}_{2^{p-1}}\dots \underbrace{9\dots 9}_{2^{p-1}}\underbrace{0\dots 0}_{2^{p-1}}}_{k-1}\underbrace{9\dots 9}_{2^{p-1}}\underbrace{0\dots 0}_{2^{p-1}-1}1.
\end{aligned}$$

Từ Định lí 1, cho $p = 1, 2, 3, 4$ ta có các Khẳng định 1, 2, 3, 4. Như vậy, ta đã khẳng định được rằng, hầu hết các số dạng $100\dots 001$ là hợp số. Cứ mỗi lần cho $p$ thay đổi, $p = 1, 2, \dots$, ta lại chứng minh được một nửa số còn lại là hợp số và chỉ còn một nửa số còn lại là chưa kiểm tra được. Nhưng
$$\frac{1}{2} + \frac{1}{4} + \frac{1}{8} + \dots = \frac{1}{2}\left(1 + \frac{1}{2} + \frac{1}{4} + \dots\right) = 1.$$
Điều này dẫn tới dự đoán, ta đã vét sạch tất cả các số tự nhiên. Để chứng minh chặt chẽ điều này, ta phải chứng minh mệnh đề sau.

**Mệnh đề 1.** *Mọi số tự nhiên $n$ đều có dạng*
$$n = 2^p k + 2^{p-1} - 1. \quad (1)$$

**Chứng minh.** Giả sử $n$ chạy trên khoảng $[2^q, 2^{q+1})$, tức là $2^q \le n < 2^{q+1}$, với $q = 0, 1, 2, \dots$

Biểu diễn $n = 2m - 1$ trong hệ đếm cơ số $2$ ta được $n = 2^q + a_1 2^{q-1} + \dots + a_p 2^p + a_{p-1} 2^{p-1} - 1$, trong đó $a_i = 0$ hoặc $a_i = 1$ và $a_{p-1} = 1$ là hệ số cuối cùng khác $0$ trong biểu diễn cơ số $2$ của $n$. Ta có:
$$n = 2^q + a_1 2^{q-1} + \dots + a_p 2^p + 2^{p-1} - 1 = 2^{p-1}(2^{q-p+1} + a_1 2^{q-p} + \dots + a_p 2^{p-q+1}) + 2^{p-1} - 1 = 2^p k + 2^{p-1} - 1.$$

Vì $[1, +\infty) = \bigcup_{q=0, q \in \mathbb{N}}^{\infty} [2^q, 2^{q+1})$, nên cho $q$ lần lượt chạy trên tập các số tự nhiên, $q = 0, 1, 2, \dots$ thì số tự nhiên lẻ $n$ chạy trên toàn bộ tập các số lẻ và có biểu diễn dưới dạng (1). Nhận xét rằng nếu $n = 2k$ thì $n$ có dạng trên với $p = 1$. Mệnh đề 1 được chứng minh.

Như vậy, chỉ còn lại trường hợp: *Các số dạng $10\dots 01$ với $2^p - 1$ số $0$, $p = 2, 3, \dots$ có là số nguyên tố không?*

Sau khi phân tích, bằng con đường ngắn gọn hơn, Đỗ An Khánh cũng đã đi đến Định lí 1 bằng cách chứng minh Mệnh đề sau đây.

**Mệnh đề 2.** *Nếu $n \neq 2^p - 1$ với $p = 2, \dots$ thì mọi số dạng $10\dots 01$ với $n$ số $0$ là hợp số.*

**Chứng minh.** Ta có $1\underbrace{00\dots 00}_{n}1 = 10^{n+1} + 1$.

- **Khả năng 1.** Nếu $n$ là chẵn ($n = 2k$) thì
$$1\underbrace{0\dots 0}_{2k}1 = 10^{2k+1} + 1 = (10 + 1)(10^{2k} - 10^{2k-1} + 10^{2k-2} - \dots - 10 + 1)$$
nên $1\underbrace{00\dots 00}_{2k}1$ chia hết cho $11$, do đó là hợp số.
- **Khả năng 2.** Nếu $n$ là lẻ ($n = 2k + 1$) thì $n + 1$ là chẵn và $n + 1 = 2^m q = pq$, trong đó $q$ là một số lẻ. Khi ấy
$$1\underbrace{0\dots 0}_{n}1 = 10^{n+1} + 1 = 10^{pq} + 1 = (10^p)^q + 1 = (10^p + 1)\left((10^p)^{q-1} - (10^p)^{q-2} + (10^p)^{q-3} - \dots + 1\right).$$
Vậy nếu $n + 1 = 2^m q = pq$ với $q$ là số lẻ thì $1\underbrace{0\dots 0}_{n}1 = 10^{n+1} + 1 = 10^{pq} + 1$ chia hết cho $10^p + 1$ và do đó nó là hợp số.

Vậy chỉ còn chưa biết bản thân số $1\underbrace{0\dots 0}_{n}1$ với $n = 2^p - 1$ với $p = 2, 3, \dots$ có là hợp số hay không. Ta có (chứng minh xem *Toán học và Tuổi trẻ*, số 120, tháng 4-1981, Bài 2/116):

**Mệnh đề 3.** *Số $1\underbrace{0\dots 0}_{2^p - 1}1$ nếu có ước khác nó thì các ước đó chỉ có thể có dạng $2^{p+1} k + 1$.*

**Thí dụ.**
- Với $p = 2$: $10001 = 73 \times 137$ hay $10^{2^2} + 1 = (2^3 \cdot 9 + 1) \times (2^3 \cdot 17 + 1)$;
- Với $p = 3$: $100000001 = 17 \times 5882353$ hay $10^{2^3} + 1 = (2^4 \cdot 1 + 1) \times (2^4 \cdot 36747 + 1)$;
- Với $p = 4$: $10^{2^4} + 1 = 353 \times 449 \times 641 \times 1409 \times 69857 = (2^5 \cdot 11 + 1) \times (2^5 \cdot 14 + 1) \times (2^5 \cdot 20 + 1) \times (2^5 \cdot 44 + 1) \times (2^5 \cdot 2183 + 1)$;
- Với $p = 5$: $10^{2^5} + 1 = 19841 \times 976193 \times 6187457 \times 834427406578561 = (2^6 \cdot 310 + 1) \times (2^6 \cdot 15253 + 1) \times (2^6 \cdot 96679 + 1) \times (2^6 \cdot 13037928227790 + 1)$.

Tuy ta đã biết chỉ có hai trường hợp $11 = 10^{2^0} + 1$ và $101 = 10^{2^1} + 1$ là các số nguyên tố, ta vẫn chưa thể khẳng định tất cả các số dạng $10^{2^p} + 1$ là hợp số. *GeoGebra* không thể phân tích tiếp được các số dạng $10^{2^p} + 1$ ra thừa số nguyên tố, nhưng nó có thể khẳng định các số dạng này là hợp số với $p = 6, 7, \dots, 12$. Sử dụng lệnh **`IsPrime`** (*có phải là số nguyên tố?*) *GeoGebra* sẽ trả lời: **`false`** (sai, nghĩa là số cần kiểm tra là hợp số). Để làm điều này, *GeoGebra* chỉ cần tìm một ước số của số đã cho, chứ không cần phân tích ra thừa số (tìm hết tất cả các ước số), do đó dễ trả lời hơn:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/517/photos/geogebra-isprime.webp' | relative_url }}" alt="Kiểm tra IsPrime(10^(2^p)+1) trong GeoGebra cho p = 6 đến 12">
  <figcaption>Kết quả lệnh IsPrime trên GeoGebra cho $p = 6, 7, \dots, 12$</figcaption>
</figure>

Tuy nhiên, với $p = 13$, *GeoGebra* trả lời: `IsPrime(10^2^13+1)` $\to$ *Calculation took too long and was aborted* (*Tính toán quá lâu nên hủy, nghĩa là máy không trả lời được đây là số nguyên tố hay không*).

**Vĩ thanh 1.** Bài toán phân tích số dạng $100\dots 001$ ra thừa số nguyên tố liên quan đến bài toán sau đây: *Tìm số nguyên tố $p$ có tổng các chữ số của nó là một số nguyên tố $q$ mà tổng các chữ số của $q$ là $2$.*

*Lời giải.* Vì $q = 2$ nên $p$ chỉ có thể có dạng $10\dots 01$. Nếu $q$ là số nguyên tố khác $2$ mà tổng các chữ số của nó là $2$ thì nó phải có dạng $10\dots 01$. Thí dụ: $11, 101$. Dẫn đến bài toán: *Có bao nhiêu số nguyên tố dạng $10\dots 01$?* – hiện nay có lẽ chưa có câu trả lời (xem Lại Đức Thịnh, *Toán học và Tuổi trẻ* số 28, tháng 1-1967, trang 15).

**Vĩ thanh 2.** Để tìm câu trả lời cho câu hỏi của cố Giáo sư Lại Đức Thịnh, thực ra chỉ cần chứng minh Mệnh đề 2. Tuy nhiên, trong bài báo này, chúng tôi muốn trình bày *con đường đi đến lời giải*, cũng khá vất vả và công phu, và phải dùng đến *công cụ thí nghiệm* là *GeoGebra*, rồi mới đi đến được chứng minh toán học. Đồng thời, qua bài viết, chúng tôi cũng muốn gợi ý bạn đọc sử dụng *GeoGebra* trong dạy và học toán, thậm chí trong giải quyết các giả thuyết toán học. Một câu hỏi tuy nhỏ, phát biểu đơn giản, nhưng tồn tại 50 năm (và bây giờ cũng vẫn chưa giải quyết trọn vẹn), có lẽ cũng đáng được trao đổi trên *Toán học và Tuổi trẻ*. Tất nhiên, không loại trừ khả năng đã có chứng minh hoặc phản ví dụ là có số dạng $10^{2^p} + 1$ với $p \neq 0;\; p \neq 1$ và $p$ đủ lớn ($p > 12$), là số nguyên tố, mà chúng tôi chưa biết.

**Vĩ thanh 3.** Cuối cùng, chúng tôi nêu thêm một thí dụ chứng tỏ khả năng giải quyết vấn đề của *GeoGebra* trong *Phân tích số tự nhiên ra thừa số nguyên tố*.

*Thí dụ.* Phân tích các số sau ra thừa số nguyên tố:
- $3 \times 5 \times 7 \times 11 \times 13 \times 17 \times 19 - 2$;
- $3 \times 5 \times 7 \times 11 \times 13 \times 17 \times 19 \times 23 - 2$;
- và $3 \times 5 \times 7 \times 11 \times 13 \times 17 \times 19 \times 23 \times 29 - 2$.

Sử dụng *GeoGebra* ta được:
- `IFactor(3*5*7*11*13*17*19 - 2)` $\to 4849843$;
- `IFactor(3*5*7*11*13*17*19*23 - 2)` $\to 111546433$;
- `IFactor(3*5*7*11*13*17*19*23*29 - 2)` $\to 43 \cdot 167 \cdot 450473$.

Thí dụ này liên quan đến câu hỏi: *Các số dạng $A_n = p_1 p_2 \dots p_n - 2$ (hiệu của tích các số nguyên tố lẻ liên tiếp và $2$), trong đó $p_k$ là số nguyên tố lẻ thứ $k$, có là số nguyên tố với mọi $n$?*

Trong [2a], in lại trong [2b], cố Giáo sư Lại Đức Thịnh viết: *Bằng cách thử, ta thấy rằng các số $A_3, A_4, A_5, A_6, A_7$ đều là số nguyên tố. Có lẽ thử với một vài giá trị nữa của $n$, ta sẽ tìm được một hợp số. Tuy nhiên muốn kiểm tra $A_8$ cần làm $300$ phép chia và kiểm tra $A_9$ cần $1300$ phép chia, tức là mất vài buổi làm tính.*

Dùng *GeoGebra*, như trên ta thấy $A_8, A_9$ là số nguyên tố, nhưng $A_{10}$ là hợp số. Hơn nữa, với *GeoGebra*, chỉ mất vài phút sử dụng lệnh **`IFactor`** để kiểm tra, thì: trong $21$ số đầu, các số $A_3, A_4, A_5, A_6, A_7, A_8, A_9, A_{11}, A_{13}, A_{16}, A_{20}$ là các số nguyên tố, các $A_n$ còn lại là hợp số.

### Tài liệu dẫn

- [1] Bùi Việt Hà, *Hướng dẫn sử dụng nhanh Geogebra*, School@net.
- [2a] Lại Đức Thịnh, *Nói chuyện về số nguyên tố*, Tạp chí *Toán học và Tuổi trẻ*, số 7-1966.
- [2b] *Tuyển tập 30 năm Tạp chí Toán học và Tuổi trẻ*, Nhà xuất bản Giáo dục, 1997, trang 343.
