---
layout: thtt_article
title: "Định lí nhỏ Fermat (Tiếp theo kì trước)"
slug: "08-dinh-li-nho-fermat"
section: "Từ kho tàng toán học"
author: "Trần Nam Dũng (GV ĐHKHTN TP. Hồ Chí Minh)"
issue: 416
month: "02"
year: 2012
magazine_pages: "12–15"
pages: "12–15"
lang: vi
permalink: /thtt/416/08-dinh-li-nho-fermat/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/416/photos/header-khotang.webp' | relative_url }}" alt="Từ kho tàng toán học">
</figure>

## Định lí Erdős–Ginzburg–Zieve

**Định lí.** *Từ $2n - 1$ số nguyên bất kì luôn tìm được $n$ số có tổng chia hết cho $n$.*

**Chứng minh.** Với $n$ nhỏ, định lí có thể chứng minh khá dễ dàng bằng cách xét các trường hợp. Ví dụ, với $n = 3$, ta chia 5 số nguyên vào 3 nhóm, nhóm chia 3 dư 0, nhóm chia 3 dư 1 và nhóm chia 3 dư 2. Nếu mỗi nhóm đều chứa ít nhất 1 số thì chọn từ 3 nhóm, mỗi nhóm một số, ta được 3 số cần tìm. Nếu có 1 nhóm nào đó rỗng thì sẽ có ít nhất 1 nhóm có 3 số và đó chính là 3 số cần tìm.

Với $n = 5$, có thể lặp lại cách chứng minh tương tự, tuy nhiên số trường hợp cần xét sẽ nhiều hơn.

Nếu $n$ là hợp số, chẳng hạn $n = 9$, có thể sử dụng cách sau: Áp dụng kết quả với $n = 3$, từ 17 số $\{a_1, a_2, \dots, a_{17}\}$ dĩ nhiên có thể chọn ra 3 số có tổng chia hết cho 3. Không mất tính tổng quát, giả sử đó là $a_1, a_2, a_3$. Tiếp theo, từ 14 số $\{a_4, a_5, \dots, a_{17}\}$, có thể chọn ra 3 số có tổng chia hết cho 3, giả sử đó là $a_4, a_5, a_6$. Tiếp tục như vậy, ta được các bộ ba số có tổng chia hết cho 3, mà bằng cách đánh số lại nếu cần, giả sử đó là $(a_7, a_8, a_9)$, $(a_{10}, a_{11}, a_{12})$, $(a_{13}, a_{14}, a_{15})$. Xét các số

$$s_1 = \frac{a_1 + a_2 + a_3}{3}, \quad s_2 = \frac{a_4 + a_5 + a_6}{3}, \quad s_3 = \frac{a_7 + a_8 + a_9}{3},$$

$$s_4 = \frac{a_{10} + a_{11} + a_{12}}{3}, \quad s_5 = \frac{a_{13} + a_{14} + a_{15}}{3}.$$

Theo cách xây dựng, 5 số $s_1, s_2, \dots, s_5$ là các số nguyên. Áp dụng kết quả với $n = 3$, suy ra tồn tại 3 số trong 5 số này có tổng chia hết cho 3. Không mất tính tổng quát, giả sử đó là $s_1, s_2, s_3$. Khi đó $a_1 + a_2 + a_3 + \dots + a_9 = 3(s_1 + s_2 + s_3)$ chia hết cho 9 (đpcm).

Bằng cách làm tương tự, ta thấy rằng nếu định lí đã đúng với $n = p$ và $n = q$ thì nó cũng đúng với $n = pq$. Như vậy, ta chỉ cần chứng minh bài toán đúng với $n = p$ là số nguyên tố. Thật vậy, giả sử ngược lại, tồn tại $2p - 1$ số nguyên $a_1, a_2, \dots, a_{2p-1}$ sao cho mọi tổng con gồm $p$ phần tử của nó đều không chia hết cho $p$. Khi đó, theo định lí nhỏ Fermat ta có

$$(a_{i_1} + a_{i_2} + \dots + a_{i_p})^{p-1} \equiv 1 \pmod{p}.$$

Từ đó ta có

$$\sum_{1 \le i_1 < i_2 < \dots < i_p \le 2p-1} (a_{i_1} + a_{i_2} + \dots + a_{i_p})^{p-1} \equiv C_{2p-1}^p \pmod{p}$$

(do có $C_{2p-1}^p$ tổng ở vế trái).

Ta có $C_{2p-1}^p$ không chia hết cho $p$. Vì thế sẽ suy ra điều mâu thuẫn nếu chứng minh được rằng vế trái chia hết cho $p$. Ta chứng minh điều này bằng cách chứng tỏ rằng, trong khai triển tổng vế trái, hệ số của $a_{i_1}^{s_1} \dots a_{i_k}^{s_k}$ với $s_1 + \dots + s_k = p - 1$ chia hết cho $p$.

Để có những số hạng như vậy, cần chọn thêm $p - k$ phần tử $i_{k+1}, \dots, i_p$ để bổ sung thành $p$ số và xét $(a_{i_1} + a_{i_2} + \dots + a_{i_p})^{p-1}$. Khai triển biểu thức này, ta được hệ số của $a_{i_1}^{s_1} \dots a_{i_k}^{s_k}$ là $\frac{(p-1)!}{s_1! \dots s_k!}$.

Có $C_{2p-1-k}^{p-k}$ cách bổ sung, do đó hệ số của $a_{i_1}^{s_1} \dots a_{i_k}^{s_k}$ trong khai triển ở vế trái là

$$C_{2p-1-k}^{p-k} \frac{(p-1)!}{s_1! \dots s_k!}.$$

Chú ý rằng $1 \le k \le p - 1$ nên

$$C_{2p-1-k}^{p-k} = \frac{(2p-1-k)!}{(p-k)!(p-1)!}$$

chia hết cho $p$. Từ đó, tất cả các số hạng $a_{i_1}^{s_1} \dots a_{i_k}^{s_k}$ trong khai triển ở vế trái đều có hệ số chia hết cho $p$, tức là vế trái chia hết cho $p$. Mâu thuẫn này chứng tỏ điều giả sử là sai. Định lí được chứng minh cho $n = p$ và như vậy cho $n$ bất kì. $\blacksquare$

### Bài tập

**10.** Chứng minh rằng từ 5 số nguyên bất kì luôn tìm được một số hoặc một số số có tổng chia hết cho 5.

**11.** Chứng minh rằng từ 9 số nguyên bất kì luôn tìm được 5 số có tổng chia hết cho 5.

**12*.** Cho $p$ là số nguyên tố và $a, b, c$ là các số nguyên bất kì. Chứng minh rằng tồn tại các số nguyên $x, y, z$ không đồng thời chia hết cho $p$ sao cho $ax^2 + by^2 + cz^2$ chia hết cho $p$.
*Hướng dẫn.* Nếu $ax^2 + by^2 + cz^2$ không chia hết cho $p$ thì $(ax^2 + by^2 + cz^2)^{p-1} \equiv 1 \pmod{p}$.

## Định lí Lucas

Ta nhận thấy rằng tất cả các số trong dòng thứ 3 và dòng thứ 7 của tam giác Pascal đều lẻ:

```
1
1  1
1  2  1
1  3  3  1
1  4  6  4  1
1  5 10 10  5  1
1  6 15 20 15  6  1
1  7 21 35 35 21  7  1
```

Nhận xét này có thể phát biểu thành một kết quả tổng quát: *Các hệ số nhị thức $C_n^k$ lẻ với mọi $k = 0, 1, \dots, n$, khi và chỉ khi $n$ có dạng $n = 2^m - 1$.* Và kết quả này lại chỉ là một trường hợp riêng của định lí Lucas sau:

**Định lí Lucas.** *Cho $m, n$ là hai số tự nhiên và $p$ là một số nguyên tố. Giả sử*

$$m = m_k \cdot p^k + m_{k-1} \cdot p^{k-1} + \dots + m_2 \cdot p^2 + m_1 p + m_0;$$

$$n = n_k \cdot p^k + n_{k-1} \cdot p^{k-1} + \dots + n_2 \cdot p^2 + n_1 p + n_0.$$

*Khi đó*

$$C_m^n \equiv \prod_{i=0}^{k} C_{m_i}^{n_i} \pmod{p}$$

*(quy ước rằng $C_b^a = 0$ với $a > b$).*

**Chứng minh.** Không mất tính tổng quát, giả sử $m > n$ (nếu $m = n$ thì bổ đề hiển nhiên đúng).

Ta thấy $(p, i) = 1$, $i = \overline{1, p-1}$ nên

$$C_p^k = \frac{p!}{k!(p-k)!} = p \cdot \frac{(p-1)!}{k!(p-k)!} \,\vdots\, p, \quad \text{tức là } C_p^k \equiv 0 \pmod{p},\; k = \overline{1, p-1}.$$

Ta có

$$(x + 1)^p = x^p + 1 + \sum_{i=1}^{p-1} C_p^i \cdot x^{p-i} \equiv x^p + 1 \pmod{p}. \tag{*}$$

Ta sẽ chứng minh nhận xét $(x + 1)^{p^j} \equiv x^{p^j} + 1 \pmod{p}, \forall j \in \mathbb{N}^*$ bằng quy nạp. Thật vậy:

- Với $j = 1$, nhận xét đúng theo $(*)$.
- Giả sử nhận xét này đúng với $j = h \ge 1$. Ta chứng minh nó cũng đúng với $j = h + 1$. Ta có $(x + 1)^{p^h} \equiv x^{p^h} + 1 \pmod{p}$. Suy ra

$$\left((x + 1)^{p^h}\right)^p \equiv \left(x^{p^h}\right)^p + 1 \pmod{p} \Rightarrow (x + 1)^{p^{h+1}} \equiv x^{p^{h+1}} + 1 \pmod{p}.$$

Do đó nhận xét đúng với $j = h + 1$. Theo nguyên lí quy nạp, nhận xét được chứng minh.

Ta xét khai triển

$$(1 + x)^m = (1 + x)^{\sum_{i=0}^{k} m_i \cdot p^i} \equiv \prod_{i=0}^{k} (1 + x^{p^i})^{m_i} \pmod{p},$$

nên

$$(1 + x)^m \equiv \prod_{i=0}^{k} \sum_{j=0}^{m_i} C_{m_i}^j x^{j \cdot p^i} \pmod{p}.$$

Hệ số của $x^n$ ở $(1 + x)^m$ là $C_m^n$; do biểu diễn $n = n_k \cdot p^k + n_{k-1} \cdot p^{k-1} + \dots + n_2 \cdot p^2 + n_1 \cdot p + n_0$ là duy nhất nên hệ số của $x^n$ ở $\prod_{i=0}^{k} \sum_{j=0}^{m_i} C_{m_i}^j x^{j \cdot p^i}$ là $\prod_{i=0}^{k} C_{m_i}^{n_i}$. Từ đó $C_m^n \equiv \prod_{i=0}^{k} C_{m_i}^{n_i} \pmod{p}$. Định lí được chứng minh. $\blacksquare$

Ta có thể thấy rất rõ ý tưởng chứng minh định lí Lucas cũng xuất phát từ tính chất $C_p^k$ chia hết cho $p$ nếu $p$ là số nguyên tố và $k \in \{1, 2, \dots, p-1\}$.

### Bài tập

**13.** Cho số nguyên dương $n$. Chứng minh rằng $C_n^k$ lẻ với mọi $k = 0, 1, \dots, n$ khi và chỉ khi $n$ có dạng $n = 2^m - 1$.

**14.** *(Vietnam TST 2010)* Gọi $S_n$ là tổng bình phương các hệ số trong khai triển của nhị thức $(1 + x)^n$; trong đó $n$ là số nguyên dương, $x$ là số thực bất kì. Chứng minh rằng $S_{2n} + 1$ không chia hết cho 3 với mọi $n$.

## Một số ứng dụng khác trong toán sơ cấp

Trong mục này, chúng tôi đưa ra một số định lí, bổ đề, bài toán có liên quan đến định lí nhỏ Fermat.

**Bổ đề 1.** *Số nguyên dạng $x^2 + 1$ không có ước nguyên tố dạng $4k + 3$.*

**Chứng minh.** Giả sử tồn tại $p = 4k + 3$ sao cho $x^2 + 1$ chia hết cho $p$, tức là $x^2 \equiv -1 \pmod{p}$.

Nâng hai vế lên lũy thừa $2k + 1$, ta có

$$x^{4k+2} \equiv -1 \pmod{p}.$$

Theo định lí nhỏ Fermat thì

$$x^{4k+2} \equiv 1 \pmod{p}.$$

Suy ra $2 \equiv 0 \pmod{p}$, mâu thuẫn. Vậy điều giả sử là sai, và ta có điều phải chứng minh. Chú ý số nguyên dạng $4k + 3$ có ít nhất một ước số dạng $4k + 3$, từ đó ta có:

**Hệ quả.** *Số nguyên dạng $x^2 + 1$ không có ước nguyên dương dạng $4k + 3$.*

Bổ đề 1 và hệ quả trên có những ứng dụng hết sức hiệu quả trong việc chứng minh sự vô nghiệm của một số phương trình Diophant.

### Bài tập

**15.** *(Euler)* Chứng minh rằng phương trình $4xy - x - y = z^2$ không có nghiệm nguyên dương.

**16.** *(Lebesgue)* Chứng minh rằng phương trình $x^2 - y^3 = 7$ không có nghiệm nguyên dương.

**17.** Chứng minh rằng có vô số số nguyên tố dạng $4k + 1$.

**Bổ đề 2.** *Chứng minh rằng số nguyên dạng $x^2 + 3$ không có ước số nguyên tố dạng $6k + 5$.*

**Chứng minh.** Giả sử ngược lại, tồn tại số nguyên $x$ và $p = 6k + 5$ sao cho $x^2 + 3 \equiv 0 \pmod{p}$.

Vì nếu $x$ thỏa mãn đồng dư thức trên thì $x + p$ cũng thỏa mãn đồng dư thức, nên có thể giả sử $x$ lẻ. Đặt $x = 2y + 1$ thì

$$4y^2 + 4y + 4 \equiv 0 \pmod{p} \Rightarrow y^2 + y + 1 \equiv 0 \pmod{p} \Rightarrow y^3 \equiv 1 \pmod{p} \Rightarrow y^{6k+3} \equiv 1 \pmod{p}.$$

Từ định lí nhỏ Fermat ta có $y^{6k+4} \equiv 1 \pmod{p}$ nên $y \equiv 1 \pmod{p}$, suy ra $3 \equiv 0 \pmod{p}$, mâu thuẫn. Vậy điều giả sử là sai và ta có điều phải chứng minh. $\blacksquare$

### Bài tập

**18.** Chứng minh có vô số số nguyên tố dạng $6k + 1$.

**Bài toán 2.** *Chứng minh rằng không tồn tại số lẻ $n$ lớn hơn 1 sao cho $3^n + 1$ chia hết cho $n$.*

**Lời giải.** Phản chứng. Giả sử tồn tại $n$ lẻ, $n > 1$ sao cho $3^n + 1$ chia hết cho $n$. Gọi $p$ là ước nguyên tố nhỏ nhất của $n$, khi đó $p$ lẻ và $3^n + 1 \equiv 0 \pmod{p}$. Suy ra $3^{2n} \equiv 1 \pmod{p}$.

Mặt khác, theo định lí nhỏ Fermat thì ta có $3^{p-1} \equiv 1 \pmod{p}$.

Vì $p$ là ước số nguyên tố nhỏ nhất của $n$ nên ta có $(n, p - 1) = 1$. Suy ra $(2n, p - 1) = 2$. Theo định lí Bezout, tồn tại các số nguyên $x, y$ sao cho $2nx + (p - 1)y = 2$. Áp dụng các đồng dư thức ở trên suy ra

$$3^2 = 3^{2nx + (p-1)y} \equiv 1 \pmod{p}.$$

Suy ra $8 \equiv 0 \pmod{p}$. Mâu thuẫn vì $p$ là số nguyên tố lẻ. Vậy điều giả sử là sai và ta có điều phải chứng minh. $\blacksquare$

**Bài toán 3.** *Chứng minh rằng mọi ước số nguyên tố của số $F_n = 2^{2^n} + 1$ có số dư bằng 1 khi chia cho $2^{n+1}$.*

**Lời giải.** Giả sử $F_n = 2^{2^n} + 1$ chia hết cho số nguyên tố $p$. Khi đó $2^{2^{n+1}} \equiv 1 \pmod{p}$.

Gọi $h$ là số nguyên dương nhỏ nhất sao cho $2^h \equiv 1 \pmod{p}$. Khi đó do $2^{2^{n+1}} \equiv 1 \pmod{p}$ nên $2^{n+1} \,\vdots\, h$, suy ra $h = 2^k$. Nếu $k \le n$ thì từ đây ta suy ra $2^{2^n} \equiv 1 \pmod{p}$, mâu thuẫn với điều kiện $2^{2^n} \equiv -1 \pmod{p}$. Vậy $h = 2^{n+1}$.

Từ định lí nhỏ Fermat có $2^{p-1} \equiv 1 \pmod{p}$. Từ định nghĩa của $h$ suy ra $p - 1$ chia hết cho $h = 2^{n+1}$ và đó chính là điều phải chứng minh. $\blacksquare$

### Bài tập

**19.** *(VMO 2001)* Cho số nguyên dương $n$ và cho hai số nguyên nguyên tố cùng nhau $a, b$ lớn hơn 1. Giả sử $p, q$ là hai ước lẻ lớn hơn 1 của $a^{6^n} + b^{6^n}$. Hãy tìm số dư trong phép chia $p^{6^n} + q^{6^n}$ cho $6 \cdot 12^n$.

**20.** Chứng minh rằng phương trình $x^7 + y^7 = 1998^z$ không có nghiệm nguyên dương.

**21.** Cho $k$ là một số nguyên dương lớn hơn 1. Chứng minh rằng tồn tại vô số số nguyên dương $n$ sao cho $2^{2^n} + k$ là hợp số.

**22.** *(VMO 2011)* Cho dãy số nguyên $(a_n)$ xác định bởi $a_0 = 1, a_1 = -1$, $a_n = 6a_{n-1} + 5a_{n-2}$ với mọi $n \ge 2$. Chứng minh rằng $a_{2012} - 2010$ chia hết cho 2011.

## Hệ mã RSA

Với sự bùng nổ của Internet, các giao thức giao dịch điện tử đã trở thành một thành phần không thể thiếu được trong đời sống, những khái niệm như thanh toán điện tử, ngân hàng điện tử, chữ kí điện tử... đã trở nên quen thuộc. Và nền tảng bảo mật của các giao thức điện tử đó là các hệ thống mã công khai mà thông dụng và nổi bật nhất là hệ mã RSA do ba nhà toán học Rivest, Shamir và Adleman đề xuất vào năm 1978. Cơ sở toán học của thuật toán này chính là định lí Euler.

Thuật toán được xây dựng như sau: Người ta lấy hai số nguyên tố đủ lớn $p, q$ và tính $n = p \cdot q$; $\varphi(n) = (p - 1)(q - 1)$. Sau đó người ta chọn một số nguyên dương $e$ sao cho $(e, \varphi(n)) = 1$. Cặp $(e, n)$ được công khai và là khóa lập mã. Người ta dùng thuật toán Euclide tìm được số nguyên dương $d$ sao cho $e \cdot d \equiv 1 \pmod{\varphi(n)}$. $d$ sẽ là khóa bí mật, dùng để giải mã; $p, q, \varphi(n)$ và $d$ được giữ bí mật.

Để lập mã, với văn bản cần mã hóa là $P$, người ta tính $C = P^e \pmod{n}$. $C$ chính là văn bản đã được mã hóa.

Sau khi nhận được văn bản đã được mã hóa $C$, muốn tìm lại $P$, người ta tính $C^d \pmod{n}$ thì có $C^d = (P^e)^d = P^{ed} = P^{1 + k\varphi(n)} \equiv P \pmod{n}$ (theo định lí Euler).

Tính an toàn của hệ mã RSA dựa trên độ khó của hai bài toán sau:

1) Nếu biết $P^e \pmod{n}$, $e$ và $n$ thì khó tìm được $P$ (bài toán logarith rời rạc).
2) Việc phân tích số nguyên dương $n$ ra thừa số nguyên tố (để tìm $p, q$, qua đó tìm được $\varphi(n)$ và sau đó tìm được $d$) là khó (bài toán phân tích ra thừa số).

Chính hệ mã RSA đã biến lí thuyết số từ một khoa học thuần túy lí thuyết thành một môn khoa học ứng dụng. Hiện nay, số học thuật toán là một môn học không thể thiếu được trong các khoa máy tính của các trường đại học.

### Bài tập

**23.** Cho $n = p \cdot q$. Chứng minh rằng nếu ta biết $n$ và $\varphi(n)$ thì ta biết được $p, q$. Từ đó suy ra độ khó của bài toán tìm $\varphi(n)$ tương đương với độ khó của bài toán phân tích $n$ ra thừa số.

## Trường hợp tổng quát – Cách chứng minh thứ ba đối với định lí nhỏ Fermat

Cách chứng minh thứ ba khá độc đáo. Bằng tổ hợp! Ta sẽ giải một bài toán đếm mà đáp số là $\frac{a^p - a}{p}$. Vì đáp số của một bài toán đếm phải là số tự nhiên, nên từ đây có $a^p - a$ chia hết cho $p$.

**Bài toán 4.** *Cho $p$ là số nguyên tố, $a$ là số nguyên dương. Ta chia đường tròn thành $p$ cung bằng nhau. Hỏi có bao nhiêu cách tô các cung bằng $a$ màu? Hai cách tô có thể thu được từ nhau qua một phép quay được coi là giống nhau.*

**Lời giải.** Nếu không tính đến điều kiện hai cách tô màu có thể thu được từ nhau qua một phép quay được coi là giống nhau thì ta có $a^p$ cách tô màu khác nhau (mỗi cung có $a$ cách tô). Có $a$ cách tô chỉ dùng một màu. Với mỗi cách tô loại này, các phép quay không cho ra cách tô mới. Còn lại $a^p - a$ cách tô sử dụng ít nhất hai màu. Với mỗi cách tô này, nếu quay các góc $\frac{2\pi}{p}, \frac{4\pi}{p}, \dots, \frac{2(p-1)\pi}{p}$ ta sẽ được $p - 1$ các cách tô khác (không tính đến điều kiện) đồng thời lại không tạo ra cách tô mới nếu tính đến điều kiện. Như vậy, số cách tô khác nhau theo đúng điều kiện chỉ bằng $\frac{1}{p}$ số cách tô không tính đến điều kiện.

Từ đó đáp số của bài toán là $a + \frac{a^p - a}{p}$.

Quay trở lại phép chứng minh định lí nhỏ Fermat, đáp số ở trên là kết quả của một bài toán đếm nên phải là số nguyên. Từ đó $a^p - a$ phải chia hết cho $p$ và định lí nhỏ Fermat được chứng minh. $\blacksquare$

Dưới đây chúng tôi nêu ra một số bài tập có thể giải được bằng phương pháp tương tự.

### Bài tập

**24.** Cho $p, q$ là hai số nguyên tố phân biệt, $a$ là số nguyên dương. Ta chia đường tròn thành $pq$ cung bằng nhau. Hỏi có bao nhiêu cách tô các cung bằng $a$ màu? Hai cách tô có thể thu được từ nhau qua một phép quay được coi là giống nhau.

**25.** *(VMO 2010)* Cho bảng $3 \times 3$ và $n$ là một số nguyên dương cho trước. Tìm số các cách tô màu không như nhau khi tô mỗi ô bởi 1 trong $n$ màu. Hai cách tô màu gọi là như nhau nếu 1 cách nhận được từ cách kia bởi 1 phép quay quanh tâm.
