---
layout: thtt_article
title: "Phương pháp giải bài toán về tạo số"
slug: "06-phuong-phap-giai-bai-toan-ve-tao-so"
section: "Phương pháp giải toán"
author: "Nguyễn Anh Dũng (Hà Nội)"
issue: 324
month: "06"
year: 2004
magazine_pages: "6–7"
pages: "6–7"
lang: vi
permalink: /thtt/324/06-phuong-phap-giai-bai-toan-ve-tao-so/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/324/photos/banner-phuong-phap-giai-toan.webp' | relative_url }}" alt="Chuyên mục Phương pháp giải toán">
</figure>

Trong các kì thi tuyển sinh Đại học, Cao đẳng và tốt nghiệp phổ thông ta thường gặp các bài toán về tính số các số tạo thành từ một số chữ số (CS) cho trước và thỏa mãn một điều kiện nào đó. Trong bài này ta quy ước, khi nói cho tập hợp gồm $n$ CS, thì đó là các CS đôi một khác nhau thuộc tập hợp $\{0, 1, \dots, 9\}$ với $n \le 10$ và một số có $m$ CS thì đó là số tự nhiên có CS đầu khác $0$. Khi giải các bài toán loại này ta thường dùng các mệnh đề (MĐ) sau:

Giả sử $m, n$ là các số nguyên dương với $m \le n$ thì:

1. Số cách viết $m$ trong $n$ CS khác nhau vào $m$ vị trí định trước là $A_n^m$.
2. Số cách viết $m$ CS khác nhau trong $n$ vị trí định trước là $A_n^m$ (ở $n - m$ vị trí còn lại không thay đổi chữ số).
3. Số cách viết $m$ CS giống nhau trong $n$ vị trí định trước là $C_n^{n-m} = C_n^m$.
4. Cho tập hợp gồm $n$ CS, trong đó có CS $0$, số các số có $m$ CS tạo thành từ chúng là $(n - 1)A_{n-1}^{m-1}$.

*Thực vậy*, có $(n - 1)$ cách chọn CS đứng đầu, sau đó áp dụng MĐ 2.

Sau đây là các dạng toán thường gặp.

### Dạng 1. Số tạo thành chứa các chữ số định trước

*Cho tập hợp gồm $n$ CS, trong đó có CS $0$, từ chúng viết được bao nhiêu số có $m$ CS khác nhau sao cho trong đó có $k$ CS định trước (thuộc $n$ CS trên) với $k < m \le n$.*

**Cách giải.** Số tạo thành gồm $m$ vị trí $\overline{a_1 a_2 \dots a_m}$. Gọi tập hợp $k$ CS định trước là $X$. Ta xét hai bài toán nhỏ theo các khả năng của giả thiết về tập hợp $X$ và chữ số $0$ như sau:

**1) Trong $X$ chứa CS $0$**

Ta có $(m - 1)$ cách chọn vị trí cho số $0$; số cách chọn $(k - 1)$ CS khác $0$ thuộc $X$ trong $(m - 1)$ vị trí còn lại là $A_{m-1}^{k-1}$ theo MĐ (2); số cách chọn $(m - k)$ trong số $(n - k)$ CS không thuộc $X$ cho $(m - k)$ vị trí còn lại là $A_{n-k}^{m-k}$ theo MĐ (1).

Theo quy tắc nhân, ta được số các số đó là:

$$S = (m - 1) \cdot A_{m-1}^{k-1} \cdot A_{n-k}^{m-k}.$$

**2) Trong $X$ không chứa CS $0$**

Ta tính theo các bước:

*Bước 1.* Tính số các số tạo thành chứa CS $0$.

Lần lượt có $(m - 1)$ cách chọn vị trí cho $0$; số cách viết $k$ CS thuộc $X$ vào $(m - 1)$ vị trí còn lại là $A_{m-1}^k$ theo MĐ (2); số cách chọn $(m - k - 1)$ trong số $(n - k - 1)$ CS khác $0$ mà không thuộc $X$ vào $(m - k - 1)$ vị trí còn lại là $A_{n-k-1}^{m-k-1}$ theo MĐ (1).

Theo quy tắc nhân, ta được số các số đó là:

$$S_1 = (m - 1) \cdot A_{m-1}^k \cdot A_{n-k-1}^{m-k-1}.$$

*Bước 2.* Tính số các số tạo thành không chứa CS $0$:

Số cách viết $k$ CS thuộc $X$ trong $m$ vị trí là $A_m^k$ theo MĐ (2); số cách chọn $(m - k)$ trong số $(n - k - 1)$ CS khác $0$ mà không thuộc $X$ cho $(m - k)$ vị trí còn lại là $A_{n-k-1}^{m-k}$ theo MĐ (1).

Theo quy tắc nhân, ta được số các số đó là:

$$S_2 = A_m^k \cdot A_{n-k-1}^{m-k}.$$

*Bước 3.* Theo quy tắc cộng, ta được số các số tạo thành thỏa mãn bài toán là: $S = S_1 + S_2$.

### Dạng 2. Số tạo thành không chứa hai chữ số định trước cạnh nhau

*Cho tập hợp gồm $n$ CS, từ chúng viết được bao nhiêu số có $m$ ($m \le n$) CS khác nhau mà trong đó có hai CS định trước nào đó không đứng cạnh nhau.*

**Cách giải.** Số tạo thành có dạng $\overline{a_1 a_2 \dots a_m}$ và 2 CS định trước là $x, y$ (thuộc $n$ CS đã cho). Ta xét ba bài toán nhỏ theo các khả năng của giả thiết về chữ số $x, y$ và chữ số $0$ như sau:

**1) Nếu $n$ CS đã cho chứa chữ số $0$ và hai chữ số định trước $x, y$ khác $0$.**

*Bước 1.* Tính số các số tạo thành một cách bất kì: có $n - 1$ cách chọn vị trí cho chữ số $0$ (hay chữ số đầu khác $0$) và áp dụng MĐ (4) được số các số đó là $S_1 = (n - 1)A_{n-1}^{m-1}$.

*Bước 2.* Tính số các số có hai CS $x, y$ cạnh nhau theo thứ tự $\overline{xy}$ và $\overline{yx}$.

- *TH1.* $\overline{a_1 a_2} = \overline{xy}$. Khi đó mỗi số $\overline{a_3 \dots a_m}$ ứng với một chỉnh hợp chập $(m - 2)$ của $(n - 2)$ chữ số khác $x, y$. Số các số đó là $S_2 = A_{n-2}^{m-2}$, theo MĐ (1).
- *TH2.* $\overline{a_1 a_2} \ne \overline{xy}$. Lần lượt ta có: $(n - 3)$ cách chọn CS cho $a_1$ khác $0, x, y$; $(m - 2)$ cách chọn vị trí cho $\overline{xy}$; số cách chọn $(m - 3)$ trong $(n - 3)$ CS còn lại khác $a_1, x, y$ cho $(m - 3)$ vị trí còn lại là $A_{n-3}^{m-3}$ theo MĐ (1). Theo quy tắc nhân, số các số đó là: $S_3 = (n - 3)(m - 2)A_{n-3}^{m-3}$.

Từ hai trường hợp trên, ta được số các số có chứa $\overline{xy}$ là $S_2 + S_3$. Tương tự có $S_2 + S_3$ số chứa $\overline{yx}$.

*Bước 3.* Vậy số các số thỏa mãn bài toán là:

$$S = S_1 - 2(S_2 + S_3).$$

**2) Nếu $n$ CS đã cho chứa chữ số $0$ và một trong hai chữ số định trước bằng $0$.**

Bạn đọc tự giải theo các bước sau:

- *Bước 1.* Tính số các số tạo thành một cách bất kì: $S_1 = (n - 1) \cdot A_{n-1}^{m-1}$.
- *Bước 2.* Tính số các số có $x, y$ cạnh nhau: $S_2 = (2m - 3) A_{n-2}^{m-2}$.

Số các số thỏa mãn bài toán là $S = S_1 - S_2$.

**3) $n$ CS đã cho không có chữ số $0$.**

Bạn đọc tự giải được $S = A_n^m - 2(m - 1) \cdot A_{n-2}^{m-2}$.

### Dạng 3. Số tạo thành chứa chữ số lặp lại

Trước hết ta xét ví dụ cụ thể:

**Ví dụ:** *Có bao nhiêu số tự nhiên có $6$ CS sao cho trong đó có một CS xuất hiện ba lần, một CS khác xuất hiện hai lần và một CS khác với hai CS trên.*

*Lời giải.* Nếu kể cả trường hợp CS $0$ đứng đầu, lần lượt:

Có $10$ cách chọn chữ số xuất hiện $3$ lần và có $C_6^3$ cách chọn $3$ trong $6$ vị trí cho CS đó. Sau đó có $9$ cách chọn chữ số xuất hiện $2$ lần (khác với CS trên) và có $C_3^2$ cách chọn $2$ trong $3$ vị trí còn lại cho CS đó. Tiếp theo có $8$ cách chọn CS cho vị trí còn lại cuối cùng. Ta được số các số đó là:

$$S = 10 \cdot C_6^3 \cdot 9 \cdot C_3^2 \cdot 8 = 720 \cdot C_6^3 \cdot C_3^2.$$

Vì vai trò của $10$ CS $0, 1, \dots, 9$ như nhau nên số các số có CS đứng đầu khác $0$ thỏa mãn bài toán là $\dfrac{9S}{10} = 648 \cdot C_6^3 \cdot C_3^2$.

**Bài toán tổng quát:** *Cho tập hợp gồm $n$ CS, từ chúng viết được bao nhiêu số có $m$ CS sao cho trong đó có một CS xuất hiện $k$ lần, một CS khác xuất hiện $q$ lần với $k + q = m$.*

*Cách giải.* Ta xét hai bài toán nhỏ dưới đây:

1. *Nếu $n$ CS đã cho có chữ số $0$*
   - *Bước 1.* Nếu kể cả trường hợp CS $0$ đứng đầu, ta thấy: có $n$ cách chọn chữ số xuất hiện $k$ lần và có $C_m^k$ cách chọn $k$ trong $m$ vị trí cho CS đó. Sau đó có $n - 1$ cách chọn chữ số xuất hiện $q$ lần (khác với CS trên) và có $C_{m-k}^q$ cách chọn $q$ trong $m - k$ vị trí còn lại cho CS đó. Theo quy tắc nhân, ta tính được số các số đó là: $S = n \cdot C_m^k \cdot (n - 1) \cdot C_{m-k}^q$.
   - *Bước 2.* Vì vai trò của $n$ CS như nhau nên số các số có CS đứng đầu khác $0$ thỏa mãn bài toán là: $\dfrac{(n - 1) \cdot S}{n}$.
2. *$n$ CS đã cho không có chữ số $0$.* Bạn đọc tự giải được $S = n \cdot C_m^k \cdot (n - 1) \cdot C_{m-k}^q$.

Ta có thể mở rộng bài toán tổng quát cho $t$ chữ số trong đó mỗi chữ số xuất hiện lần lượt $k_1, k_2, \dots, k_t$ lần.

### Bài tập

1. Có bao nhiêu số tự nhiên nhỏ hơn $35400$ và có $5$ chữ số khác nhau.
2. Cho các CS $0, 1, 2, 3, 4, 5, 6$. Từ chúng viết được bao nhiêu số có $5$ CS khác nhau sao cho số tạo thành là một số chẵn.
3. Cho các CS $0, 1, 2, 3, 4, 5, 6, 7$. Từ chúng viết được bao nhiêu số có $8$ CS khác nhau sao cho trong đó có CS $1$ đứng phía trước CS $2$.
