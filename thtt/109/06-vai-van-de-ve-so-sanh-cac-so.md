---
layout: thtt_article
title: "Vài vấn đề về so sánh các số"
slug: "06-vai-van-de-ve-so-sanh-cac-so"
section: "Tìm hiểu sâu thêm toán học phổ thông"
category: "Tìm hiểu sâu thêm toán học phổ thông"
author: "Nguyễn Viết Thành"
issue: 109
month: 4
year: 1979
magazine_pages: "14–16"
pages: "Tr. 14–16"
lang: vi
permalink: /thtt/109/06-vai-van-de-ve-so-sanh-cac-so/
prev_url: /thtt/109/05-cong-thuc-sin/
next_url: /thtt/109/07-mot-bat-dang-thuc-da-duoc-giai-quyet/
---

So sánh các số, nhất là các số lớn là một việc rất khó khăn và phức tạp. Đặc biệt các số đó lại ở dạng không cố định thì việc tìm các dấu bất đẳng thức giữa chúng lại càng khó khăn. Thế nhưng trong chương trình toán ở trường phổ thông lại rất ít đề cập đến vấn đề này. Qua bài báo này tôi muốn trao đổi với các bạn phương pháp giải một số bài toán dạng đó.

### Bài toán 1

*Số nào lớn hơn trong hai số*

$$2^{3^{100}} \quad \text{và} \quad 3^{2^{100}}.$$

**Lời giải.** Ta sẽ chứng minh rằng $2^{3^{100}} > 3^{2^{100}}$.

Thật vậy, từ $(3/2)^2 > 2$ ta suy ra

$$(3/2)^{100} > 2 \quad \text{hay} \quad 3^{100} > 2 \cdot 2^{100}.$$

Từ đó

$$2^{3^{100}} > 4^{2^{100}} > 3^{2^{100}} \quad (\text{đpcm}).$$

### Bài toán 2

*Số nào lớn hơn trong hai số*

$$5^{10} + 6^{10} \quad \text{và} \quad 7^{10}.$$

**Lời giải.**

*Cách 1:* Ta chứng minh rằng $5^{10} + 6^{10} < 7^{10}$.

Thật vậy, ta có $5^{10} + 6^{10} < 2 \cdot 6^{10}$.

Vậy điều cần chứng minh tương đương với

$$2 \cdot 6^{10} < 7^{10} \quad \text{hay} \quad (7/6)^{10} > 2.$$

Theo bất đẳng thức Becnuli, ta được

$$(7/6)^{10} = (1 + 1/6)^{10} > 1 + 10 \cdot \frac{1}{6} > 2,$$

đó là điều phải chứng minh.

*Cách 2:* Ta có $5^3 + 6^3 = 341 < 343 = 7^3$, hay

$$(5/7)^3 + (6/7)^3 < 1.$$

Mặt khác $(5/7)^{10} < (5/7)^3$ và $(6/7)^{10} < (6/7)^3$. Từ đó

$$(5/7)^{10} + (6/7)^{10} < 1,$$

nghĩa là

$$5^{10} + 6^{10} < 7^{10}.$$

Bài toán 2 không phải là bài toán quá khó, song lời giải của nó là cơ sở để ta suy nghĩ giải các bài toán tổng quát hơn.

### Bài toán 3

*Số nào lớn hơn trong hai số*

$$1^n + 2^n + \dots + 9^n \quad \text{và} \quad 10^n.$$

**Lời giải.** Trước hết ta nhận thấy rằng nếu có một số $n$ nào đó sao cho

$$1^n + 2^n + \dots + 9^n < 10^n$$

thì với mọi số $m \ge n$ ta đều có

$$1^m + 2^m + \dots + 9^m < 10^m.$$

Bây giờ, bằng phép thử trực tiếp, ta được

$$1 + 2 + \dots + 9 > 10, \qquad 1^2 + 2^2 + \dots + 9^2 > 10^2,$$

$$1^3 + 2^3 + \dots + 9^3 > 8^3 + 9^3 = 729 + 512 > 10^3.$$

Như vậy, với $n$ tương đối bé thì bước thử đó làm cho các ước vọng sử dụng các nhận xét của ta mất hiệu quả, song với $n = 7$ ta có:

$$1^7 + 2^7 < 3^7, \quad \text{vì thế} \quad 1^7 + 2^7 + 3^7 < 2 \cdot 3^7 < 4^7.$$

Tiếp tục quá trình đó, bằng cách sử dụng bất đẳng thức Becnuli thì $1^7 + 2^7 + \dots + 8^7 < 2 \cdot 8^7$, $2 \cdot 8^7 < 9^7$ và $2 \cdot 9^7 < 10^7$, tức là $1^7 + 2^7 + \dots + 9^7 < 10^7$.

Với $n = 5$ thì $1^5 + 2^5 + \dots + 9^5 > 10^5$ do có bất đẳng thức $0{,}9^5 + 0{,}8^5 + 0{,}7^5 > 1$.

Các bạn hãy tìm lấy trường hợp $n = 6$. *(Trả lời: $1^6 + 2^6 + \dots + 9^6 < 10^6$).*

Vậy ta đi đến đáp số là:
- Với $1 \le n \le 5$ thì $1^n + 2^n + \dots + 9^n > 10^n$.
- Với $n \ge 6$ thì $1^n + 2^n + \dots + 9^n < 10^n$.

### Bài toán 4

*Số nào lớn hơn trong hai số*

$$1 + 2^2 + 3^3 + \dots + 1000^{1000} \quad \text{và} \quad 2^{2^{2^{2^2}}}.$$

**Lời giải.** Ta có

$$2^{2^{2^{2^2}}} = 2^{2^{2^4}} = 2^{2^{16}}.$$

Vì $2^{10} = 1024 > 10^3$ và $2^6 = 64$ nên $2^{16} > 64000$, nghĩa là

$$2^{2^{2^{2^2}}} > 2^{64000}.$$

Mặt khác

$$1 + 2^2 + 3^3 + \dots + 1000^{1000} < 1000 \cdot 1000^{1000} = 1000^{1001} < (2^{10})^{1001} = 2^{10010}.$$

Do $2^{64000} > 2^{10010}$ nên

$$1 + 2^2 + 3^3 + \dots + 1000^{1000} < 2^{2^{2^{2^2}}}.$$

### Bài toán 5

*Số nào lớn hơn trong hai số*

$$\left. 2^{2^{\cdot^{\cdot^{\cdot^2}}}} \right\} n \quad \text{và} \quad \underbrace{22\dots 2}_{n}^{\underbrace{22\dots 2}_{n}}.$$

**Lời giải.** Ta hãy đặt

$$a_n = \left. 2^{2^{\cdot^{\cdot^{\cdot^2}}}} \right\} n \qquad \text{và} \qquad b_n = \underbrace{22\dots 2}_{n}^{\underbrace{22\dots 2}_{n}}.$$

Khi đó $a_1 = 2$, $a_2 = 4$, $a_3 = 16$, $a_4 = 65536$; $b_1 = 4$.

Như vậy dễ thấy rằng $a_1 < b_1$, $a_2 < b_2$, $a_3 < b_3$, $a_4 < b_4$.

Ta hãy xem $a_5$ và $b_5$, ta có:

$$a_5 = 2^{a_4} = 2^{65536}, \qquad b_5 = 22222^{22222}.$$

Ta chứng minh $a_5 < b_5$. Thật vậy, vì $22222 > 1024 = 2^{10}$ nên

$$22222^{22222} > (2^{10})^{22222} = 2^{222220} > 2^{65536},$$

tức là $b_5 > a_5$.

Ta hãy chứng minh rằng với $n \ge 6$ thì $a_n > b_n$.

Ta có $\underbrace{22\dots 2}_{n} < 10^n$ nên

$$b_n < (10^n)^{10^n} = 10^{n \cdot 10^n} < (2^4)^{n (2^4)^n} = 2^{4n \cdot 2^{4n}} < 2^{2^{5n}},$$

tức là $b_n < 2^{2^{5n}}$.

Mặt khác ta luôn có $a_{n-2} > 5n$ với $n \ge 6$, do đó

$$a_n = 2^{2^{a_{n-2}}} > 2^{2^{5n}} > b_n.$$

Vậy ta có kết quả:
- Với $1 \le n \le 5$ thì $a_n < b_n$.
- Với $6 \le n$ thì $a_n > b_n$.

---

Bây giờ bạn hãy chọn lấy một dãy số tự nhiên liên tiếp $k, k+1, \dots, k+n$ với $k > 2$ và lập các số theo quy luật sau:

$$k^{(k+1)^{\cdot^{\cdot^{\cdot^{k+n}}}}} \qquad \text{và} \qquad (k+1)^{(k+2)^{\cdot^{\cdot^{\cdot^{(k+n)^k}}}}}.$$

### Bài toán 6

*Hai số vừa lập được thì số nào lớn hơn?*

**Lời giải.** Ta sử dụng bất đẳng thức: với $k < n$ ($k \ge 3$) thì $\sqrt[k]{k} > \sqrt[n]{n}$ mà đã có lần chứng minh trên báo *Toán học và Tuổi trẻ*.

Trở lại bài toán, ta hãy đặt

$$a = (k+1)^{(k+2)^{\cdot^{\cdot^{\cdot^{k+n}}}}}$$

thì bài toán đưa về so sánh hai số $k^a$ và $a^k$ với $k, a > 1$.

Rõ ràng $k^a > a^k$ (vì nó tương đương với $\sqrt[k]{k} > \sqrt[a]{a}$).

Bây giờ cùng với dãy số đó, song ta lập các số theo một quy luật phức tạp hơn.

### Bài toán 7

*Số nào lớn hơn trong hai số*

$$(k+i)^{k^{(k+1)^{\cdot^{\cdot^{\cdot^{(k+i-1)^{(k+i+1)^{\cdot^{\cdot^{\cdot^{k+n}}}}}}}}}} \qquad \text{và} \qquad (k+i+1)^{k^{(k+1)^{\cdot^{\cdot^{\cdot^{(k+i)^{(k+i+2)^{\cdot^{\cdot^{\cdot^{k+n}}}}}}}}}}$$

*trong đó $k > 1$, $1 \le i \le n$.*

**Lời giải.** Ta hãy đặt

$$a = k^{(k+1)^{\cdot^{\cdot^{\cdot^{k+i-1}}}}} \qquad \text{và} \qquad b = (k+i+2)^{(k+i+3)^{\cdot^{\cdot^{\cdot^{k+n}}}}}$$

thì rõ ràng $a > 2$ và $b > 2$, và bài toán đưa về so sánh hai số

$$(k+i)^{a^{(k+i+1)^b}} \qquad \text{và} \qquad (k+i+1)^{a^{(k+i)^b}}.$$

Trước hết ta chứng minh rằng với $k > 1$, $a > 2$, $b > 2$ thì

$$a^{(k+i+1)^b} > 2 a^{(k+i)^b}.$$

Thật vậy, do $(k+i+1)^b > (k+i)^b + 1$ nên

$$a^{(k+i+1)^b} > a^{(k+i)^b + 1} = a \cdot a^{(k+i)^b} > 2 a^{(k+i)^b}.$$

Trở lại bài toán ta thấy:

$$(k+i)^{a^{(k+i+1)^b}} > (k+i)^{2 a^{(k+i)^b}} = (k^2 + 2ki + i^2)^{a^{(k+i)^b}} > (k+i+1)^{a^{(k+i)^b}}.$$

Bài toán được giải quyết.

---

Trong dãy số tự nhiên đó, bạn hãy cố gắng tìm tòi, thiết lập các bài toán và giải quyết nó, đó không phải là một việc làm vô ích. Sau đó bạn hãy chọn dãy số $a_1, a_2, \dots, a_n$ thỏa mãn $a_1 < a_2 < \dots < a_n$ và tiến hành tương tự, chắc bạn sẽ khám phá được nhiều điều bổ ích.

Các bạn hãy giải các bài toán sau đây.

### Bài toán 8

*Số nào lớn hơn trong hai số:*

a) $\left. 2^{3^{2^{\cdot^{\cdot^{\cdot}}}}} \right\} n$ và $\left. 3^{2^{3^{\cdot^{\cdot^{\cdot}}}}} \right\} n$;

b) $5^{5^{5^{5^5}}}$ và $6^{6^{6^6}}$;

c) $300!$ và $100^{300}$.

### Bài toán 9

*Số nào lớn nhất trong những số sau:*

$$\underbrace{11\dots 1}_{1979}^{\underbrace{11\dots 1}_{1979}}, \qquad 10^{10^{10^{10}}}, \qquad 5^{5^{5^{5^5}}} \qquad \text{và} \qquad 2^{3^{\cdot^{\cdot^{\cdot^{10}}}}}.$$

### Bài toán 10

*Số nào lớn hơn trong hai số sau:*

a) $\left. 2^{2^{\cdot^{\cdot^{\cdot^2}}}} \right\} n+2$ và $\left. 3^{3^{\cdot^{\cdot^{\cdot^3}}}} \right\} n$;

b) $3^{3^{3^3}}$ và $1979^{1979}$.
