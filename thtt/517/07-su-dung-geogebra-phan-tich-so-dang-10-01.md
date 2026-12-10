---
layout: thtt_article
title: "Sử dụng GeoGebra để phân tích số dạng 10...01 ra thừa số nguyên tố"
slug: "07-su-dung-geogebra-phan-tich-so-dang-10-01"
section: "Bạn đọc tìm tòi"
author: "Nguyễn Thị Hồng Hạnh (GV THPT Quang Dũng, Thanh Oai, Hà Nội), Đỗ An Khánh (GV THPT Trần Đại Nghĩa, Chương Mỹ, Hà Nội), Bùi Thị Hằng Mơ (GV TTGDTX Tin học - Ngoại ngữ tỉnh Ninh Bình), Tạ Duy Phượng (Viện Toán học)"
issue: 517
month: 7
year: 2020
magazine_pages: "15–21"
lang: vi
permalink: /thtt/517/07-su-dung-geogebra-phan-tich-so-dang-10-01/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/517/photos/sec-ban-doc-tim-toi.webp' | relative_url }}" alt="Chuyên mục Bạn đọc tìm tòi">
</figure>

## 1. Dẫn nhập

Trong *Toán học và Tuổi trẻ* số 28 (tháng 1-1967, trang 15), cố Giáo sư Lại Đức Thịnh đã viết: *"Số nguyên tố dạng $100\dots 001$ gồm bao nhiêu chữ số $0$, là một bài toán chưa giải được"*. Theo tìm hiểu của chúng tôi, hơn $50$ năm nay chưa có phản hồi nào trên *Toán học và Tuổi trẻ* về câu hỏi này, có lẽ cũng vì không ai đủ sức (bằng tay) để phân tích các số dạng $10\dots 01$ với $n$ (đủ lớn) số $0$, ra thừa số nguyên tố.

Bài viết này trình bày cách sử dụng *GeoGebra* như một *công cụ thí nghiệm* trong phân tích số $10\dots 01$ ra thừa số nguyên tố, và góp phần trả lời câu hỏi trên, trừ một trường hợp cuối cùng.

## 2. Giới thiệu về GeoGebra

*GeoGebra* là một công cụ hữu ích trong dạy và học theo chương trình và sách giáo khoa mới. Bạn đọc có thể tìm hiểu cài đặt và sử dụng *GeoGebra* theo [1].

## 3. Sử dụng GeoGebra trong phân tích số tự nhiên ra thừa số nguyên tố

Một số tự nhiên lớn hơn $1$ chỉ chia hết cho $1$ và chính nó được gọi là *số nguyên tố*. Với những số lớn, thuật toán Euclid (và các thuật toán khác) ở thời điểm hiện nay chưa thể cho kết quả trong thời gian thực (thời gian đủ ngắn). Vì vậy, việc phân tích một số ra thừa số nguyên tố vẫn còn là bài toán rất khó, ngay cả với hệ thống máy tính song song cỡ lớn và các phần mềm chuyên dụng. Mặt khác, với phần mềm thương mại *Maple* hoặc phần mềm free (lấy tự do trên mạng) *GeoGebra*, có thể phân tích được số tự nhiên bất kì với khoảng $30$ chữ số chỉ trong vài giây.

Để phân tích một số ra thừa số nguyên tố nhờ *GeoGebra*, ta mở *GeoGebra*, chọn CAS (Computer Algebra System – hệ tính toán đại số). Sau đó chỉ cần khai báo duy nhất một lệnh *phân tích một số nguyên ra thừa số* `IFactor()`, với số cần phân tích được khai báo trong ngoặc, thí dụ, số dạng $10\dots 01$, máy sẽ cho ra ngay kết quả như trong Bảng 1.

**Bảng 1:** *Phân tích các số dạng $10^{n+1} + 1$ với $n = 2, \dots, 49$ chữ số $0$ ra thừa số nguyên tố bằng lệnh `IFactor()` trong GeoGebra CAS.*

| STT | Lệnh GeoGebra CAS | Kết quả phân tích |
| :---: | :--- | :--- |
| 1 | `IFactor(1001)` | $7 \cdot 11 \cdot 13$ |
| 2 | `IFactor(10001)` | $73 \cdot 137$ |
| 3 | `IFactor(100001)` | $11 \cdot 9091$ |
| 4 | `IFactor(1000001)` | $101 \cdot 9901$ |
| 5 | `IFactor(10^7+1)` | $11 \cdot 909091$ |
| 6 | `IFactor(10^8+1)` | $17 \cdot 5882353$ |
| 7 | `IFactor(10^9+1)` | $7 \cdot 11 \cdot 13 \cdot 19 \cdot 52579$ |
| 8 | `IFactor(10^10+1)` | $101 \cdot 3541 \cdot 27961$ |
| 9 | `IFactor(10^11+1)` | $11^2 \cdot 23 \cdot 4093 \cdot 8779$ |
| 10 | `IFactor(10^12+1)` | $73 \cdot 137 \cdot 99990001$ |
| 11 | `IFactor(10^13+1)` | $11 \cdot 859 \cdot 1058313049$ |
| 12 | `IFactor(10^14+1)` | $29 \cdot 101 \cdot 281 \cdot 121499449$ |
| 13 | `IFactor(10^15+1)` | $7 \cdot 11 \cdot 13 \cdot 211 \cdot 241 \cdot 2161 \cdot 9091$ |
| 14 | `IFactor(10^16+1)` | $353 \cdot 449 \cdot 641 \cdot 1409 \cdot 69857$ |
| 15 | `IFactor(10^17+1)` | $11 \cdot 103 \cdot 4013 \cdot 21993833369$ |
| 16 | `IFactor(10^18+1)` | $101 \cdot 9901 \cdot 999999000001$ |
| 17 | `IFactor(10^19+1)` | $11 \cdot 909090909090909091$ |
| 18 | `IFactor(10^20+1)` | $73 \cdot 137 \cdot 1676321 \cdot 5964848081$ |
| 19 | `IFactor(10^21+1)` | $7^2 \cdot 11 \cdot 13 \cdot 127 \cdot 2689 \cdot 459691 \cdot 909091$ |
| 20 | `IFactor(10^22+1)` | $89 \cdot 101 \cdot 1052788969 \cdot 1056689261$ |
| 21 | `IFactor(10^23+1)` | $11 \cdot 47 \cdot 139 \cdot 2531 \cdot 549797184491917$ |
| 22 | `IFactor(10^24+1)` | $17 \cdot 5882353 \cdot 9999999900000001$ |
| 23 | `IFactor(10^25+1)` | $11 \cdot 251 \cdot 5051 \cdot 9091 \cdot 78875943472201$ |
| 24 | `IFactor(10^26+1)` | $101 \cdot 521 \cdot 1900381976777332243781$ |
| 25 | `IFactor(10^27+1)` | $7 \cdot 11 \cdot 13 \cdot 19 \cdot 52579 \cdot 70541929 \cdot 14175966169$ |
| 26 | `IFactor(10^28+1)` | $73 \cdot 137 \cdot 7841 \cdot 127522001020150503761$ |
| 27 | `IFactor(10^29+1)` | $11 \cdot 59 \cdot 154083204930662557781201849$ |
| 28 | `IFactor(10^30+1)` | $61 \cdot 101 \cdot 3541 \cdot 9901 \cdot 27961 \cdot 4188901 \cdot 39526741$ |
| 29 | `IFactor(10^31+1)` | $11 \cdot 909090909090909090909090909091$ |
| 30 | `IFactor(10^32+1)` | $19841 \cdot 976193 \cdot 6187457 \cdot 834427406578561$ |
| 31 | `IFactor(10^33+1)` | $7 \cdot 11^2 \cdot 13 \cdot 23 \cdot 4093 \cdot 8779 \cdot 599144041 \cdot 183411838171$ |
| 32 | `IFactor(10^34+1)` | $101 \cdot 28559389 \cdot 1491383821 \cdot 2324557465671829$ |
| 33 | `IFactor(10^35+1)` | $11 \cdot 9091 \cdot 909091 \cdot 4147571 \cdot 265212793249617641$ |
| 34 | `IFactor(10^36+1)` | $73 \cdot 137 \cdot 3169 \cdot 98641 \cdot 99990001 \cdot 3199044596370769$ |
| 35 | `IFactor(10^37+1)` | `?` |
| 36 | `IFactor(10^38+1)` | `?` |
| 37 | `IFactor(10^39+1)` | $7 \cdot 11 \cdot 13^2 \cdot 157 \cdot 859 \cdot 6397 \cdot 216451 \cdot 1058313049 \cdot 388847808493$ |
| 38 | `IFactor(10^40+1)` | $17 \cdot 5070721 \cdot 5882353 \cdot 19721061166646717498359681$ |
| 39 | `IFactor(10^41+1)` | `?` |
| 40 | `IFactor(10^42+1)` | $29 \cdot 101 \cdot 281 \cdot 9901 \cdot 226549 \cdot 121499449 \cdot 4458192223320340849$ |
| 41 | `IFactor(10^43+1)` | `?` |
| 42 | `IFactor(10^44+1)` | $73 \cdot 137 \cdot 617 \cdot 16205834846012967584927082656402106953$ |
| 43 | `IFactor(10^45+1)` | $7 \cdot 11 \cdot 13 \cdot 19 \cdot 211 \cdot 241 \cdot 2161 \cdot 9091 \cdot 29611 \cdot 52579 \cdot 3762091 \cdot 8985695684401$ |
| 44 | `IFactor(10^46+1)` | `?` |
| 45 | `IFactor(10^47+1)` | `?` |
| 46 | `IFactor(10^48+1)` | $97 \cdot 353 \cdot 449 \cdot 641 \cdot 1409 \cdot 69857 \cdot 206209 \cdot 66554101249 \cdot 75118313082913$ |
| 47 | `IFactor(10^49+1)` | $11 \cdot 197 \cdot 909091 \cdot 5076141624365532994918781726395839035533$ |
| 48 | `IFactor(10^50+1)` | $101 \cdot 3541 \cdot 27961 \cdot 60101 \cdot 7019801 \cdot 14103673319201 \cdot 1680588011350901$ |

Quan sát Bảng 1, ta rút ra qui luật sau:

**Khẳng định 1.** *Các số dạng $N_n := 100\dots 001$ với $n = 2k$ chữ số $0$ chia hết cho $11$.*

**Nhận xét 1.** Với $k = 0$ thì $11$ là số nguyên tố.

**Chứng minh 1.** Làm phép nhân trực tiếp ta được (với $k - 1$ cặp số $90$):
$$\underbrace{100\dots 001}_{2k} = 9090\dots 9091 \times 11.$$

**Chứng minh 2.** Ta có:
$$\underbrace{100\dots 001}_{2k} = 10^{2k+1} + 1 = (10 + 1)(10^{2k} - 10^{2k-1} + 10^{2k-2} - \dots + 1) = 11 \cdot (10^{2k} - 10^{2k-1} + 10^{2k-2} - \dots + 1).$$

Như vậy, câu hỏi của cố Giáo sư Lại Đức Thịnh *đã được trả lời một nửa*. Có thể thấy rõ hơn trong Phụ lục 1 dưới đây.

**Phụ lục 1:**
- $1001 = 10^3 + 1 = 11 \times 91$;
- $100001 = 10^5 + 1 = 11 \times 9091$;
- $10000001 = 10^7 + 1 = 11 \times 909091$;
- ...
- $10^{49} + 1 = 11 \times 909090909090909090909090909090909090909090909091$.

**Áp dụng.** Mặc dù với $n$ đủ lớn, thí dụ, với $n = 36, 40, 42, 46, 50$, *GeoGebra* không thể phân tích được các số đó ra thừa số (*GeoGebra* cho dấu `?`, xem Bảng 1). Nhưng ta vẫn khẳng định được nó chia hết cho $11$. Ta có thể kiểm tra điều này nhờ *GeoGebra* bằng phép chia (sử dụng lệnh chia `/`): `(10^37+1)/11`, `(10^41+1)/11`, `(10^43+1)/11`, `(10^47+1)/11`, `(10^51+1)/11`.

Vậy chỉ còn chưa biết các số dạng $N_{2k+1}$ có là số nguyên tố hay không.

Quan sát Bảng 1 ta đi đến:

**Khẳng định 2.** *Các số dạng $N_n := 10\dots 01$ với $n = 4k + 1$ chữ số $0$ chia hết cho $101$.*

**Nhận xét 2.** Với $k = 0$ thì $101$ là số nguyên tố.

**Chứng minh 1.** Phép nhân trực tiếp cho
$$\underbrace{100\dots 001}_{4k+1} = 99009900\dots 99009901 \times 101$$
với $k - 1$ bộ bốn $9900$ và một bộ $9901$ ở cuối.

**Chứng minh 2.** Ta có
$$\underbrace{100\dots 001}_{4k+1} = 10^{4k+2} + 1 = (10^2 + 1)(10^{4k} - 10^{4k-2} + 10^{4k-4} - \dots - 10^2 + 1) = 101 \times 99009900\dots 99009901.$$

Các số lẻ $n = 2k + 1$ chỉ có thể là $n = 4k_1 + 1$ (khi $k = 2k_1$), hoặc $n = 4k_1 + 3$ ($k = 2k_1 + 1$). Ta đã thấy rằng, nếu $n = 4k_1 + 1$ thì $N_n$ chia hết cho $101$. Vậy câu hỏi của Giáo sư Lại Đức Thịnh *được trả lời thêm một phần tư* (tổng cộng đã bằng $3/4$). Chỉ còn các số dạng $n = 4k_1 + 3$. Có thể thấy rõ hơn trong Phụ lục 2 ($10^6 + 1 = 101 \times 9901$, $10^{10} + 1 = 101 \times 99009901$, ..., $10^{50} + 1 = 101 \times 99009900\dots 99009901$).

**Áp dụng.** Mặc dù *GeoGebra* không phân tích được $N_{37}, N_{45}$ ra thừa số (xem Bảng 1), nhưng $n = 37 = 4 \times 9 + 1$ và $n = 45 = 4 \times 11 + 1$ nên ta khẳng định $N_{37}, N_{45}$ chia hết cho $101$.

Quan sát tiếp Bảng 1, ta thấy nếu $n = 8k + 3$ thì $N_n$ chia hết cho $10001 = 73 \times 137$. Ta có:

**Khẳng định 3.** *Các số dạng $N_n := 100\dots 001$ với $n = 8k + 3$ chữ số $0$ chia hết cho $10001$.*

**Nhận xét 3.** Với $k = 0$ thì $10001 = 73 \times 137$ là hợp số.

**Chứng minh 1 & 2.**
$$\underbrace{100\dots 001}_{8k+3} = 10^{8k+4} + 1 = (10^4 + 1)(10^{8k} - 10^{8k-4} + 10^{8k-8} - \dots - 10^4 + 1)$$
$$= 10001 \times 9999000099990000\dots 9999000099990001.$$

Các số lẻ $n = 4k + 3$ chỉ có thể là $n = 8k_1 + 3$ (khi $k = 2k_1$) hoặc $n = 8k_1 + 7$ (khi $k = 2k_1 + 1$). Vậy chỉ còn trường hợp $n = 8k_1 + 7$ là chưa có câu trả lời, nói cách khác, câu hỏi của Giáo sư Lại Đức Thịnh *đã được trả lời thêm một phần tám* (tổng cộng bằng $7/8$).

Quan sát tiếp Bảng 1, ta có thể nhận thấy nếu $n = 16k + 7$ thì $N_n$ chia hết cho số $100000001 = 17 \times 5882353$. Ta có:

**Khẳng định 4.** *Các số dạng $N_n := 100\dots 001$ với $n = 16k + 7$ chữ số $0$ chia hết cho $100000001$.*

**Nhận xét 4.** Với $k = 0$ thì $100000001 = 17 \times 5882353$ là hợp số.

**Chứng minh 1 & 2.**
$$\underbrace{100\dots 001}_{16k+7} = 10^{16k+8} + 1 = (10^8 + 1)(10^{16k} - 10^{16k-8} + \dots - 10^8 + 1)$$
$$= 100000001 \times 9999999900000000\dots 9999999900000001.$$

Vì $n = 8k + 7$ chỉ có thể là $n = 16k_1 + 7$ (khi $k = 2k_1$) hoặc $n = 16k_1 + 15$ (khi $k = 2k_1 + 1$) nên chỉ còn các số với $n = 16k_1 + 15$ là chưa biết.

Tổng quát hóa từ bốn khẳng định trên, ta đi đến:

**Định lí 1.** *Các số $N_n$, $n = 2^p k + 2^{p-1} - 1$, chia hết cho $10\dots 01$ với $2^{p-1} - 1$ số $0$, với $p = 1, 2, \dots$*

**Chứng minh 1 & 2.**
$$\underbrace{100\dots 001}_{2^p k + 2^{p-1} - 1} = 10^{2^p k + 2^{p-1}} + 1 = (10^{2^{p-1}} + 1)\left(10^{2^p k} - 10^{2^p k - 2^{p-1}} + 10^{2^p k - 2 \cdot 2^{p-1}} - \dots + 1\right).$$

Từ Định lí 1, cho $p = 1, 2, 3, 4$ ta có các Khẳng định 1, 2, 3, 4. Như vậy, ta đã khẳng định được rằng hầu hết các số dạng $100\dots 001$ là hợp số. Cứ mỗi lần cho $p$ thay đổi, $p = 1, 2, \dots$, ta lại chứng minh được một nửa số còn lại là hợp số và chỉ còn một nửa số còn lại là chưa kiểm tra được. Nhưng
$$\frac{1}{2} + \frac{1}{4} + \frac{1}{8} + \dots = \frac{1}{2}\left(1 + \frac{1}{2} + \frac{1}{4} + \dots\right) = 1.$$
Điều này dẫn tới dự đoán, ta đã vét sạch tất cả các số tự nhiên. Để chứng minh chặt chẽ điều này, ta phải chứng minh mệnh đề sau.

**Mệnh đề 1.** *Mọi số tự nhiên $n$ đều có dạng*
$$n = 2^p k + 2^{p-1} - 1. \quad (1)$$

**Chứng minh.** Giả sử $n$ chạy trên khoảng $[2^q, 2^{q+1})$, tức là $2^q \le n < 2^{q+1}$, với $q = 0, 1, 2, \dots$ Biểu diễn $n = 2m - 1$ trong hệ đếm cơ số $2$ ta được $n = 2^q + a_1 2^{q-1} + \dots + a_p 2^p + a_{p-1} 2^{p-1} - 1$, trong đó $a_i = 0$ hoặc $a_i = 1$ và $a_{p-1} = 1$ là hệ số cuối cùng khác $0$ trong biểu diễn cơ số $2$ của $n$. Ta có:
$$n = 2^q + a_1 2^{q-1} + \dots + a_p 2^p + 2^{p-1} - 1 = 2^{p-1}(2^{q-p+1} + a_1 2^{q-p} + \dots + a_p 2^{p-q+1}) + 2^{p-1} - 1 = 2^{p-1} k + 2^{p-1} - 1.$$
Vì $[1, +\infty) = \bigcup_{q=0, q \in \mathbb{N}}^{\infty} [2^q, 2^{q+1})$, nên cho $q$ lần lượt chạy trên tập các số tự nhiên, $q = 0, 1, 2, \dots$, thì số tự nhiên lẻ $n$ chạy trên toàn bộ tập các số lẻ và có biểu diễn dưới dạng $(1)$. Nhận xét rằng nếu $n = 2k$ thì $n$ có dạng trên với $p = 1$. Mệnh đề 1 được chứng minh.

Như vậy, chỉ còn lại trường hợp: *Các số dạng $10\dots 01$ với $2^p - 1$ số $0$, $p = 2, 3, \dots$ có là số nguyên tố không?*

Sau khi phân tích, bằng con đường ngắn gọn hơn, Đỗ An Khánh cũng đã đi đến Định lí 1 bằng cách chứng minh Mệnh đề sau đây.

**Mệnh đề 2.** *Nếu $n \ne 2^p - 1$ với $p = 2, \dots$ thì mọi số dạng $10\dots 01$ với $n$ số $0$ là hợp số.*

**Chứng minh.** Ta có $\underbrace{100\dots 001}_{n} = 10^{n+1} + 1$.

- **Khả năng 1.** Nếu $n$ là chẵn ($n = 2k$) thì $10^{2k+1} + 1 = (10 + 1)(10^{2k} - 10^{2k-1} + 10^{2k-2} - \dots - 10 + 1)$ nên $\underbrace{100\dots 001}_{2k}$ chia hết cho $11$, do đó là hợp số.
- **Khả năng 2.** Nếu $n$ là lẻ ($n = 2k + 1$) thì $n + 1$ là chẵn và $n + 1 = 2^m q = pq$, trong đó $q$ là một số lẻ. Khi ấy
$$\underbrace{10\dots 01}_{n} = 10^{n+1} + 1 = 10^{pq} + 1 = (10^p)^q + 1 = (10^p + 1)\left((10^p)^{q-1} - (10^p)^{q-2} + (10^p)^{q-3} - \dots + 1\right).$$
Vậy nếu $n + 1 = 2^m q = pq$ với $q$ là số lẻ thì $\underbrace{10\dots 01}_{n} = 10^{n+1} + 1 = 10^{pq} + 1$ chia hết cho $10^p + 1$ và do đó nó là hợp số.

Vậy chỉ còn chưa biết bản thân số $\underbrace{10\dots 01}_{n}$ với $n = 2^p - 1$ với $p = 2, 3, \dots$ có là hợp số hay không. Ta có (chứng minh xem *Toán học và Tuổi trẻ*, số 120, tháng 4-1981, Bài 2/116).

**Mệnh đề 3.** *Số $\underbrace{10\dots 01}_{2^p - 1}$ nếu có ước khác nó thì các ước đó chỉ có thể có dạng $2^{p+1} k + 1$.*

**Thí dụ.**
- Với $p = 2$: $10001 = 73 \times 137$ hay $10^{2^2} + 1 = (2^3 \cdot 9 + 1) \times (2^3 \cdot 17 + 1)$;
- Với $p = 3$: $100000001 = 17 \times 5882353$ hay $10^{2^3} + 1 = (2^4 \cdot 1 + 1) \times (2^4 \cdot 36747 + 1)$;
- Với $p = 4$: $10000000000000001 = 353 \times 449 \times 641 \times 1409 \times 69857$ hay $10^{2^4} + 1 = (2^5 \cdot 11 + 1) \times (2^5 \cdot 14 + 1) \times (2^5 \cdot 20 + 1) \times (2^5 \cdot 44 + 1) \times (2^5 \cdot 2183 + 1)$;
- Với $p = 5$: $10^{2^5} + 1 = 19841 \times 976193 \times 6187457 \times 834427406578561 = (2^6 \cdot 310 + 1) \times (2^6 \cdot 15253 + 1) \times (2^6 \cdot 96679 + 1) \times (2^6 \cdot 13037928227790 + 1)$.

Tuy ta đã biết chỉ có hai trường hợp $11 = 10^{2^0} + 1$ và $101 = 10^{2^1} + 1$ là các số nguyên tố, ta vẫn chưa thể khẳng định tất cả các số dạng $10^{2^p} + 1$ là hợp số. *GeoGebra* không thể phân tích tiếp được các số dạng $10^{2^p} + 1$ ra thừa số nguyên tố, nhưng nó có thể khẳng định các số dạng này là hợp số với $p = 6, 7, \dots, 12$. Sử dụng lệnh `IsPrime` (*có phải là số nguyên tố?* — *GeoGebra* sẽ trả lời: `false` (sai, nghĩa là số cần kiểm tra là hợp số)).

| STT | Lệnh GeoGebra CAS | Kết quả |
| :---: | :--- | :--- |
| 1 | `IsPrime(10^2^6+1)` | `false` |
| 2 | `IsPrime(10^2^7+1)` | `false` |
| 3 | `IsPrime(10^2^8+1)` | `false` |
| 4 | `IsPrime(10^2^9+1)` | `false` |
| 5 | `IsPrime(10^2^10+1)` | `false` |
| 6 | `IsPrime(10^2^11+1)` | `false` |
| 7 | `IsPrime(10^2^12+1)` | `false` |
| 8 | `IsPrime(10^2^13+1)` | `Calculation took too long and was aborted` |

Tuy nhiên, với $p = 13$, *GeoGebra* trả lời: *Tính toán quá lâu nên hủy*, nghĩa là máy không trả lời được đây là số nguyên tố hay không.

---

## Vĩ thanh

**Vĩ thanh 1.** Bài toán phân tích số dạng $100\dots 001$ ra thừa số nguyên tố liên quan đến bài toán sau đây: *Tìm số nguyên tố $p$ có tổng các chữ số của nó là một số nguyên tố $q$ mà tổng các chữ số của $q$ là $2$.*

*Lời giải.* Vì $q = 2$ nên $p$ chỉ có thể có dạng $10\dots 01$. Nếu $q$ là số nguyên tố khác $2$ mà tổng các chữ số của nó là $2$ thì nó phải có dạng $10\dots 01$. Thí dụ: $11, 101$.

Dẫn đến bài toán: *Có bao nhiêu số nguyên tố dạng $10\dots 01$?* — hiện nay có lẽ chưa có câu trả lời (xem Lại Đức Thịnh, *Toán học và Tuổi trẻ* số 28, tháng 1-1967, trang 15).

**Vĩ thanh 2.** Để tìm câu trả lời cho câu hỏi của cố Giáo sư Lại Đức Thịnh, thực ra chỉ cần chứng minh Mệnh đề 2. Tuy nhiên, trong bài báo này, chúng tôi muốn trình bày *con đường đi đến lời giải*, cũng khá vất vả và công phu, và phải dùng đến *công cụ thí nghiệm* là GeoGebra, rồi mới đi đến được chứng minh toán học. Đồng thời, qua bài viết, chúng tôi cũng muốn gợi ý bạn đọc sử dụng *GeoGebra* trong dạy và học toán, thậm chí trong giải quyết các giả thuyết toán học. Một câu hỏi tuy nhỏ, phát biểu đơn giản, nhưng tồn tại $50$ năm (và bây giờ cũng vẫn chưa giải quyết trọn vẹn), có lẽ cũng đáng được trao đổi trên *Toán học và Tuổi trẻ*. Tất nhiên, không loại trừ khả năng đã có chứng minh hoặc phản ví dụ là có số dạng $10^{2^p} + 1$ với $p \ne 0; p \ne 1$ và $p$ đủ lớn ($p > 12$), là số nguyên tố, mà chúng tôi chưa biết.

**Vĩ thanh 3.** Cuối cùng, chúng tôi nêu thêm một thí dụ chứng tỏ khả năng giải quyết vấn đề của *GeoGebra* trong *Phân tích số tự nhiên ra thừa số nguyên tố*.

*Thí dụ.* Phân tích các số sau ra thừa số nguyên tố:
- $3 \times 5 \times 7 \times 11 \times 13 \times 17 \times 19 - 2 = 4849843$ (nguyên tố)
- $3 \times 5 \times 7 \times 11 \times 13 \times 17 \times 19 \times 23 - 2 = 111546433$ (nguyên tố)
- $3 \times 5 \times 7 \times 11 \times 13 \times 17 \times 19 \times 23 \times 29 - 2 = 43 \cdot 167 \cdot 450473$.

Thí dụ này liên quan đến câu hỏi: *Các số dạng $A_n = p_1 p_2 \dots p_n - 2$ (hiệu của tích các số nguyên tố lẻ liên tiếp và $2$), trong đó $p_k$ là số nguyên tố lẻ thứ $k$, có là số nguyên tố với mọi $n$?*

Trong [2a], in lại trong [2b], cố Giáo sư Lại Đức Thịnh viết: *Bằng cách thử, ta thấy rằng các số $A_3, A_4, A_5, A_6, A_7$ đều là số nguyên tố. Có lẽ thử với một vài giá trị nữa của $n$, ta sẽ tìm được một hợp số. Tuy nhiên muốn kiểm tra $A_8$ cần làm $300$ phép chia và kiểm tra $A_9$ cần $1300$ phép chia, tức là mất vài buổi làm tính.*

Dùng *GeoGebra*, như trên ta thấy $A_8, A_9$ là số nguyên tố, nhưng $A_{10}$ là hợp số. Hơn nữa, với *GeoGebra*, chỉ mất vài phút sử dụng lệnh `IFactor` để kiểm tra, thì trong $21$ số đầu, các số $A_3, A_4, A_5, A_6, A_7, A_8, A_9, A_{11}, A_{13}, A_{16}, A_{20}$ là các số nguyên tố, các $A_n$ còn lại là hợp số.

---

## Tài liệu dẫn

[1] Bùi Việt Hà, *Hướng dẫn sử dụng nhanh Geogebra*, School@net.

[2a] Lại Đức Thịnh, *Nói chuyện về số nguyên tố*, Tạp chí *Toán học và Tuổi trẻ*, số 7-1966.

[2b] *Tuyển tập 30 năm Tạp chí Toán học và Tuổi trẻ*, Nhà xuất bản Giáo dục, 1997, trang 343.
