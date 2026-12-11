---
layout: thtt_article
title: "Giải bài kỳ trước (Bài 1/110 – Bài 10/110)"
slug: "03-giai-bai-ky-truoc-110"
section: "Giải bài kỳ trước"
author: "L. H."
issue: 113
month: "3–4"
year: 1980
magazine_pages: "4–8"
lang: vi
permalink: /thtt/113/03-giai-bai-ky-truoc-110/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/113/photos/giai-bai-ky-truoc.webp' | relative_url }}" alt="Mục Giải bài kỳ trước — THTT Số 113">
  <figcaption>Mục Giải bài kỳ trước</figcaption>
</figure>

### Bài 1/110

*Có $1979$ học sinh của hai trường xếp thành một hàng ngang trên sân vận động. Biết rằng số học sinh mà bên phải mình là một bạn cùng trường bằng số học sinh mà bên phải mình là một bạn khác trường. Xác định xem hai học sinh đứng ở hai đầu hàng là cùng trường hay khác trường.*

**Lời giải** *(của Ngô Thế An — lớp 11C2 trường Trần Quốc Tuấn, thành phố Hồ Chí Minh).*

Ta có thể giải bài toán dạng tổng quát: với điều kiện như đầu bài đã cho, thay $1979$ bằng một số $n$ lẻ bất kỳ.

Quan sát một hàng học sinh từ trái sang phải, ta thấy nếu số lần đổi tên trường là chẵn thì hai học sinh ở hai đầu hàng cùng trường, còn nếu số lần đổi tên trường là lẻ thì hai học sinh ở hai đầu hàng khác trường. Từ điều kiện của đầu bài suy ra số lần đổi tên trường là $(n - 1)/2$.

Vậy nếu $n = 4k + 1$ thì số lần đổi tên trường bằng $2k$, trong trường hợp này hai học sinh ở hai đầu hàng là cùng trường; nếu $n = 4k + 3$ thì số lần đổi tên trường bằng $2k + 1$, trong trường hợp này hai học sinh ở hai đầu hàng là khác trường.

Trường hợp $n = 1979 = 4 \times 494 + 3$, hai học sinh đứng ở hai đầu hàng khác trường nhau.

### Bài 2/110

*Cho $N$ là số tự nhiên có hai ước số nguyên tố. Gọi $S$ là tổng tất cả các ước số của $N$. Chứng minh rằng không thể có đẳng thức $S = kN$ với $k$ là số tự nhiên lớn hơn $2$.*

**Lời giải** *(của Nguyễn Quốc Quân — số 4 Ngô Quyền, Bến Tre).*

Vì $N$ là số tự nhiên có hai ước là số nguyên tố nên ta có thể viết: $N = p^m \cdot q^n$ với $p$ và $q$ là hai số nguyên tố khác nhau; $m, n$ là những số tự nhiên nào đó.

Giả sử $p < q$, như thế $p \ge 2$ và $q \ge 3$.

Theo đầu bài

$$S = (1 + p + p^2 + \dots + p^m)(1 + q + \dots + q^n).$$

Nhưng ta có

$$1 + p + \dots + p^{m-1} = \frac{p^m - 1}{p - 1} < p^m \quad (\text{vì } p \ge 2)$$

$$1 + q + \dots + q^{n-1} = \frac{q^n - 1}{q - 1} < \frac{q^n}{2} \quad (\text{vì } q \ge 3).$$

Vậy

$$S < 2p^m \cdot \frac{3}{2} q^n = 3 p^m q^n = 3N.$$

Điều này chứng tỏ không thể có đẳng thức $S = kN$ với $k$ là những số nguyên lớn hơn $2$.

*Mở rộng* *(của Ngô Duy Ninh — 57 Trần Phú, Quy Nhơn).* Bạn Ngô Duy Ninh đã nêu và chứng minh bài toán tổng quát sau đây, coi bài 2/110 như là trường hợp riêng:

*$N$ là số tự nhiên có $n$ ước số nguyên tố. $S$ là tổng tất cả các ước số của $N$. Khi ấy không thể có đẳng thức $S = kN$, nếu $k$ là số tự nhiên lớn hơn hoặc bằng $\prod_{i=1}^n \frac{p_i}{p_i - 1}$, trong đó $p_i$ là số nguyên tố thứ $i$.*

*Chứng minh.* Theo đề bài ta có

$$N = a_1^{\alpha_1} a_2^{\alpha_2} \dots a_n^{\alpha_n},$$

trong đó $a_i$ là những số nguyên tố khác nhau và $\alpha_i$ là những số tự nhiên ($i = 1, 2, \dots, n$).

Như vậy tổng các ước số của $N$ là:

$$\begin{aligned}
S &= (1 + a_1 + \dots + a_1^{\alpha_1})(1 + a_2 + \dots + a_2^{\alpha_2})\dots(1 + a_n + \dots + a_n^{\alpha_n}) \\
&= \frac{(a_1^{\alpha_1 + 1} - 1)(a_2^{\alpha_2 + 1} - 1)\dots(a_n^{\alpha_n + 1} - 1)}{(a_1 - 1)(a_2 - 1)\dots(a_n - 1)}.
\end{aligned}$$

Như vậy đẳng thức $S = kN$ trở thành

$$k = \frac{S}{N} = \frac{(a_1^{\alpha_1 + 1} - 1)\dots(a_n^{\alpha_n + 1} - 1)}{a_1^{\alpha_1}(a_1 - 1)\dots a_n^{\alpha_n}(a_n - 1)}.$$

Bây giờ ta chọn số $b_i$ sao cho

$$\frac{a_i^{\alpha_i + 1} - 1}{a_i^{\alpha_i}(a_i - 1)} < b_i \tag{1}$$

hay

$$-1 < a_i^{\alpha_i}(a_i b_i - b_i - a_i).$$

Ta chọn $b_i$ sao cho $a_i b_i - b_i - a_i \ge 0$ (2) thì (1) thỏa mãn.

Nhưng (2) tương đương với

$$(a_i - 1)(b_i - 1) \ge 1. \tag{3}$$

Vì $a_i \ge p_i$ nên nếu ta chọn $b_i - 1 = \frac{1}{p_i - 1}$ hay $b_i = 1 + \frac{1}{p_i - 1} = \frac{p_i}{p_i - 1}$ thì (3) được thỏa mãn và do đó (1) được thỏa mãn.

Vậy ta luôn có

$$\frac{a_i^{\alpha_i + 1} - 1}{a_i^{\alpha_i}(a_i - 1)} < \frac{p_i}{p_i - 1} \quad \text{với } i = 1, 2, \dots, n$$

và

$$k = \prod_{i=1}^n \frac{a_i^{\alpha_i + 1} - 1}{a_i^{\alpha_i}(a_i - 1)} < \prod_{i=1}^n \frac{p_i}{p_i - 1}.$$

Điều này chứng tỏ không thể có đẳng thức $S = kN$ với

$$k \ge \prod_{i=1}^n \frac{p_i}{p_i - 1}.$$

Bài toán của ta là trường hợp $n = 2$, ta sẽ thấy không thể có đẳng thức $S = kN$ với

$$k \ge \frac{2}{2 - 1} \times \frac{3}{3 - 1} = 3.$$

### Bài 3/110

*Chứng minh rằng phương trình*

$$x^{15} + y^{15} + z^{15} = 19^{1964} + 7^{1964} + 9^{1964}$$

*không có nghiệm nguyên.*

**Lời giải** *(của Nguyễn Hoài Nam — lớp 10Đ trường Hoàn Kiếm, Hà Nội).*

Ta có:

$$19^{1964} = (2 \times 9 + 1)^{1964} \equiv 1 \pmod 9;$$

$$7^{1964} = 7^2 \times 7^{3 \cdot 654} = (45 + 4)(38 \times 9 + 1)^{654} \equiv 4 \pmod 9.$$

Vậy $19^{1964} + 7^{1964} + 9^{1964} \equiv 5 \pmod 9$.

Mặt khác một số nguyên bất kỳ có thể biểu thị bởi một trong các dạng: $9k, 9k \pm 1, 9k \pm 2, 9k \pm 3, 9k \pm 4$. Do đó lập phương của một số nguyên chia cho $9$ chỉ có số dư là $0, \pm 1$. Ta có: $x^{15} + y^{15} + z^{15} = (x^5)^3 + (y^5)^3 + (z^5)^3$ chia cho $9$ sẽ có số dư khác $5$.

Vậy phương trình đã cho không có nghiệm nguyên.

*(Một số bạn đọc khác cũng gửi lời giải tốt.)*

### Bài 4/110

*Tìm nghiệm nguyên dương của hệ phương trình:*

$$\begin{cases}
(x - 5)^2 + y^3 + 3z^2 = 1964 & (1) \\
x^2 - y^2 - 3z = 1979 & (2)
\end{cases}$$

**Lời giải.** Từ (2) cho $x^2 > 1979 > 44^2$.

Vậy

$$x \ge 45. \tag{*}$$

Xét phương trình (1):

$$y^3 = 1964 - (x - 5)^2 - 3z^2 \le 1964 - (45 - 5)^2 - 3 = 361 < 8^3,$$

do đó $y < 8$.

$$3z^2 = 1964 - (x - 5)^2 - y^3 \le 1964 - (45 - 5)^2 - 1 = 363,$$

do đó $z^2 \le 363 : 3 = 121 = 11^2$, vậy $z \le 11$.

Trở lại phương trình (2):

$$x^2 = 1979 + y^2 + 3z < 1979 + 8^2 + 3 \times 11 = 2076 < 46^2.$$

Vậy

$$x < 46. \tag{**}$$

Từ $(*)$ và $(**)$ suy ra $x$ chỉ có thể bằng $45$.

Thay $x = 45$ vào hệ phương trình ta được:

$$\begin{cases}
y^3 + 3z^2 = 364 & (1') \\
y^2 + 3z = 46 & (2')
\end{cases}$$

Vì $1 \le z \le 11$ nên từ $(2')$ suy ra $4 \le y \le 6$.

Thử với $y = 4, 5, 6$ vào hệ phương trình thì chỉ có $y = 4$ là cho $z$ nguyên dương: $z = 10$.

Nghiệm nguyên dương duy nhất của hệ phương trình là $x = 45, y = 4, z = 10$.

### Bài 5/110

*Chứng minh rằng số*

$$k = 64^{19^{15}} + 79^{19^{15}}$$

*không thể biểu diễn được dưới dạng tổng các bình phương của ba số hữu tỉ.*

**Lời giải** *(của Nguyễn Thanh Nhã — 11C8 Lê Hồng Phong, TP. Hồ Chí Minh).*

Ta có $64 \equiv 0 \pmod 8$, $79 \equiv -1 \pmod 8$. Vậy

$$k = 8p - 1 = 8l + 7.$$

Ta chứng minh nếu $x, y, z$ là các số hữu tỉ thì không thể có đẳng thức

$$x^2 + y^2 + z^2 = 8l + 7. \tag{1}$$

Bằng cách quy đồng mẫu số, có thể viết $x^2, y^2, z^2$ dưới dạng $(u^2 + v^2 + t^2)/s^2$, vậy (1) tương đương với:

$$u^2 + v^2 + t^2 = (8l + 7)s^2. \tag{2}$$

Ta xét hai trường hợp:

a) Nếu có các số $u, v, t, l, s$ nguyên dương thỏa mãn (2) mà $s$ là số lẻ:

$$s = 2m + 1 \Rightarrow s^2 = 4m(m + 1) + 1 = 8p + 1.$$

Thay vào (2):

$$u^2 + v^2 + t^2 = (8l + 7)(8p + 1) = 8q + 7.$$

Nhưng với mọi $n$ tự nhiên thì $n^2 \equiv 0, 1, 4 \pmod 8$, do đó $u^2 + v^2 + t^2$ chia cho $8$ không thể có số dư là $7$. Vậy trường hợp này không xảy ra.

b) Nếu có các số $u, v, t, l, s$ nguyên dương thỏa mãn (2) mà $s$ là số chẵn, ta chọn nghiệm nhỏ nhất của $s$.

Ta có $s = 2s' \Rightarrow s^2 = 4s'^2$. Thay vào (2) ta có

$$u^2 + v^2 + t^2 \;\vdots\; 4.$$

Nhưng với mọi số tự nhiên $n$ thì $n^2 \equiv 0, 1 \pmod 4$. Nếu $u^2 + v^2 + t^2 \;\vdots\; 4$ thì từng số phải chia hết cho $4$, tức là chúng đều là số chẵn: $u = 2u', v = 2v', t = 2t'$. Như vậy các số $u', v', t', l, s'$ cũng là nghiệm của (2). Số $s'$ không phải là số lẻ như đã chứng minh trong trường hợp a), nếu $s'$ là số chẵn thì mâu thuẫn với $s$ là nghiệm nhỏ nhất. Vậy trường hợp b) cũng không xảy ra.

Tóm lại không thể có đẳng thức (2) và do đó không thể có đẳng thức (1).

### Bài 6/110

*Cho $n$ là một số tự nhiên. Chứng minh rằng*

$$7 < \left(1 + \frac{1}{n}\right)^{2n+1} \le 8.$$

**Lời giải.** Đặt $a_n = \left(1 + \frac{1}{n}\right)^{2n+1}$. Trước hết ta chứng minh bất đẳng thức

$$\left(\frac{k^2 - 1}{k^2}\right)^{2k+1} \left(1 + \frac{1}{k - 1}\right)^2 < 1 \quad (k = 2, 3, \dots) \tag{1}$$

$$\iff \left(1 + \frac{1}{k^2 - 1}\right)^{2k+1} > \left(1 + \frac{1}{k - 1}\right)^2.$$

Do

$$\left(1 + \frac{1}{k^2 - 1}\right)^{2k+1} = 1 + C_{2k+1}^1 \frac{1}{k^2 - 1} + C_{2k+1}^2 \frac{1}{(k^2 - 1)^2} + C_{2k+1}^3 \frac{1}{(k^2 - 1)^3} + \dots$$

và chú ý đến khai triển của vế phải bất đẳng thức ta chỉ cần chứng minh:

$$\begin{aligned}
& C_{2k+1}^1 \frac{1}{k^2 - 1} + C_{2k+1}^2 \frac{1}{(k^2 - 1)^2} + C_{2k+1}^3 \frac{1}{(k^2 - 1)^3} > \frac{1}{(k - 1)^2} + \frac{2}{k - 1} \\
\iff{}& \frac{2k + 1}{k^2 - 1} + \frac{k(2k + 1)}{(k^2 - 1)^2} + \frac{k(2k + 1)(2k - 1)}{3(k^2 - 1)^3} > \frac{1}{(k - 1)^2} + \frac{2}{k - 1} \\
\iff{}& \frac{2}{k - 1} - \frac{1}{k^2 - 1} + \frac{k(2k + 1)}{(k^2 - 1)^2} + \frac{k(2k + 1)(2k - 1)}{3(k^2 - 1)^3} > \frac{1}{(k - 1)^2} + \frac{2}{k - 1} \\
\iff{}& \frac{k(2k + 1)}{(k^2 - 1)^2} + \frac{k(2k + 1)(2k - 1)}{3(k^2 - 1)^3} > \frac{1}{(k - 1)^2} + \frac{1}{k^2 - 1} = \frac{2k}{(k^2 - 1)(k - 1)} \\
\iff{}& \frac{2k + 1}{k + 1} + \frac{4k^2 - 1}{3(k + 1)^2(k - 1)} > 2 \\
\iff{}& \frac{4k^2 - 1}{3(k + 1)^2(k - 1)} > \frac{1}{k + 1} \iff 4k^2 - 1 > 3k^2 - 3.
\end{aligned}$$

Bất đẳng thức cuối cùng là hiển nhiên, vậy có (1).

Ta chứng minh $a_k < a_{k-1}$. Ta có

$$\frac{a_k}{a_{k-1}} = \frac{(1 + 1/k)^{2k+1}}{[1 + 1/(k - 1)]^{2k-1}} = \left(\frac{k^2 - 1}{k^2}\right)^{2k+1} \left(1 + \frac{1}{k - 1}\right)^2 < 1 \quad (\text{do } (1)).$$

Vậy $a_k < a_{k-1}$. Cho $k = 2, 3, 4, \dots$ ta sẽ có

$$8 = a_1 > a_2 > a_3 > \dots$$

Vậy $a_n \le 8$ với mọi $n$.

Để chứng minh $a_n > 7$, trước hết ta chứng minh bất đẳng thức

$$(1 + a)^m \ge 1 + ma + (m - 1)^2 a^2 \tag{2}$$

trong đó $m$ là số tự nhiên, $a$ là số dương và $a^2(m - 1)[a(m - 1) - 1] \ge 0$ *(tức là $a(m - 1) \ge 1$, hoặc $m = 1$)*.

Khi $m = 1$ bất đẳng thức (2) đúng. Giả sử (2) đúng với $m = k$, ta chứng minh nó cũng đúng với $m = k + 1$:

$$\begin{aligned}
(1 + a)^{k+1} &= (1 + a)(1 + a)^k \\
&\ge (1 + a)[1 + ka + (k - 1)^2 a^2] \\
&= 1 + ka + (k - 1)^2 a^2 + a + ka^2 + (k - 1)^2 a^3 \\
&= 1 + (k + 1)a + k^2 a^2 + a^2(k - 1)[a(k - 1) - 1] \\
&\ge 1 + (k + 1)a + k^2 a^2 \quad (\text{đ.p.c.m.}).
\end{aligned}$$

Áp dụng bất đẳng thức (2), đặt $a = \frac{1}{n}$, $m = 2n + 1$, ta có

$$\left(1 + \frac{1}{n}\right)^{2n+1} \ge 1 + \frac{2n + 1}{n} + \frac{(2n + 1 - 1)^2}{n^2} = 7 + \frac{1}{n} > 7.$$

Bài toán được giải xong.

### Bài 7/110

*$A_1, A_2, \dots, A_n$ là các đỉnh của một đa giác đều ($n \ge 8$). Tính $n$ biết rằng*

$$\frac{1}{A_1 A_2} = \frac{1}{A_1 A_3} + \frac{1}{A_1 A_5} + \frac{1}{A_1 A_8}.$$

**Lời giải.**

**Cách 1** *(của Nguyễn Quốc Quân — 4 Ngô Quyền, Bến Tre).*

Để cho gọn ta đặt $A_1 A_i = a_i$, $i = 2, 3, \dots, n$. Đẳng thức ở đầu bài trở thành

$$\frac{1}{a_2} = \frac{1}{a_3} + \frac{1}{a_5} + \frac{1}{a_8} \iff a_3 a_5 a_8 = a_2 a_5 a_8 + a_2 a_3 a_8 + a_2 a_3 a_5. \tag{1}$$

Áp dụng định lý Ptôlêmê cho tứ giác nội tiếp $A_1 A_3 A_4 A_5$ với chú ý $A_3 A_4 = A_4 A_5 = a_2$, $A_3 A_5 = a_3$, ta được

$$a_2 a_5 = a_3 a_4 - a_3 a_2. \tag{2}$$

Thay (2) vào số hạng đầu vế phải của (1) ta được

$$a_3 a_5 a_8 = a_3 a_4 a_8 - a_3 a_2 a_8 + a_2 a_3 a_8 + a_2 a_3 a_5 \iff a_5 a_8 = a_4 a_8 + a_2 a_5. \tag{3}$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/113/figures/fig-03-bai7.svg' | relative_url }}" alt="Hình vẽ Bài 7/110: Đa giác đều và các tứ giác nội tiếp A1A3A4A5, A1A5A8A9">
  <figcaption>Hình vẽ minh họa Bài 7/110</figcaption>
</figure>

Chú ý là $n > 8$ vì nếu $n = 8$ thì $a_2 = a_8$, đẳng thức ở đầu bài không được thỏa mãn. Áp dụng định lý Ptôlêmê cho tứ giác nội tiếp $A_1 A_5 A_8 A_9$ với chú ý $A_8 A_9 = a_2$, $A_5 A_8 = a_4$, $A_5 A_9 = a_5$, ta được

$$a_2 a_5 = a_5 a_8 - a_4 a_9. \tag{4}$$

Từ (3) và (4) suy ra $a_4 a_8 = a_4 a_9$ hay $a_8 = a_9$. Vậy $n = 15$.

**Cách 2** *(của nhiều bạn).* Dựng đường tròn ngoại tiếp đa giác. Giả sử $\widehat{A_1 A_2} = 2\alpha$ thì $\widehat{A_1 A_3} = 4\alpha$, $\widehat{A_1 A_5} = 8\alpha$, $\widehat{A_1 A_8} = 14\alpha$. Theo giả thiết ta có

$$\frac{1}{2 \sin\alpha} = \frac{1}{2 \sin 2\alpha} + \frac{1}{2 \sin 4\alpha} + \frac{1}{2 \sin 7\alpha}$$

hay

$$\frac{1}{\sin\alpha} - \frac{1}{\sin 7\alpha} = \frac{1}{\sin 2\alpha} + \frac{1}{\sin 4\alpha}.$$

Quy đồng mẫu số:

$$\frac{\sin 7\alpha - \sin\alpha}{\sin\alpha \sin 7\alpha} = \frac{\sin 4\alpha + \sin 2\alpha}{\sin 2\alpha \sin 4\alpha}$$

$$\frac{2 \cos 4\alpha \sin 3\alpha}{\sin\alpha \sin 7\alpha} = \frac{2 \sin 3\alpha \cos\alpha}{\sin 2\alpha \sin 4\alpha}. \tag{1}$$

Ta thấy rằng $\sin 3\alpha \ne 0$ vì nếu $\sin 3\alpha = 0$ thì $3\alpha = k\pi \Rightarrow \alpha = \frac{k\pi}{3}$, không thể có vì $\alpha \le \frac{\pi}{8}$ (do $n \ge 8$). Chia hai vế của (1) cho $2 \sin 3\alpha$ ta được

$$\frac{\cos 4\alpha}{\sin\alpha \sin 7\alpha} = \frac{\cos\alpha}{\sin 2\alpha \sin 4\alpha}.$$

Từ đó biến đổi ra $2 \sin 4\alpha \cos 4\alpha = \sin 7\alpha$ hay $\sin 8\alpha = \sin 7\alpha$.

Vậy $8\alpha + 7\alpha = k\pi$ tức $15\alpha = k\pi$.

- Với $k = 1$ đa giác có $15$ cạnh.
- Với $k \ge 2$, $n \le \frac{15}{2}$ không thỏa mãn đầu bài.

### Bài 8/110

*Cho hàm số $f(x)$ và một hằng số $a$, thỏa mãn điều kiện $f(x) = f(x + a)f(x - a)$ với mọi $x$. Chứng minh rằng $f(x)$ là một hàm số tuần hoàn.*

**Lời giải.** Xét những giá trị của $x$ sao cho $f(x) \ne 0$, suy ra $f(x + ka) \ne 0$ với $k$ là số tự nhiên tùy ý.

Từ điều kiện $f(x) = f(x + a)f(x - a)$ thay $x$ bởi $x + a$ ta được

$$f(x + a) = f(x + 2a)f(x) = f(x + 2a)f(x + a)f(x - a)$$

hay

$$f(x + 2a)f(x - a) = 1 \Rightarrow f(x + 2a) = \frac{1}{f(x - a)}.$$

Trong hệ thức này ta thay $x$ bởi $x + 3a$ ta được

$$f(x + 5a) = \frac{1}{f(x + 2a)} = f(x - a).$$

Cuối cùng lại thay $x$ bởi $x + a$ dẫn đến $f(x + 6a) = f(x)$.

Với những $x$ mà $f(x) = 0$ thì $f(x + 6a)$ cũng bằng $0$.

Tóm lại $f(x + 6a) = f(x)$ với mọi $x$, tức là $f(x)$ là hàm số tuần hoàn có chu kỳ bằng $6a$.

### Bài 9/110 *(bản in ghi nhầm là Bài 9/112)*

*Trên một đường tròn cho hai điểm $B$ và $C$ cố định. $A$ là điểm giữa của cung nhỏ $BC$, $M$ là một điểm trên dây $BC$. Đường $AM$ cắt đường tròn ở $D$. Tìm quỹ tích trung điểm đoạn nối tâm hai đường tròn ngoại tiếp các tam giác $BDM$ và $CDM$ khi $M$ chạy trên $BC$ nhưng không trùng với $B$ và $C$.*

**Lời giải.** Gọi $A'$ là điểm đối tâm của $A$, $O_1$ và $O_2$ là tâm các đường tròn ngoại tiếp các tam giác $BDM$ và $CDM$.

Vì góc ở tâm lớn gấp đôi góc nội tiếp chắn cùng một cung nên

$$\widehat{M O_1 B} = 2\widehat{MDB},$$

suy ra

$$\widehat{M O_1 B} = \widehat{CA'B}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/113/figures/fig-03-bai9.svg' | relative_url }}" alt="Hình vẽ Bài 9/110: Quỹ tích trung điểm I của O1O2">
  <figcaption>Hình vẽ minh họa Bài 9/110</figcaption>
</figure>

Từ đó suy ra $O_1$ nằm trên $BA'$ và $MO_1 \parallel CA'$.

Chứng minh tương tự ta có $O_2$ nằm trên $CA'$ và $MO_2 \parallel BA'$.

Như vậy tứ giác $MO_1A'O_2$ là hình bình hành. Từ đó dễ dàng suy ra quỹ tích trung điểm $I$ của $O_1O_2$ là đường trung bình $B'C'$ của tam giác $A'CB$ trừ hai đầu mút $B'$ và $C'$.

### Bài 10/110

*Cho $x, y, z$ là các số khác nhau và $a, b, c$ là những số dương. Chứng minh rằng nếu*

$$(x + y)\lg a = (y + z)\lg b = (z + x)\lg c$$

*thì*

$$\left(\frac{a}{b}\right)^{y^2} \cdot \left(\frac{b}{c}\right)^{z^2} \cdot \left(\frac{c}{a}\right)^{x^2} = 1.$$

**Lời giải.** Bạn Tô Thành Tuấn, lớp 12C trường Lê Quý Đôn, TP. Hồ Chí Minh đã phát biểu và chứng minh bài toán tổng quát sau:

*Cho $x_1, x_2, \dots, x_n$ là những số khác nhau và $a_1, a_2, \dots, a_n$ là những số dương. Chứng minh rằng nếu*

$$(x_1 + x_2)\lg a_1 = (x_2 + x_3)\lg a_2 = \dots = (x_n + x_1)\lg a_n$$

*thì*

$$\left(\frac{a_1}{a_2}\right)^{x_2^2} \left(\frac{a_2}{a_3}\right)^{x_3^2} \dots \left(\frac{a_{n-1}}{a_n}\right)^{x_n^2} \left(\frac{a_n}{a_1}\right)^{x_1^2} = 1.$$

*Giải.* Từ đẳng thức $(x_1 + x_2)\lg a_1 = (x_2 + x_3)\lg a_2$ ta có

$$\lg\left(\frac{a_1^{x_1} a_1^{x_2}}{a_2^{x_2} a_2^{x_3}}\right) = 0 \iff \frac{a_1^{x_1} a_1^{x_2}}{a_2^{x_2} a_2^{x_3}} = 1$$

hay

$$\left(\frac{a_1}{a_2}\right)^{x_2} = \frac{a_2^{x_3}}{a_1^{x_1}}.$$

Vậy

$$\left(\frac{a_1}{a_2}\right)^{x_2^2} = \frac{a_2^{x_3 x_2}}{a_1^{x_1 x_2}}.$$

Chứng minh một cách tương tự, từ đẳng thức $(x_2 + x_3)\lg a_2 = (x_3 + x_4)\lg a_3$ ta có

$$\left(\frac{a_2}{a_3}\right)^{x_3^2} = \frac{a_3^{x_4 x_3}}{a_2^{x_2 x_3}}$$

$\dots$

từ đẳng thức $(x_n + x_1)\lg a_n = (x_1 + x_2)\lg a_1$ ta có

$$\left(\frac{a_n}{a_1}\right)^{x_1^2} = \frac{a_1^{x_2 x_1}}{a_n^{x_n x_1}}.$$

Vậy

$$\left(\frac{a_1}{a_2}\right)^{x_2^2} \left(\frac{a_2}{a_3}\right)^{x_3^2} \dots \left(\frac{a_n}{a_1}\right)^{x_1^2} = \left(\frac{a_2^{x_3 x_2}}{a_1^{x_1 x_2}}\right)\left(\frac{a_3^{x_4 x_3}}{a_2^{x_2 x_3}}\right)\dots\left(\frac{a_1^{x_2 x_1}}{a_n^{x_n x_1}}\right) = 1.$$

Với $n = 3$, $x_1 = x, x_2 = y, x_3 = z$ và $a_1 = a, a_2 = b, a_3 = c$ ta trở về bài toán 10/110.

*L. H.*
