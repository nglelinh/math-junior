---
layout: thtt_article
title: "Khai thác một số bài toán rời rạc"
slug: "01-khai-thac-mot-so-bai-toan-roi-rac"
section: "Dành cho Trung học Cơ sở"
author: "Nguyễn Đức Trường (GV THCS Đa Tốn, Gia Lâm, Hà Nội)"
issue: 559
month: 1
year: 2024
magazine_pages: "1–8"
pages: "1–8"
lang: vi
permalink: /thtt/559/01-khai-thac-mot-so-bai-toan-roi-rac/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/559/photos/sec-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học Cơ sở">
</figure>

Trong các đề thi có những bài toán rời rạc, chúng thuộc lớp bài toán hay và khó. Trong bài viết này, chúng tôi xin phân tích và khai thác một số bài thuộc dạng toán này.

## 1. Thí dụ 1

**Thí dụ 1.** *Xét $100$ số nguyên dương bất kỳ có tổng bằng $101$. Chứng minh rằng ta có thể chọn trong chúng một vài số sao cho tổng của chúng bằng $100$.*

**Lời giải.**

*Cách 1.* Rõ ràng không thể xảy ra tất cả các số bằng nhau được. Vì vậy giả sử $100$ số nguyên dương đó là $a_1 \ne a_2, a_3, \dots, a_{100}$. Ta xây dựng dãy:
$$a_1,\ a_2,\ a_1 + a_2,\ a_1 + a_2 + a_3,\ \dots,\ a_1 + a_2 + a_3 + \dots + a_{100}.$$
Bây giờ xét dãy trên gồm $101$ số khác nhau và nhận giá trị trong đoạn $[1; 101]$ nên phải có số $100$. Từ đây có được điều phải chứng minh.

*Cách 2.* Giả sử $100$ số nguyên dương đó là $a_1, a_2, a_3, \dots, a_{100}$. Không giảm tính tổng quát, giả sử:
$$1 \le a_1 \le a_2 \le a_3 \le \dots \le a_{100}.$$
Nếu $a_1 \ge 2 \Rightarrow 2 \le a_2 \le a_3 \le \dots \le a_{100}$. Suy ra:
$$a_1 + a_2 + a_3 + \dots + a_{100} \ge 2 \cdot 100 = 200.$$
Vô lý, vậy $a_1 < 2$, suy ra $a_1 = 1$, do đó:
$$a_2 + a_3 + a_4 + a_5 + \dots + a_{100} = 100.$$

**Nhận xét.** Ta thấy $100$ số nguyên dương bất kỳ có tổng bằng $101$. Thử đặt câu hỏi liệu số lớn nhất trong $100$ số đó có thể là bao nhiêu? Dễ thấy số lớn nhất trong $100$ số đó không vượt quá $2$. Quan tâm tới lời giải trên, chúng ta thấy để có giả thiết này thì phải tồn tại $99$ số $1$ và một số $2$. Bởi nếu số lớn nhất trong $100$ số đó vượt quá $2$ thì tổng $99$ số còn lại nhỏ hơn $99$, suy ra vô lý. Từ đó ta có bài toán sau:

**Bài 1.1.** *Xét $100$ số nguyên dương bất kỳ có tổng bằng $101$. Chứng minh rằng ta có thể chọn trong chúng một vài số sao cho tổng của chúng bằng $99$.*

**Nhận xét.** Ta có thể tổng quát bài toán ban đầu:

**Bài 1.2.** *Xét $n\ (n \ge 2)$ số nguyên dương bất kỳ có tổng bằng $n + 1$. Chứng minh rằng ta có thể chọn trong chúng một vài số sao cho tổng của chúng bằng $n$.*

**Nhận xét.** Nếu ta thay $100$ số nguyên dương bất kỳ thành $100$ số nguyên dương phân biệt thì kết quả thay đổi thế nào? Ta nhận thấy tổng $100$ số nguyên dương phân biệt nhỏ nhất là $5050$. Dựa vào thí dụ 1, cho phép chúng ta đề xuất bài sau:

**Bài 1.3.** *Xét $100$ số nguyên dương phân biệt có tổng bằng $5051$. Chứng minh rằng ta có thể chọn trong chúng một vài số sao cho tổng của chúng bằng $5050$.*

**Bài 1.4.** *Xét $100$ số nguyên dương phân biệt có tổng bằng $5051$. Chứng minh rằng ta có thể chọn trong chúng một vài số sao cho tổng của chúng bằng $4950$.*

Tương tự như trên, chúng ta hoàn toàn có thể tổng quát hai bài toán này. Thật vậy:

**Bài 1.5.** *Xét $n$ số nguyên dương phân biệt $(n > 3)$ có tổng bằng $\dfrac{n^2 + n + 2}{2}$. Chứng minh rằng ta có thể chọn trong chúng một vài số sao cho tổng của chúng bằng $\dfrac{n(n+1)}{2}$.*

**Bài 1.6.** *Xét $n$ số nguyên dương phân biệt $(n > 3)$ có tổng bằng $\dfrac{n^2 + n + 2}{2}$. Chứng minh rằng ta có thể chọn trong chúng một vài số sao cho tổng của chúng bằng $\dfrac{n(n-1)}{2}$.*

## 2. Thí dụ 2

**Thí dụ 2.** *Cho $69$ số nguyên dương phân biệt mỗi số không vượt quá $100$. Chứng minh rằng tồn tại $4$ số sao cho trong chúng có một số bằng tổng ba số còn lại.*

**Phân tích.** Phân tích kết luận của bài toán, giả sử tồn tại $a, b, c, d$ thuộc $69$ số nguyên dương phân biệt không vượt quá $100$ mà $a = b + c + d$ thì $a - b = c + d$. Do đó ý tưởng xét hai dãy số:
- Dãy thứ nhất các số có dạng $c + d$.
- Dãy thứ hai các số có dạng $a - b$.

Sau đó chứng tỏ tồn tại một phần tử thuộc cả hai dãy.

**Hướng dẫn giải.** Giả sử $69$ số nguyên dương phân biệt đó là:
$$1 \le a_1 < a_2 < a_3 < \dots < a_{69} \le 100.$$
Quan sát đầu tiên sẽ thấy ngay: $a_1 \le 32$. Xây dựng hai dãy số sau:
- Xét dãy số: $1 < a_3 + a_1 < a_4 + a_1 < \dots < a_{69} + a_1 \le 132$.

Nhưng từ dãy này ta đã rút ra được điều gì chưa? Nhớ lại rằng đề bài yêu cầu chỉ ra $2$ đối tượng bằng nhau nên ta sẽ xây dựng thêm một dãy nữa.
- Xét dãy số: $1 \le a_3 - a_2 < a_4 - a_2 < \dots < a_{69} - a_2 < 132$.

Vậy ta đã xây dựng $134$ số hạng nằm trong đoạn từ $1$ đến $132$ nên sẽ có $2$ số hạng của $2$ dãy này bằng nhau và $2$ số bằng nhau này thuộc $2$ dãy trên. Từ đây có được điều phải chứng minh.

**Nhận xét.** Từ kỹ thuật trên, chúng ta có thể giải được bài sau:

**Bài 2.1.** *Cho $2015$ số nguyên dương phân biệt không vượt quá $3019$. Chứng minh trong $2015$ số đó tồn tại bốn số $a, b, c, d$ sao cho $a + b + c = d$.* *(Tuyển sinh lớp 10, THPT chuyên TP. Hà Nội, năm học 2015 – 2016)*

**Lời giải.** Gọi $2015$ số nguyên dương đó là $a_1, a_2, a_3, \dots, a_{2015}$. Không mất tổng quát, giả sử:
$$0 < a_1 < a_2 < a_3 < \dots < a_{2015} \le 3019$$
$$\Rightarrow 3019 \ge a_{2015} \ge a_1 + \underbrace{1 + 1 + \dots + 1}_{2014 \text{ số } 1} \Rightarrow a_1 \le 3019 - 2014 = 1005.$$
Đặt $u_n = a_n + a_1,\ n = \overline{3, 2015}$:
$$\Rightarrow u_3 < u_4 < \dots < u_{2015} \le 3019 + 1005 = 4024 \quad (1).$$
Đặt $v_n = a_n - a_2,\ n = \overline{3, 2015}$:
$$\Rightarrow v_3 < v_4 < \dots < v_{2015} \le 3019 < 4024 \quad (2).$$
Vì $(u_n), (v_n)$ là hai dãy số dương phân biệt, gồm tổng cộng $4026$ số nên từ $(1), (2)$ và theo nguyên lý Dirichlet tồn tại $i, j \in \{3, 4, \dots, 2015\}$ sao cho:
$$u_i = v_j \Leftrightarrow a_i + a_1 = a_j - a_2 \Leftrightarrow \begin{cases} i \ne j \\ a_j = a_i + a_1 + a_2 \end{cases} \quad (\text{đpcm}).$$

**Nhận xét.** Ta có thể tổng quát bài toán ban đầu:

**Bài 2.2.** *Cho $n$ số nguyên dương phân biệt $(n > 4)$ mỗi số không vượt quá $\dfrac{3n - 5}{2}$. Chứng minh trong $n$ số đó tồn tại bốn số $a, b, c, d$ sao cho $a + b + c = d$.*

**Lời giải.** Gọi $n$ số nguyên dương đó là $a_1, a_2, a_3, \dots, a_n$. Không mất tổng quát, giả sử:
$$0 < a_1 < a_2 < a_3 < \dots < a_n \le \frac{3n - 5}{2}$$
$$\Rightarrow \frac{3n - 5}{2} \ge a_n \ge a_1 + \underbrace{1 + 1 + \dots + 1}_{n - 1 \text{ số } 1} \Rightarrow a_1 \le \frac{3n - 5}{2} - n + 1.$$
Đặt $u_k = a_k + a_1,\ k = \overline{3, n}$:
$$\Rightarrow u_3 < u_4 < \dots < u_n \le \frac{3n - 5}{2} + \frac{3n - 5}{2} - n + 1 = 2n - 4 \quad (1).$$
Đặt $v_k = a_k - a_2,\ k = \overline{3, n}$:
$$\Rightarrow v_3 < v_4 < \dots < v_n \le a_n < \frac{3n - 5}{2} < 2n - 4 \quad (2).$$
Vì $(u_n), (v_n)$ là hai dãy số dương phân biệt, gồm tổng cộng $2n - 4$ số nên từ $(1), (2)$ và theo nguyên lý Dirichlet tồn tại $i, j \in \{3, 4, \dots, n\}$ sao cho:
$$u_i = v_j \Leftrightarrow a_i + a_1 = a_j - a_2 \Leftrightarrow \begin{cases} i \ne j \\ a_j = a_i + a_1 + a_2 \end{cases} \quad (\text{đpcm}).$$

**Nhận xét.** Nếu kết luận tồn tại $3$ số mà một số bằng tổng của hai số kia thì giả thiết thay đổi thế nào? Với ý tưởng của thí dụ 2, chúng ta chỉ cần xây dựng hai dãy có dạng sau:
- Dãy thứ nhất các số có dạng: $1 \le a_1 < a_2 < a_3 < \dots < a_n \le x$.
- Dãy thứ hai các số có dạng: $1 \le a_2 - a_1 < a_3 - a_1 < \dots < a_n - a_1 < x$.

Vậy chỉ cần tìm được $x$ theo $n$ để tồn tại một phần tử thuộc hai dãy, chúng ta sẽ được bài toán mới. Chẳng hạn:

**Bài 2.3.** *Cho $2020$ số tự nhiên đôi một khác nhau và nhỏ hơn $4038$. Chứng minh tồn tại ba số trong $2020$ số đó mà một số bằng tổng hai số kia.*

**Lời giải.** Sắp thứ tự $2020$ số đã cho:
$$0 \le a_1 < a_2 < \dots < a_{2020} < 4038 \quad (\text{nhóm } 1).$$
Xét thêm $2019$ số: $b_1 = a_2 - a_1,\ b_2 = a_3 - a_1,\ b_3 = a_4 - a_1,\ \dots,\ b_{2019} = a_{2020} - a_1$.
Ta có: $1 \le b_1 < b_2 < \dots < b_{2019} < 4038$ (nhóm 2). Tập hợp gồm $4038$ số của hai nhóm trên (trừ $a_1$ của nhóm 1) nhận $4037$ giá trị $\{1; 2; \dots; 4037\}$. Theo nguyên lí Dirichlet có hai số bằng nhau nhưng không cùng một nhóm 1 hoặc nhóm 2, tức là phải thuộc hai nhóm. Giả sử đó là:
$$a_i = b_j \quad (i = 2, 3, \dots, 2020,\ j = 1, 2, \dots, 2019)$$
$$\Rightarrow a_i = a_k - a_1 \Rightarrow a_k = a_i + a_1 \quad (k = 2; 3; \dots; 2020).$$
Ta có điều phải chứng minh.

**Bài 2.4.** *Cho $2014$ số tự nhiên đôi một khác nhau và nhỏ hơn $4026$. Chứng minh tồn tại ba số trong $2014$ số đó mà một số bằng tổng hai số kia.* *(Tuyển sinh lớp 10, THPT chuyên Đăk Lăk, năm học 2014 – 2015, vòng 2)*

**Lời giải.** Sắp thứ tự $2014$ số đã cho:
$$0 \le a_1 < a_2 < \dots < a_{2014} < 4026 \quad (\text{nhóm } 1).$$
Xét thêm $2013$ số: $b_1 = a_2 - a_1;\ b_2 = a_3 - a_1;\ b_3 = a_4 - a_1;\ \dots;\ b_{2013} = a_{2014} - a_1$.
Ta có $1 \le b_1 < b_2 < \dots < b_{2013} < 4026$ (nhóm 2). Tập hợp gồm $4026$ số của hai nhóm trên (trừ $a_1$ của nhóm 1) nhận $4025$ giá trị $\{1; 2; \dots; 4025\}$. Theo nguyên lí Dirichlet có hai số bằng nhau nhưng không cùng một nhóm 1 hoặc nhóm 2, tức là phải thuộc hai nhóm. Giả sử đó là:
$$a_i = b_j\ (i = 2; 3; \dots; 2014,\ j = 1; 2; \dots; 2013) \Rightarrow a_i = a_k - a_1 \Rightarrow a_k = a_i + a_1\ (k = 2; 3; \dots; 2014).$$
Ta có điều phải chứng minh.

**Nhận xét.** Ta có thể tổng quát bài toán trên:

**Bài 2.5.** *Cho $n$ số tự nhiên đôi một khác nhau $(n > 3)$ và nhỏ hơn $2n - 2$. Chứng minh tồn tại ba số trong $n$ số đó mà một số bằng tổng hai số kia.*

**Lời giải.** Sắp thứ tự $n$ số đã cho:
$$0 \le a_1 < a_2 < \dots < a_n < 2n - 2 \quad (\text{nhóm } 1).$$
Xét thêm $n - 1$ số: $b_1 = a_2 - a_1,\ b_2 = a_3 - a_1,\ b_3 = a_4 - a_1,\ \dots,\ b_{n-1} = a_n - a_1$.
Ta có: $1 \le b_1 < b_2 < \dots < b_{n-1} < 2n - 2$ (nhóm 2). Tập hợp gồm $2n - 2$ số của hai nhóm trên (trừ $a_1$ của nhóm 1) nhận $2n - 3$ giá trị $\{1; 2; \dots; 2n - 3\}$. Theo nguyên lí Dirichlet có hai số bằng nhau nhưng không cùng một nhóm 1 hoặc nhóm 2, tức là phải thuộc hai nhóm. Giả sử đó là:
$$a_i = b_j\ (i = 2; 3; \dots; n,\ j = 1; 2; \dots; n - 1) \Rightarrow a_i = a_k - a_1 \Rightarrow a_k = a_i + a_1\ (k = 2; 3; \dots; n).$$
Ta có điều phải chứng minh.

## 3. Thí dụ 3

**Thí dụ 3.** *Mỗi lần cho phép thay thế cặp số $(a, b)$ thuộc tập hợp*
$$M = \{(16, 4), (6, 10), (8, 12), (20, 14)\}$$
*bằng cặp số $(a + c, b + d)$ trong đó cặp số $(c, d)$ cũng thuộc $M$. Hỏi sau một số hữu hạn lần thay thế ta có thể nhận được tập hợp các cặp số*
$$M_1 = \{(2020, 504), (426, 360), (2021, 120), (342, 274)\}$$
*hay không?*

**Lời giải.** Mọi cặp số $(a, b)$ thuộc tập hợp $M$ thì $a, b$ đều là số chẵn, nên sau mỗi phép thay thế thì mọi cặp của $M_1$ các số cũng là số chẵn. Mặt khác $(2021, 120)$ có số $2021$ là số lẻ. Vậy không thể nhận được $M_1$ sau một số hữu hạn lần thay thế.

**Nhận xét.** Thực chất của bài 3 là sử dụng tính chất bất biến. Tức là trong đó tồn tại một thuộc tính không thay đổi sau mỗi lần thực hiện phép thay thế. Và tính chất bất biến trong bài luôn là số chẵn. Khi tình huống thay đổi thì góc nhìn cũng thay đổi. Chẳng hạn:

**Bài 3.1.** *Mỗi lần cho phép thay thế cặp số $(a, b)$ thuộc tập hợp $M = \{(16, 4), (5, 9), (8, 12), (21, 15)\}$ bằng cặp số $(a + c, b + d)$ trong đó cặp số $(c, d)$ cũng thuộc $M$. Hỏi sau một số hữu hạn lần thay thế ta có thể nhận được tập hợp các cặp số $M_1 = \{(2020, 504), (427, 360), (2021, 120), (342, 275)\}$ hay không?*

**Bài 3.2.** *Mỗi lần cho phép thay thế cặp số $(a, b)$ thuộc tập hợp $M = \{(16, 4), (24, 8), (76, 12), (104, 20)\}$ bằng cặp số $(a + c, b + d)$ trong đó cặp số $(c, d)$ cũng thuộc $M$. Hỏi sau một số hữu hạn lần thay thế ta có thể nhận được tập hợp các cặp số $M_1 = \{(2020, 504), (424, 1016), (574, 1008), (232, 404)\}$ hay không?*

**Lời giải.** Xét $(a, b)$ thuộc tập $M$, ta có $|a - b|$ chia hết cho $4 \Rightarrow |(a + c) - (b + d)|$ chia hết cho $4$ (vì $(c, d) \in M$). Suy ra mọi cặp số của $M_1$ đều có tính chất nêu trên. Mặt khác $(574, 1008) \in M_1$ nhưng $|1008 - 574| = 434$ không chia hết cho $4$. Vậy không thể nhận được $M_1$ sau một số hữu hạn lần thay thế.

**Nhận xét.** Linh hoạt trong biến đổi, chúng ta có thể giải được bài sau bởi tính chất bất biến luôn chia hết cho $7$.

**Bài 3.3.** *Mỗi lần cho phép thay thế cặp số $(a, b)$ thuộc tập hợp*
$$M = \{(16, 2), (4, 32), (6, 62), (78, 8)\}$$
*bằng cặp số $(a + c, b + d)$ trong đó cặp số $(c, d)$ cũng thuộc $M$. Hỏi sau một số hữu hạn lần thay thế ta có thể nhận được tập hợp các cặp số $M_1 = \{(2018, 702), (844, 2104), (1056, 2176), (2240, 912)\}$ hay không?* *(Tuyển sinh lớp 10, THPT chuyên ĐHKHTN, năm học 2009 – 2010, vòng 2)*

**Lời giải.** Xét $(a, b)$ thuộc tập $M$ ta có $|a - b|$ chia hết cho $7 \Rightarrow |(a + c) - (b + d)|$ chia hết cho $7$ (vì $(c, d) \in M$). Suy ra mọi cặp số của $M_1$ đều có tính chất nêu trên. Mặt khác $(2240, 912) \in M_1$ nhưng $|2240 - 912| = 1328$ không chia hết cho $7$. Vậy không thể nhận được $M_1$ sau một số hữu hạn lần thay thế.

**Nhận xét.**
- Như vậy, cách sáng tạo của dạng toán này là chọn các số có cùng số dư trong phép chia cho $m$ ở giả thiết, còn kết luận thì chọn $1$ cặp khác số dư trong phép chia cho $m$ với các số còn lại.
- Sử dụng tính bất biến, chúng ta có bài toán đảo sau:

**Bài 3.4.** *Mỗi lần cho phép thay thế cặp số $(a, b)$ thuộc tập hợp*
$$A = \{(2018, 702), (844, 2104), (1056, 2176), (2240, 912)\}$$
*bằng cặp số $(a + c, b + d)$ trong đó cặp số $(c, d)$ cũng thuộc $A$. Hỏi sau một số hữu hạn lần thay thế ta có thể nhận được tập hợp các cặp số $B = \{(16, 2), (4, 32), (6, 62), (78, 8)\}$ hay không?*

## 4. Thí dụ 4

**Thí dụ 4.** *Trong tập hợp các số tự nhiên từ $1$ đến $2013$ có thể chọn ra nhiều nhất bao nhiêu số phân biệt thỏa mãn tổng ba số bất kỳ trong tập hợp các số được chọn đều chia hết cho $10$.* *(Tuyển sinh lớp 10, THPT chuyên Bắc Giang, năm học 2012 – 2013, vòng 2)*

**Lời giải.** Gọi $n$ là số phần tử của tập hợp được chọn ($n \ge 3,\ n \in \mathbb{N}$). Dễ thấy $4$ số $10, 20, 30, 40$ thỏa mãn yêu cầu của bài nên $n \ge 4$.
Giả sử $a_1, a_2, a_3, a_4$ là bốn số bất kì trong tập hợp $n$ số được chọn. Ta có:
$$(a_1 + a_2 + a_3) \vdots 10,\ (a_1 + a_3 + a_4) \vdots 10,\ (a_1 + a_2 + a_4) \vdots 10,\ (a_2 + a_3 + a_4) \vdots 10$$
$$\Rightarrow 3a_1 + 2(a_2 + a_3 + a_4) \vdots 10 \Rightarrow a_1 \vdots 10.$$
Tương tự ta có: $a_2 \vdots 10,\ a_3 \vdots 10,\ a_4 \vdots 10$.
Trong tập hợp các số tự nhiên từ $1$ đến $2013$ có $201$ số chia hết cho $10$. Do đó tập hợp các số tự nhiên chia hết cho $10$ từ $1$ đến $2013$ là tập hợp lớn nhất thỏa mãn yêu cầu của bài. Kết luận số cần tìm là $201$.

**Nhận xét.** Dựa vào kỹ thuật của lời giải, chúng ta có thể sáng tạo ra bài toán sau:

**Bài 4.1.** *Trong tập hợp các số tự nhiên từ $1$ đến $2020$ có thể chọn ra nhiều nhất bao nhiêu số phân biệt thỏa mãn tổng ba số bất kỳ trong tập hợp các số được chọn đều chia hết cho $10$.*

**Lời giải.** Gọi $n$ là số phần tử của tập hợp được chọn ($n \ge 3,\ n \in \mathbb{N}$). Dễ thấy $4$ số $10, 20, 30, 40$ thỏa mãn yêu cầu của bài nên $n \ge 4$. Giả sử $a_1, a_2, a_3, a_4$ là bốn số bất kì trong tập hợp $n$ số được chọn. Ta có:
$$(a_1 + a_2 + a_3) \vdots 10,\ (a_1 + a_3 + a_4) \vdots 10,\ (a_1 + a_2 + a_4) \vdots 10,\ (a_2 + a_3 + a_4) \vdots 10$$
$$\Rightarrow 3a_1 + 2(a_2 + a_3 + a_4) \vdots 10 \Rightarrow a_1 \vdots 10.$$
Tương tự ta có: $a_2 \vdots 10,\ a_3 \vdots 10,\ a_4 \vdots 10$. Trong tập hợp các số tự nhiên từ $1$ đến $2020$ có $202$ số chia hết cho $10$. Do đó tập hợp các số tự nhiên chia hết cho $10$ từ $1$ đến $2020$ là tập hợp lớn nhất thỏa mãn yêu cầu của bài. Kết luận số cần tìm là $202$.

**Nhận xét.** Thay đổi một chút kết luận, chúng ta có thể sáng tạo ra bài toán sau:

**Bài 4.2.** *Trong tập hợp các số tự nhiên từ $1$ đến $2020$ có thể chọn ra nhiều nhất bao nhiêu số phân biệt thỏa mãn tổng ba số bất kỳ trong tập hợp các số được chọn đều chia hết cho $5$.*

**Lời giải.** Gọi $n$ là số phần tử của tập hợp được chọn ($n \ge 3,\ n \in \mathbb{N}$). Dễ thấy $4$ số $5, 10, 15, 20$ thỏa mãn yêu cầu của bài nên $n \ge 4$. Giả sử $a_1, a_2, a_3, a_4$ là bốn số bất kì trong tập hợp $n$ số được chọn. Ta có:
$$(a_1 + a_2 + a_3) \vdots 5,\ (a_1 + a_3 + a_4) \vdots 5,\ (a_1 + a_2 + a_4) \vdots 5,\ (a_2 + a_3 + a_4) \vdots 5$$
$$\Rightarrow 3a_1 + 2(a_2 + a_3 + a_4) \vdots 5 \Rightarrow a_1 \vdots 5.$$
Tương tự ta có: $a_2 \vdots 5,\ a_3 \vdots 5,\ a_4 \vdots 5$. Trong tập hợp các số tự nhiên từ $1$ đến $2020$ có $404$ số chia hết cho $5$. Do đó tập hợp các số tự nhiên chia hết cho $5$ từ $1$ đến $2020$ là tập hợp lớn nhất thỏa mãn yêu cầu của bài. Kết luận số cần tìm là $404$.

**Nhận xét.** Thay đổi một chút giả thiết, chúng ta có thể sáng tạo ra bài toán sau:

**Bài 4.3.** *Trong tập hợp các số tự nhiên từ $1$ đến $2020$ có thể chọn ra nhiều nhất bao nhiêu số phân biệt thỏa mãn tổng bốn số bất kỳ trong tập hợp các số được chọn đều chia hết cho $5$.*

## 5. Thí dụ 5

**Thí dụ 5.** *Cho $13$ số thực thỏa mãn điều kiện: Tổng của $6$ số bất kỳ trong chúng nhỏ hơn tổng của $7$ số còn lại. Chứng minh rằng tất cả các số đã cho đều dương.* *(Tuyển sinh lớp 10, Phổ thông Năng khiếu, ĐHQG TP. Hồ Chí Minh, năm học 2006 – 2007)*

**Phân tích.** Với điều kiện tổng $6$ số bất kỳ trong chúng nhỏ hơn tổng của $7$ số còn lại. Rất tự nhiên chúng ta nghĩ tới việc tổng $6$ số lớn nhất nhỏ hơn tổng $7$ số nhỏ nhất. Và chỉ cần chứng tỏ số nhỏ nhất trong $13$ số đó là số dương là xong. Do vậy việc sắp xếp thứ tự $13$ số là điều cần thiết.

**Lời giải.** Gọi $13$ số đã cho là: $a_1, a_2, a_3, \dots, a_{13}$. Không mất tính tổng quát, giả sử $a_1 \ge a_2 \ge a_3 \ge \dots \ge a_{13}$. Từ giả thiết:
$$a_1 + a_2 + \dots + a_6 < a_7 + a_8 + \dots + a_{13} \Rightarrow a_{13} > (a_1 + a_2 + \dots + a_6) - (a_7 + a_8 + \dots + a_{12}).$$
Mà $a_1 \ge a_2 \ge a_3 \ge \dots \ge a_{13}$ suy ra $a_{13} > 0$, điều phải chứng minh.

**Nhận xét.** Nếu ta đặc biệt hóa $13$ số thực thành $13$ số tự nhiên phân biệt và chú ý rằng $a_1 - a_7 \ge 6$. Ta sẽ được bài toán sau:

**Bài 5.1.** *Cho $13$ số tự nhiên phân biệt sao cho tổng của $7$ số bất kì trong chúng lớn hơn tổng của $6$ số còn lại. Chứng minh rằng tất cả $13$ số đã cho đều không nhỏ hơn $37$.*

**Nhận xét.** Lời giải bài 5.1 sẽ tương tự lời giải 5.2 sau đây:

**Bài 5.2.** *Cho $5$ số tự nhiên phân biệt sao cho tổng của ba số bất kì trong chúng lớn hơn tổng của hai số còn lại. Chứng minh rằng tất cả $5$ số đã cho đều không nhỏ hơn $5$.* *(Tuyển sinh lớp 10, THPT chuyên Thái Bình, năm học 2017 – 2018)*

**Lời giải.** Gọi $5$ số đã cho là $a_1, a_2, a_3, a_4, a_5$. Không mất tính tổng quát, giả sử $a_1 > a_2 > a_3 > a_4 > a_5$. Từ giả thiết:
$$a_1 + a_2 < a_3 + a_4 + a_5 \Rightarrow a_5 > (a_1 - a_3) + (a_2 - a_4).$$
Mà $a_1 - a_3 = a_1 - a_2 + a_2 - a_3 \ge 1 + 1 = 2$ và $a_2 - a_4 = a_2 - a_3 + a_3 - a_4 \ge 1 + 1 = 2$, suy ra:
$$a_5 > (a_1 - a_3) + (a_2 - a_4) \ge 2 + 2 = 4 \Rightarrow a_5 \ge 5.$$
Ta có điều phải chứng minh.

**Nhận xét.** Nếu ta thêm điều kiện thì bài toán sẽ đặc sắc và khó hơn.

**Bài 5.3.** *Cho $2k + 1$ số tự nhiên đôi một khác nhau ($k \ge 1;\ k \in \mathbb{N}^*$) thỏa mãn tổng của $k + 1$ số tự nhiên bất kì trong các số đã cho lớn hơn tổng của $k$ số còn lại cộng với $2020$. Chứng minh rằng mỗi số tự nhiên trong $2k + 1$ số đã cho lớn hơn $k^2 + 2020$.*

**Hướng dẫn giải.** Rõ ràng với mỗi $k \ge 1$ có vô số bộ $2k + 1$ số thỏa mãn điều kiện đã cho. Từ đó học sinh gặp khó khăn khi tìm lời giải cho bộ $2k + 1$ thỏa mãn điều kiện bài toán. Do mỗi bộ $2k + 1$ số tự nhiên hữu hạn nên có thể sắp xếp chúng theo thứ tự tăng dần: Giả sử
$$a_1 < a_2 < a_3 < \dots < a_{2k} < a_{2k+1} \quad (1).$$
Từ đó có thể diễn đạt lại bài toán như sau: Cho $2k + 1$ số tự nhiên thỏa mãn điều kiện $(1)$ và tổng của $k + 1$ số bất kỳ lấy trong $(1)$ lớn hơn tổng của $k$ số còn lại cộng với $2020$. Chứng minh rằng mỗi số trong các số lấy từ $(1)$ lớn hơn $k^2 + 2020$ (hoặc $k + 2020$).
Với cách diễn đạt trên sẽ xuất hiện ý tưởng chứng minh là chỉ ra $a_1 > k + 2020$. Nói cách khác, phải chứng tỏ số bé nhất lớn hơn $k + 2020$. Khi đó ta có kĩ thuật chứng minh như sau:
$$a_{k+2} + a_{k+3} + \dots + a_{2k+1} + 2020 < a_1 + a_2 + \dots + a_{k+1}$$
$$\Leftrightarrow (a_{k+2} - a_2) + (a_{k+3} - a_3) + \dots + (a_{2k+1} - a_{k+1}) + 2020 < a_1.$$
Do mỗi số hạng trong dấu ngoặc ở vế trái lớn hơn hoặc bằng $k$ (và ít nhất bằng $1$) và có $k$ số hạng trong ngoặc nên $a_1 > k^2 + 2020 > k + 2020$.

**Nhận xét.** Nếu ta thêm điều kiện đặc biệt, biết phần tử bé nhất thì bài toán sẽ lạ và khó hơn. Chẳng hạn:

**Bài 5.4.** *Cho tập hợp $A$ gồm $21$ phần tử là các số nguyên khác nhau thỏa mãn tổng $11$ phần tử bất kỳ lớn hơn tổng $10$ phần tử còn lại. Biết các số $101$ và $102$ thuộc tập $A$. Tìm tất cả các phần tử của $A$.* *(Thi học sinh giỏi lớp 9, TP. Hải Phòng, năm học 2016 – 2017)*

**Lời giải.** Giả sử $A = \{a_1; a_2; a_3; \dots; a_{21}\}$ với $a_1, a_2, a_3, \dots, a_{21} \in \mathbb{Z}$ và $a_1 < a_2 < a_3 < \dots < a_{21}$. Theo giả thiết ta có:
$$a_1 + a_2 + a_3 + \dots + a_{11} > a_{12} + a_{13} + \dots + a_{21}$$
$$\Leftrightarrow a_1 > a_{12} - a_2 + a_{13} - a_3 + \dots + a_{21} - a_{11} \quad (1).$$
Mặt khác với $x, y \in \mathbb{Z}$ và $x < y$ thì $y \ge x + 1$, suy ra: $a_{12} - a_2 \ge 10,\ a_{13} - a_3 \ge 10,\ \dots,\ a_{21} - a_{11} \ge 10$ $(2)$.
Nên từ $(1)$ suy ra: $a_1 > 10 + 10 + \dots + 10 = 100 \Rightarrow a_1 = 101$ (vì $101 \in A$).
$$\Rightarrow 101 > a_{12} - a_2 + a_{13} - a_3 + \dots + a_{21} - a_{11} \ge 100 \Rightarrow a_{12} - a_2 + a_{13} - a_3 + \dots + a_{21} - a_{11} = 100.$$
Kết hợp với $(2)$ ta được:
$$a_{12} - a_2 = a_{13} - a_3 = \dots = a_{21} - a_{11} = 10 \quad (3).$$
$$\Rightarrow 10 = a_{12} - a_2 = (a_{12} - a_{11}) + (a_{11} - a_{10}) + \dots + (a_3 - a_2) \ge 10$$
$$\Rightarrow a_{12} - a_{11} = a_{11} - a_{10} = \dots = a_3 - a_2 = 1 \quad (4).$$
Ta có $a_1 = 101$ mà $102 \in A \Rightarrow a_2 = 102$. Kết hợp với $(3)$ và $(4)$ suy ra:
$$A = \{101, 102, 103, \dots, 121\}.$$

**Bài 5.5.** *Cho $21$ số nguyên đôi một khác nhau thỏa mãn điều kiện tổng của $11$ số tùy ý trong chúng luôn lớn hơn tổng của $10$ số còn lại. Biết trong $21$ số này có một số bằng $101$ và số lớn nhất bằng $2014$. Tìm $19$ số còn lại.*

**Lời giải.** Gọi $21$ số nguyên đó là $a_1, a_2, \dots, a_{20}, a_{21}$ và giả sử rằng $a_1 < a_2 < a_3 < \dots < a_{20} < a_{21}$ thì $a_{21} = 2014$. Theo giả thiết ta có:
$$a_1 + a_2 + a_3 + \dots + a_{11} > a_{12} + a_{13} + \dots + a_{21}$$
nên $a_1 > (a_{12} - a_2) + (a_{13} - a_3) + \dots + (a_{21} - a_{11})$.
Mỗi hiệu số ở vế phải bất đẳng thức không nhỏ hơn $10$ và có $10$ hiệu số nên $a_1 > 100$, suy ra $a_1 \ge 101$.
Vì $a_1$ là số nguyên nhỏ nhất nên $a_1 = 101$ và $100 \ge (a_{12} - a_2) + (a_{13} - a_3) + \dots + (a_{21} - a_{11}) \ge 100$.
Suy ra $10$ hiệu số này đều bằng $10$. Do đó: $a_{11} = a_{21} - 10 = 2014 - 10 = 2004$.
Từ $a_{11} = 2004$ đến $a_{21} = 2014$ có $11$ số khác nhau nên dãy số $a_{12}, a_{13}, \dots, a_{20}$ là dãy các số nguyên liên tiếp $a_{12} = 2005,\ a_{13} = 2006,\ \dots,\ a_{20} = 2013$, suy ra:
$$a_2 = a_{12} - 10 = 2005 - 10 = 1995,\quad a_3 = a_{13} - 10 = 2006 - 10 = 1996,\ \dots,\ a_{10} = a_{20} - 10 = 2013 - 10 = 2003.$$
Vậy $19$ số phải tìm là các số nguyên liên tiếp từ $1995$ đến $2013$.

**Bài 5.6.** *Cho $5$ số nguyên phân biệt sao cho tổng của ba số bất kì trong chúng lớn hơn tổng của hai số còn lại. Tìm giá trị nhỏ nhất của tích $5$ số nguyên đó.*

**Bài 5.7.** *Cho tập hợp $A$ gồm $41$ phần tử là các số nguyên khác nhau thỏa mãn tổng $21$ phần tử bất kỳ lớn hơn tổng $20$ phần tử còn lại. Biết các số $401$ và $402$ thuộc tập $A$. Tìm tất cả các phần tử của $A$.* *(Thi học sinh giỏi lớp 9, tỉnh Kon Tum, năm học 2019 – 2020)*

## 6. Thí dụ 6

**Thí dụ 6.** *Cho $7$ số nguyên dương khác nhau mà mỗi số không vượt quá $1706$. Chứng minh rằng tồn tại trong chúng ba số $a, b, c$ sao cho $a < b + c < 4a$.*

**Lời giải.** Xét $7$ số nguyên dương khác nhau mà mỗi số không vượt quá $1706$. Không giảm tính tổng quát, giả sử $7$ số đã cho là:
$$a_1 < a_2 < a_3 < a_4 < a_5 < a_6 < a_7.$$
Giả sử không tồn tại trong chúng ba số $a, b, c$ nào mà $a < b + c < 4a$. Điều này nghĩa là, với mọi $3$ số $a, b, c$ trong chúng thì $a \ge b + c$ hoặc $b + c \ge 4a$. Rõ ràng trường hợp $a \ge b + c$ là không thể xảy ra (khi chọn $b + c > a$). Xét trường hợp $b + c \ge 4a$. Ta có:
$$\begin{aligned}
a_2 &\ge a_1 + 1; \\
a_3 + a_1 &\ge 4a_2 \ge 4(a_1 + 1) \Rightarrow a_3 \ge 3a_1 + 4; \\
a_4 + a_1 &\ge 4a_3 \ge 4(3a_1 + 4) \Rightarrow a_4 \ge 11a_1 + 16; \\
a_5 + a_1 &\ge 4a_4 \ge 4(11a_1 + 16) \Rightarrow a_5 \ge 43a_1 + 64; \\
a_6 + a_1 &\ge 4a_5 \ge 4(43a_1 + 64) \Rightarrow a_6 \ge 171a_1 + 256; \\
a_7 + a_1 &\ge 4a_6 \ge 4(171a_1 + 256) \Rightarrow a_7 \ge 683a_1 + 1024 \ge 683 \cdot 1 + 1024 = 1707 \quad (\text{do } a_1 \ge 1),
\end{aligned}$$
mâu thuẫn với $a_7 \le 1706$. Vậy giả sử trên là sai. Do đó trong $7$ số nguyên dương khác nhau mà mỗi số không vượt quá $1706$ luôn tìm được $3$ số $a, b, c$ thỏa mãn $a < b + c < 4a$.

**Nhận xét.** Thay đổi một chút kết luận, chúng ta có thể sáng tạo ra bài toán sau:

**Bài 6.1.** *Cho $7$ số nguyên dương khác nhau mà mỗi số không vượt quá $364$. Chứng minh rằng tồn tại trong chúng ba số $a, b, c$ sao cho $a < b + c < 3a$.*

**Lời giải.** Xét $7$ số nguyên dương khác nhau mà mỗi số không vượt quá $364$. Không giảm tính tổng quát, giả sử $7$ số đã cho là:
$$a_1 < a_2 < a_3 < a_4 < a_5 < a_6 < a_7.$$
Giả sử không tồn tại trong chúng ba số $a, b, c$ nào mà $a < b + c < 3a$. Điều này nghĩa là, với mọi $3$ số $a, b, c$ trong chúng thì $a \ge b + c$ hoặc $b + c \ge 3a$. Rõ ràng trường hợp $a \ge b + c$ là không thể xảy ra. Xét trường hợp $b + c \ge 3a$. Ta có:
$$\begin{aligned}
a_2 &\ge a_1 + 1; \\
a_3 + a_1 &\ge 3a_2 \ge 3(a_1 + 1) \Rightarrow a_3 \ge 2a_1 + 3; \\
a_4 + a_1 &\ge 3a_3 \ge 3(2a_1 + 3) \Rightarrow a_4 \ge 5a_1 + 9; \\
a_5 + a_1 &\ge 3a_4 \ge 3(5a_1 + 9) \Rightarrow a_5 \ge 14a_1 + 27; \\
a_6 + a_1 &\ge 3a_5 \ge 3(14a_1 + 27) \Rightarrow a_6 \ge 41a_1 + 81; \\
a_7 + a_1 &\ge 3a_6 \ge 3(41a_1 + 81) \Rightarrow a_7 \ge 122a_1 + 243 \ge 122 \cdot 1 + 243 = 365 \quad (\text{do } a_1 \ge 1),
\end{aligned}$$
mâu thuẫn với $a_7 \le 364$. Vậy giả sử trên là sai. Do đó trong $7$ số nguyên dương khác nhau mà mỗi số không vượt quá $364$ luôn tìm được $3$ số $a, b, c$ thỏa mãn $a < b + c < 3a$.

**Nhận xét.** Tương tự như trên, chúng ta có thể giải được bài toán sau:

**Bài 1.** *Cho $8$ số nguyên dương khác nhau mà mỗi số không vượt quá $1097$. Chứng minh rằng tồn tại trong chúng ba số $a, b, c$ sao cho $a < b + c < 3a$.*

**Bài 2.** *Cho $7$ số nguyên dương khác nhau mà mỗi số không vượt quá $32$. Chứng minh rằng tồn tại trong chúng ba số $a, b, c$ sao cho $a < b + c < 2a$.*

**Nhận xét.** Nếu ta giữ nguyên kết luận của thí dụ 6, ta tổng quát giả thiết thì được bài toán sau:

**Bài 7.4.** *Cho $n$ số nguyên dương khác nhau $(n > 3)$ mà mỗi số không vượt quá $\dfrac{5 \cdot 4^{n-2} - 2}{3}$. Chứng minh rằng tồn tại trong chúng ba số $a, b, c$ sao cho $a < b + c < 4a$.*
