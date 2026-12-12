---
layout: thtt_article
title: "Một số bổ đề đẹp về tính hữu tỷ của căn thức"
slug: "mot-so-bo-de-dep-ve-tinh-huu-ty-cua-can-thuc"
section: "Bạn đọc tìm tòi"
author: "Cao Minh Quang (GV THPT chuyên Nguyễn Bỉnh Khiêm, Vĩnh Long)"
issue: 589
month: 7
year: 2026
magazine_pages: "37–42"
pages: "37–42"
lang: vi
permalink: /thtt/589/mot-so-bo-de-dep-ve-tinh-huu-ty-cua-can-thuc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/589/photos/sec-bandoc.webp' | relative_url }}" alt="Chuyên mục Bạn đọc tìm tòi">
</figure>

**Tóm tắt.** Bài viết giới thiệu một số bổ đề đẹp về tính hữu tỉ của các biểu thức chứa căn thức. Từ các kết quả cơ bản về căn bậc hai của số nguyên và tổng các căn bậc hai, ta thu được nhiều công cụ hữu ích để chứng minh tính hữu tỉ, vô tỉ của các biểu thức căn thức trong số học sơ cấp. Bài viết cũng trình bày một số ứng dụng tiêu biểu và mở rộng cho trường hợp căn bậc ba.

Tác giả xin gửi lời cám ơn chân thành đến thầy *Nguyễn Tuấn Ngọc*, giáo viên Trường THPT chuyên Tiền Giang, tỉnh Đồng Tháp, vì đã có những góp ý quý báu giúp tác giả chỉnh lý và hoàn thiện lời giải bài toán 10 trong bài viết.

**Giới thiệu.** Trong số học sơ cấp, một trong những chủ đề thường gặp là xét tính hữu tỉ hoặc vô tỉ của các biểu thức chứa căn thức. Việc xác định tính chất này thường đòi hỏi lập luận chặt chẽ về quan hệ giữa số nguyên, số hữu tỉ và cấu trúc của các số dưới dấu căn. Các bổ đề dưới đây cung cấp những kết quả then chốt cho loại bài toán này. Chúng giúp trả lời các câu hỏi tự nhiên sau:

1. Khi nào căn bậc hai của một số nguyên là số hữu tỉ?
2. Khi tổng của hai căn bậc hai là số hữu tỉ thì điều gì xảy ra với từng căn?
3. Khi nào tổng hai căn bậc hai của các số nguyên có thể cho kết quả là số hữu tỉ?
4. Các ý tưởng trên có thể mở rộng đến căn bậc ba ra sao?

Những kết quả này không chỉ có giá trị lý thuyết mà còn xuất hiện thường xuyên trong các bài toán thi học sinh giỏi, các bài toán chứng minh tính hữu tỉ, vô tỉ và các phương trình chứa căn.

## 1. Ba bổ đề

**Bổ đề 1.** *Cho $n$ là một số nguyên không âm. Nếu $\sqrt{n}$ là một số hữu tỉ thì $\sqrt{n}$ là một số nguyên.*

*Chứng minh.* Trường hợp $n = 0$ thì hiển nhiên. Với $n \ge 1$, vì $\sqrt{n}$ là một số hữu tỉ nên ta viết $\sqrt{n} = \frac{p}{q}$, trong đó $p, q$ là các số nguyên dương và $(p, q) = 1$. Suy ra $n = \frac{p^2}{q^2}$. Vì $n$ là số nguyên nên $p^2$ chia hết cho $q^2$. Hơn nữa $(p, q) = 1$ nên $q = 1$ hay $n = p^2$. Khi đó $\sqrt{n} = p$ là một số nguyên.

Với bổ đề trên, ta có nhận xét: *Nếu $n$ là số nguyên không âm thì $\sqrt{n}$ hữu tỉ khi và chỉ khi $n$ là số chính phương.* Ngoài ra, bổ đề 1 có thể được mở rộng như sau: *Cho $n$ là một số nguyên không âm và $m$ là số nguyên dương, $m \ge 3$. Nếu $\sqrt[m]{n}$ là một số hữu tỉ thì $\sqrt[m]{n}$ cũng là một số nguyên.*

**Bổ đề 2.** *Cho $a, b$ là các số hữu tỉ không âm. Nếu $\sqrt{a} + \sqrt{b}$ là số hữu tỉ thì $\sqrt{a}, \sqrt{b}$ đều là các số hữu tỉ.*

*Chứng minh.* Đặt $r = \sqrt{a} + \sqrt{b}$ là số hữu tỉ. Trường hợp $a = b = 0$ là hiển nhiên. Với $r > 0$,

$$2r\sqrt{b} = 2(\sqrt{a} + \sqrt{b})\sqrt{b} = (b + 2\sqrt{a}\sqrt{b} + a) + b - a = r^2 + b - a.$$

Dẫn đến $\sqrt{b} = \frac{r^2 + b - a}{2r}$ là số hữu tỉ. Chứng minh tương tự, ta cũng có $\sqrt{a}$ là số hữu tỉ.

Từ bổ đề 1 và bổ đề 2, chúng ta suy ra kết quả sau: *Nếu $a, b$ là các số tự nhiên và $\sqrt{a} + \sqrt{b}$ là số hữu tỉ thì $a, b$ đều là các số chính phương.* Thật vậy, theo bổ đề 2, ta có $\sqrt{a}, \sqrt{b}$ là các số hữu tỉ. Theo bổ đề 1, $\sqrt{a}, \sqrt{b}$ là các số nguyên (không âm) nên $a, b$ đều là các số chính phương.

Chúng ta sẽ mở rộng bổ đề 2 bằng một kết quả sau:

**Bổ đề 3.** *Cho $a, b$ là các số hữu tỉ không âm. Nếu $\sqrt{a} + \sqrt{b} + \sqrt{ab}$ là số hữu tỉ thì $\sqrt{a}, \sqrt{b}$ đều là các số hữu tỉ.*

*Chứng minh.* Trường hợp $a = b = 0$ là hiển nhiên. Ngược lại, vì $r = \sqrt{a} + \sqrt{b} + \sqrt{ab}$ là số hữu tỉ dương nên

$$\sqrt{a} + \sqrt{ab} = r - \sqrt{b} \Leftrightarrow a + 2a\sqrt{b} + ab = r^2 - 2r\sqrt{b} + b \Leftrightarrow 2(a + r)\sqrt{b} = r^2 + b - a - ab.$$

Từ đó, ta tính được $\sqrt{b} = \frac{r^2 + b - a - ab}{2(a + r)}$ là số hữu tỉ. Điều tương tự cũng có với $\sqrt{a}$.

Từ các bổ đề trên, ta có thể chuyển nhiều bài toán chứa căn về việc xét số chính phương, lũy thừa đúng hoặc phương trình nghiệm nguyên. Các bài toán sau đây minh họa cách vận dụng những kết quả đó để thu được lời giải gọn và chặt chẽ.

## 2. Các bài toán

**Bài toán 1.** *Chứng minh rằng $\sqrt{2} + \sqrt{3}$ là số vô tỉ.*

**Lời giải.** Giả sử $\sqrt{2} + \sqrt{3}$ là số hữu tỉ. Theo bổ đề 2, ta suy ra $\sqrt{2}, \sqrt{3}$ là các số hữu tỉ. Theo bổ đề 1, ta có $2, 3$ là các số chính phương, vô lý. Vậy $\sqrt{2} + \sqrt{3}$ là số vô tỉ.

Bài toán trên là một trường hợp riêng của bài toán tổng quát hơn như sau: *Cho $a, b$ là hai số tự nhiên phân biệt và đều không chứa bình phương, $c, d$ là hai số hữu tỉ khác $0$. Khi đó $c\sqrt{a} + d\sqrt{b}$ không thể là số hữu tỉ.*

*Chứng minh.* Ta dùng phương pháp phản chứng. Đặt $r = c\sqrt{a} + d\sqrt{b}$. Giả sử $r$ là số hữu tỉ. Ta có $r^2 = (c\sqrt{a} + d\sqrt{b})^2 = c^2 a + d^2 b + 2cd\sqrt{ab}$ là số hữu tỉ, hay $2cd\sqrt{ab}$ là số hữu tỉ. Vì $c, d$ là hai số hữu tỉ khác $0$ nên điều này xảy ra khi $\sqrt{ab}$ là số hữu tỉ. Vì $ab$ là số nguyên nên theo Bổ đề 1, $ab$ là số chính phương, tức là $ab = k^2$, với $k \in \mathbb{N}^*$. Khi đó, trong phân tích thành thừa số nguyên tố của $k^2 = ab$, mọi số mũ đều phải là số chẵn. Xét một số nguyên tố $p$. Nếu $p$ xuất hiện trong $a$ mà không xuất hiện trong $b$, thì trong $ab$, số mũ của $p$ là $1$, không chẵn. Điều này mâu thuẫn với việc $ab$ là số chính phương. Vì vậy, mọi số nguyên tố xuất hiện trong $a$ đều phải xuất hiện trong $b$. Ngược lại, mọi số nguyên tố xuất hiện trong $b$ cũng phải xuất hiện trong $a$. Do đó, $a$ và $b$ có cùng tập thừa số nguyên tố. Vì $a, b$ đều không chứa bình phương, nên mỗi thừa số nguyên tố chỉ xuất hiện với số mũ $1$. Do đó, $a = b$, mâu thuẫn. Vậy $r$ không thể là số hữu tỉ.

**Bài toán 2.** *Tồn tại hay không số nguyên dương $n$ sao cho $\sqrt{n - 1} + \sqrt{n + 1}$ là số hữu tỉ?*

**Lời giải.** Từ bổ đề 1 và bổ đề 2, ta suy ra $\sqrt{n - 1}$ và $\sqrt{n + 1}$ đều là các số nguyên (không âm). Đặt $k = \sqrt{n - 1}$ và $l = \sqrt{n + 1}$, ta nhận được $n = k^2 + 1 = l^2 - 1$. Dẫn đến $l^2 - k^2 = 2$. Phương trình này không có nghiệm nguyên (không âm) nên không tồn tại số nguyên $n$ thỏa bài toán.

**Bài toán 3.** *Chứng minh rằng không tồn tại số nguyên $n$ sao cho $\sqrt{2n - 1} + \sqrt{3n + 2}$ là số hữu tỉ.*

**Lời giải.** Từ bổ đề 1 và bổ đề 2, ta suy ra $\sqrt{2n - 1}$ và $\sqrt{3n + 2}$ đều là các số nguyên (không âm). Đặt $2n - 1 = a^2, 3n + 2 = b^2$ ($a, b$ là các số nguyên dương). Dẫn đến: $n = \frac{a^2 + 1}{2} = \frac{b^2 - 2}{3}$ hay $2b^2 - 3a^2 = 7$. Điều này không thể xảy ra khi xét quan hệ đồng dư theo modulo $3$.

**Bài toán 4 (Problem O704, Mathematical Reflection).** *Tìm tất cả các số nguyên dương $n$ sao cho $\sqrt{n^3 + 1} + \sqrt{n + 2}$ là một số nguyên.*

**Lời giải.** Từ bổ đề 1 và bổ đề 2, ta suy ra $\sqrt{n^3 + 1}$ và $\sqrt{n + 2}$ đều là các số nguyên (không âm). Đặt $s = \sqrt{n^3 + 1}$ và $t = \sqrt{n + 2}$, trong đó $s, t$ là các số nguyên dương. Từ đó, ta nhận được: $s^2 = n^3 + 1$ và $t^2 = n + 2$. Dẫn đến $s^2 = (t^2 - 2)^3 + 1$. Khai triển biểu thức, ta có $s^2 = (t^3 - 3t)^2 + 3t^2 - 7$.

Nếu $t \ge 3$ thì $s^2 > (t^3 - 3t)^2$. Hơn nữa, với $t \ge 3$, ta còn có $s^2 < (t^3 - 3t + 1)^2$. Thật vậy, bất đẳng thức trên tương đương

$$(t^3 - 3t)^2 + 3t^2 - 7 < (t^3 - 3t + 1)^2 \quad \text{hay} \quad 2t^3 - 3t^2 - 6t + 8 > 0.$$

Bất đẳng thức cuối đúng, vì với mọi $t \ge 3$, ta có $2t^3 - 3t^2 - 6t + 8 = (t - 2)(2t^2 + t - 4) > 0$. Vậy khi $t \ge 3$, ta luôn có $(t^3 - 3t)^2 < s^2 < (t^3 - 3t + 1)^2$. Điều trên mâu thuẫn, vì $(t^3 - 3t)^2, (t^3 - 3t + 1)^2$ là hai số chính phương liên tiếp. Do đó $t \in \{1, 2\}$. Xét trực tiếp, ta có $t = 2, n = 2, s = 3$. Vậy $n = 2$.

**Bài toán 5.** *Tìm tất cả các số nguyên $n$ sao cho $\sqrt{n - 2} + \sqrt{n + 7} + \sqrt{(n - 2)(n + 7)}$ là một số hữu tỉ.*

**Lời giải.** Với $n \ge 2$, từ bổ đề 3 kết hợp bổ đề 1, suy ra $\sqrt{n - 2}, \sqrt{n + 7}$ là các số nguyên. Đặt $k = \sqrt{n - 2}, l = \sqrt{n + 7}$ ($k, l \in \mathbb{N}$). Dẫn đến $l^2 - k^2 = 9$. Giải phương trình này, ta được cặp số nguyên $(l, k)$ là $(5, 4), (3, 0)$. Từ đó, ta tìm được các số nguyên $n$ thỏa bài toán lần lượt là $18$ và $2$.

**Bài toán 6.** *Chứng minh rằng tồn tại vô hạn số nguyên dương $n$ sao cho $\sqrt{n - 1} + \sqrt{2n - 1} + \sqrt{(n - 1)(2n - 1)}$ là số hữu tỉ.*

**Lời giải.** Ta sẽ xây dựng vô hạn số nguyên dương $n$ sao cho cả $n - 1$ và $2n - 1$ đều là các số chính phương. Đặt $n = a^2 + 1$ thì $n - 1 = a^2, a \in \mathbb{N}$. Để $2n - 1$ cũng chính phương, ta đặt $2n - 1 = b^2, b \in \mathbb{N}$. Suy ra $b^2 = 2(a^2 + 1) - 1$ hay $b^2 - 2a^2 = 1$. Đây là phương trình Pell loại 1, có nghiệm cơ sở là $(b_0, a_0) = (3, 2)$ và nghiệm $(b_k, a_k)$ cho bởi công thức:

$$\begin{cases} b_{k+1} = 3b_k + 4a_k \\ a_{k+1} = 2b_k + 3a_k \end{cases}, \quad k \in \mathbb{N}^*.$$

Vì $(b_k), (a_k)$ là các dãy nguyên nên tồn tại vô số số nguyên dương $n$ thỏa mãn bài toán.

**Bài toán 7 (S709, Mathematical Reflection, Titu Andreescu).** *Tìm tất cả các cặp số nguyên dương $(m, n)$ sao cho $m + 4\sqrt{n - 1}$ và $n + 4\sqrt{m - 1}$ đều là số chính phương.*

**Lời giải.** Đặt $m + 4\sqrt{n - 1} = r^2$ và $n + 4\sqrt{m - 1} = s^2$, trong đó $m, n \in \mathbb{N}^*$. Từ đó, suy ra $\sqrt{n - 1}, \sqrt{m - 1}$ đều là các số hữu tỉ. Từ bổ đề 1, suy ra $\sqrt{n - 1}, \sqrt{m - 1}$ đều là các số nguyên (không âm). Do đó, ta đặt $\sqrt{m - 1} = a, \sqrt{n - 1} = b$, trong đó $a, b \in \mathbb{N}$. Khi đó $m = a^2 + 1, n = b^2 + 1$. Suy ra:

$$r^2 = a^2 + 4b + 1, \quad s^2 = b^2 + 4a + 1 \quad (1).$$

Nếu $a$ là số lẻ thì $a^2 + 1 \equiv 2 \pmod{4}$, dẫn đến $r^2 \equiv 2 \pmod{4}$, vô lý. Vậy $a$ là số chẵn. Tương tự, ta cũng có $b$ là số chẵn. Từ (1), ta có:

$$(r - a)(r + a) = 4b + 1, \quad (s - b)(s + b) = 4a + 1 \quad (2).$$

Nếu $r - a \ge 3$ và $s - b \ge 3$ thì $4b + 1 \ge 3(2a + 3) = 6a + 9$ và $4a + 1 \ge 3(2b + 3) = 6b + 9$. Dẫn đến $4a \ge 9a + 20$, mâu thuẫn vì $a \ge 0$.

Chú ý, từ (2) ta có $r - a$ và $s - b$ đều lẻ. Do đó, ít nhất một trong hai số $r - a$ hoặc $s - b$ bằng $1$.
- **Trường hợp 1:** $r - a = 1$. Từ (2), ta có $r + a = 4b + 1$ hay $r = 2b + 1$. Suy ra $a = 2b$. Do đó:

$$s^2 = b^2 + 8b + 1 \Leftrightarrow s^2 = (b + 4)^2 - 15 \Leftrightarrow (s - (b + 4))(s + (b + 4)) = -15.$$

Giải phương trình nghiệm nguyên trên, ta có $b = 0$ hoặc $b = 4$. Từ đó $(m, n)$ nhận $(1, 1)$ và $(65, 17)$.
- **Trường hợp 2:** $s - b = 1$. Tương tự, $(m, n)$ nhận $(1, 1)$ và $(17, 65)$.

Tóm lại, tất cả các cặp $(m, n)$ là $(1, 1), (17, 65), (65, 17)$.

**Bài toán 8 (S693, Mathematical Reflection, Dorin Andrica).** *Cho $a, b$ là các số nguyên dương phân biệt.*

a) *Chứng minh tồn tại hữu hạn các số nguyên dương $n$ sao cho $\sqrt{n + a} + \sqrt{n + b}$ là một số nguyên.*

b) *Tìm tất cả các số hữu tỉ $r$ sao cho $\sqrt{r + a} + \sqrt{r + b}$ là số hữu tỉ.*

**Lời giải.**

a) Giả sử $a > b$. Từ bổ đề 1 và bổ đề 2, ta có $\sqrt{n + a}$ và $\sqrt{n + b}$ đều là các số nguyên dương. Đặt $x = \sqrt{n + a}$ và $y = \sqrt{n + b}$. Ta suy ra $x^2 - y^2 = a - b$ hay $(x - y)(x + y) = a - b$. Vì $a - b$ là một số nguyên dương nên số cặp ước số $(k, l)$ của $a - b$ thỏa $kl = a - b$ và $k \equiv l \pmod{2}$ là hữu hạn. Khi đó, ta có thể biểu diễn $x = \frac{k + l}{2}, y = \frac{l - k}{2}$. Vì số cặp ước là hữu hạn nên cặp $(x, y)$ cũng hữu hạn, do đó có hữu hạn giá trị $n$.

b) Giả sử $a > b$. Xét số hữu tỉ $r$ sao cho $\sqrt{r + a} + \sqrt{r + b}$ là số hữu tỉ. Từ bổ đề 2, ta có $\sqrt{r + a}, \sqrt{r + b}$ là các số hữu tỉ. Đặt $s = \sqrt{r + a}, t = \sqrt{r + b}$ thì $s^2 - t^2 = a - b$. Tiếp tục đặt $p = s + t, q = s - t$, thì $p, q$ đều là các số hữu tỉ và $pq = a - b$. Khi đó $s = \frac{p + q}{2}, t = \frac{p - q}{2}$ và $r = s^2 - a = \left(\frac{p + q}{2}\right)^2 - a$ là số hữu tỉ.

Ngược lại, với hai số hữu tỉ $p, q$ bất kì sao cho $pq = a - b$ (chọn sao cho $s, t \ge 0$) và $r = \left(\frac{p + q}{2}\right)^2 - a$, ta có $r + a = s^2$ và $r + b = t^2$ nên $\sqrt{r + a} + \sqrt{r + b} = s + t \in \mathbb{Q}$. Ta có thể chỉ ra sự xác định số hữu tỉ $r$ thỏa bài toán như sau:

$$r = \frac{\left(\dfrac{a - b}{p} + p\right)^2}{4} - a, \quad \text{với } p \text{ là số hữu tỉ bất kì khác } 0 \text{ (sao cho } p^2 \ge a - b\text{)}.$$

**Bài toán 9 (Problem of the month, Bilkent, 4-2010).** *Cho $a_1, a_2, \dots$ là một cấp số cộng (không phải hằng số) gồm các số tự nhiên. Giả sử tồn tại số tự nhiên $n$ sao cho $\sqrt[2010]{a_n}$ là số hữu tỉ. Chứng minh rằng tồn tại số tự nhiên $m$ sao cho $\sqrt[3]{a_m}$ là số hữu tỉ nhưng $\sqrt{a_m}$ là số vô tỉ.*

**Lời giải.** Vì $a_n$ là số tự nhiên và $\sqrt[2010]{a_n}$ là số hữu tỉ nên theo kết quả sau bổ đề 1, suy ra $\sqrt[2010]{a_n}$ là một số tự nhiên. Ta viết $\sqrt[2010]{a_n} = t$ hay $a_n = t^{2010}$, dẫn đến $\sqrt[3]{a_n} = t^{670}$. Gọi $d$ là công sai của cấp số cộng, $d > 0$. Đặt $x = \sqrt[3]{a_n} \in \mathbb{N}$. Xét số:

$$s = \left(x(1 + d^2)\right)^3 = x^3(1 + d^2)^3 = a_n(1 + 3d^2 + 3d^4 + d^6) = a_n + d(3a_n d + 3a_n d^3 + a_n d^5).$$

Ta chú ý rằng số $(3a_n d + 3a_n d^3 + a_n d^5)$ là một số nguyên nên $s$ là một số hạng nào đó trong cấp số cộng. Do đó, tồn tại số tự nhiên $m$ sao cho $s = a_m$. Khi đó, $\sqrt[3]{a_m} = x(1 + d^2) \in \mathbb{N}$.

Tiếp theo, giả sử $\sqrt{a_m}$ là số hữu tỉ. Từ bổ đề 1, suy ra $\sqrt{a_m}$ là số tự nhiên, đặt $k = \sqrt{a_m} \in \mathbb{N}$. Ta có $a_m$ là số chính phương, hơn nữa $a_m = s = (x(1 + d^2))^3$ là một lập phương. Do đó, mọi số mũ trong phân tích thành thừa số nguyên tố của $a_m$ đều là bội số của $6$, suy ra $x(1 + d^2)$ là một số chính phương. Nhưng $x = t^{670}$ là chính phương, nên $1 + d^2$ cũng là số chính phương. Mặt khác, vì $(a_n)$ là cấp số cộng tự nhiên khác hằng nên $d \ge 1$. Từ đó, ta có đánh giá: $d^2 < 1 + d^2 < (d + 1)^2$. Do đó, $1 + d^2$ không thể là số chính phương. Dẫn đến $\sqrt{a_m}$ là số vô tỉ.

Tóm lại, tồn tại số tự nhiên $m$ sao cho $\sqrt[3]{a_m}$ là số hữu tỉ nhưng $\sqrt{a_m}$ là số vô tỉ.

Các kết quả trên chủ yếu xoay quanh căn bậc hai. Một câu hỏi tự nhiên là có kết quả tương tự như trên đúng với căn bậc ba hay không? Câu trả lời là khẳng định.

**Bài toán 10.** *Cho $a, b > 1$ là các số nguyên dương và không chứa lập phương, tức là trong phân tích thừa số nguyên tố của $a, b$ mọi số mũ đều thuộc tập $\{0, 1, 2\}$; $c, d$ là các số hữu tỉ khác $0$. Chứng minh rằng $c\sqrt[3]{a} + d\sqrt[3]{b}$ là số hữu tỉ khi và chỉ khi $a = b$ và $c = -d$.*

**Lời giải.** Ta đặt $r = c\sqrt[3]{a} + d\sqrt[3]{b}$. Nếu $a = b$ và $c = -d$ thì $r = 0$, là số hữu tỉ. Ngược lại, giả sử $r$ là số hữu tỉ. Ta xét hai trường hợp sau.
- **Trường hợp 1:** $r = 0$. Khi đó $c\sqrt[3]{a} + d\sqrt[3]{b} = 0$ hay $\frac{\sqrt[3]{a}}{\sqrt[3]{b}} = -\frac{d}{c}$ là số hữu tỉ. Suy ra tồn tại hai số nguyên dương, nguyên tố cùng nhau là $u, v$ sao cho $\sqrt[3]{\frac{a}{b}} = \frac{u}{v}$ hay $\frac{a}{b} = \frac{u^3}{v^3}$. Do đó $av^3 = bu^3$. Xét một số nguyên tố bất kì $p$. Kí hiệu $v_p(n)$ là số mũ đúng của $p$ trong phân tích thừa số nguyên tố của $n$. Ta có $v_p(av^3) = v_p(bu^3)$ hay $v_p(a) - v_p(b) = 3(v_p(u) - v_p(v))$. Mặt khác, vì $a, b$ không chứa lập phương nên $v_p(a), v_p(b) \in \{0, 1, 2\}$. Do đó, $v_p(a) - v_p(b) \in \{-2, -1, 0, 1, 2\}$. Vì $v_p(a) - v_p(b)$ chia hết cho $3$ nên $v_p(a) - v_p(b) = 0$, dẫn đến $a = b$. Thay vào $r = 0$, ta nhận được $(c + d)\sqrt[3]{a} = 0$, dẫn đến $c + d = 0$. Vậy trong trường hợp $r = 0$, ta có $a = b$ và $c = -d$.
- **Trường hợp 2:** $r \ne 0$. Ta sẽ chứng minh trường hợp này không thể xảy ra. Thật vậy, ta có:

$$r^3 = c^3 a + d^3 b + 3c^2 d \sqrt[3]{a^2 b} + 3cd^2 \sqrt[3]{ab^2} \quad \text{hay} \quad r^3 - c^3 a - d^3 b = 3cd\sqrt[3]{ab}(c\sqrt[3]{a} + d\sqrt[3]{b}) = 3cdr\sqrt[3]{ab}.$$

Từ đó, chú ý $c, d, r$ đều là các số hữu tỉ khác $0$ nên suy ra $\sqrt[3]{ab}$ là số hữu tỉ. Từ nhận xét sau bổ đề 1, ta có $\sqrt[3]{ab}$ là số nguyên dương. Do đó tồn tại số nguyên dương $m$ sao cho $ab = m^3$. Đặt $k = \sqrt[3]{a}$ thì $\sqrt[3]{b} = \frac{m}{k}$. Thay vào $r$, ta có $r = ck + d\frac{m}{k}$ hay $Q(k) = 0$, trong đó $Q(x) = cx^2 - rx + dm$ (*).

Mặt khác, vì $a > 1$ và $a$ không chứa lập phương nên $a$ không phải là một lập phương hoàn hảo. Ta nhận thấy đa thức $P(x) = x^3 - a$ không có nghiệm hữu tỉ. Thật vậy, vì $P(x)$ là đa thức monic có hệ số nguyên nên nếu nó có nghiệm hữu tỉ thì nghiệm đó là một số nguyên, tức là tồn tại $t$ nguyên sao cho $t^3 - a = 0$, hay $a = t^3$, mâu thuẫn. Vậy $P(x)$ không có nghiệm hữu tỉ và $\sqrt[3]{a}$ là số vô tỉ. $P(x)$ là đa thức bậc ba, nếu $P(x)$ phân tích được trên $\mathbb{Q}[x]$ thì $P(x)$ phải có nhân tử bậc nhất trên $\mathbb{Q}[x]$, tức là $P(x)$ có một nghiệm hữu tỉ, mâu thuẫn. Do đó $P(x)$ bất khả quy trên $\mathbb{Q}[x]$.

Thực hiện phép chia $P(x)$ cho $Q(x)$, ta có $P(x) = Q(x)H(x) + R(x)$, trong đó $H(x), R(x) \in \mathbb{Q}[x]$ và $\deg R \le 1$. Ta có $P(k) = Q(k) = 0$ nên $R(k) = 0$. Nếu $R(x) \not\equiv 0$ thì $R(x)$ là đa thức hằng khác $0$, dẫn đến $R(k) \ne 0$, vô lý; hoặc $R(x)$ là đa thức bậc nhất có dạng $R(x) = ux + v$ với $u, v \in \mathbb{Q}, u \ne 0$, suy ra $k = -\frac{v}{u}$ là số hữu tỉ, vô lý vì $k = \sqrt[3]{a}$ là số vô tỉ. Vậy $R(x) \equiv 0$ hay $P(x) = Q(x)H(x)$, tức là $P(x)$ khả quy trên $\mathbb{Q}[x]$, mâu thuẫn với tính bất khả quy trên $\mathbb{Q}[x]$ của $P(x)$.

Vậy trường hợp $r \ne 0$ không thể xảy ra. Bài toán được chứng minh xong.

*Nhận xét.* Lập luận trên thực chất cho thấy $\sqrt[3]{a}$ không thể là nghiệm của bất kì đa thức khác không nào có bậc nhỏ hơn $3$ và có hệ số hữu tỉ. Hơn nữa, nếu $T(x) \in \mathbb{Q}[x]$ là đa thức bậc ba nhận $\sqrt[3]{a}$ là nghiệm thì $T(x)$ phải là một bội của $P(x)$, tức là tồn tại số hữu tỉ $\lambda \ne 0$ sao cho $T(x) = \lambda(x^3 - a)$.

*Kết luận.* Các bổ đề trên là những công cụ đơn giản nhưng hữu hiệu trong việc nghiên cứu tính hữu tỉ, vô tỉ của các biểu thức chứa căn. Việc vận dụng linh hoạt các bổ đề này giúp học sinh rèn luyện tư duy logic, khả năng nhận diện cấu trúc số học và kỹ năng chứng minh trong các bài toán sơ cấp.

## Bài tập

1. Có tồn tại số nguyên $n$ sao cho $\sqrt{n - 2} + \sqrt{n + 2}$ là số hữu tỉ hay không?
2. Có tồn tại số nguyên $n$ sao cho $\sqrt{n - 3} + \sqrt{n + 5}$ là số hữu tỉ hay không?
3. Chứng minh rằng không tồn tại số nguyên $n$ sao cho $\sqrt{n^2 + 2n + 2} + \sqrt{n + 1}$ là số hữu tỉ.
4. Tìm tất cả các số nguyên dương $n$ sao cho $\sqrt{n - 1} + \sqrt{2n + 5}$ là một số nguyên.
5. Tồn tại hay không số hữu tỉ $x$ khác $0$ sao cho $\sqrt[3]{x + 1} + \sqrt[3]{x - 1}$ là số hữu tỉ?
