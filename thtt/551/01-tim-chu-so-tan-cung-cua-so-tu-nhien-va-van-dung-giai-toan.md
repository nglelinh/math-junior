---
layout: thtt_article
title: "Tìm chữ số tận cùng của số tự nhiên và vận dụng giải toán"
slug: "01-tim-chu-so-tan-cung-cua-so-tu-nhien-va-van-dung-giai-toan"
section: "Dành cho Trung học Cơ sở"
author: "Vũ Hữu Chín (GV THCS Hồng Bàng, TP. Hải Phòng)"
issue: 551
month: 5
year: 2023
magazine_pages: "1–9, 20"
pages: "1–9, 20"
lang: vi
permalink: /thtt/551/01-tim-chu-so-tan-cung-cua-so-tu-nhien-va-van-dung-giai-toan/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/551/photos/sec-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học Cơ sở">
</figure>

Bài viết này giới thiệu với bạn đọc một số bài toán về tìm các chữ số cuối cùng của một số tự nhiên và vận dụng để giải một số bài toán khác. Để bắt đầu, trước tiên chúng ta nhắc lại một số tính chất về đồng dư.

1. Với $a, b, c, d, m \in \mathbb{N}^*$, nếu $a \equiv b \pmod m$ và $c \equiv d \pmod m$ thì $a + c \equiv b + d \pmod m$; $a - c \equiv b - d \pmod m$; $ac \equiv bd \pmod m$.
2. Với $a, b, m, n \in \mathbb{N}^*$, nếu $a \equiv b \pmod m$ thì $a^n \equiv b^n \pmod m$.
3. Với $k, n \in \mathbb{N}^*$, ta có:
   - $1^k \equiv 1 \pmod{10}$; $5^k \equiv 5 \pmod{10}$; $6^k \equiv 6 \pmod{10}$;
   - $3^{4k} = 9^{2k} \equiv 1 \pmod{10}$; $7^{4k} \equiv 1 \pmod{10}$;
   - $2^{4k} = 4^{2k} \equiv 6 \pmod{10}$;
   - $n^{4k+1} \equiv n \pmod{10}$.
4. Tích của $2$ số tự nhiên liên tiếp chỉ có tận cùng là: $0;\ 2;\ 6$.
5. Số chính phương có tận cùng là: $0;\ 1;\ 4;\ 5;\ 6;\ 9$.

## Dạng 1. Tìm chữ số tận cùng của số tự nhiên

**Bài 1.1.**
a) *Tìm chữ số cuối cùng của số $A = 13^{13} + 16^{16} + 2009^{2009}$.*
b) *Tìm chữ số cuối cùng của số $B = 1^{2022} + 2^{2022} + 3^{2022} + \dots + 2021^{2022} + 2022^{2022}$.*

**Lời giải.**

a) Ta có $13^{4k} \equiv 1 \pmod{10}$. Do đó $13^{13} = 13^{4\cdot 3 + 1} = 13^{4\cdot 3}\cdot 13 \equiv 1\cdot 13 \equiv 3 \pmod{10}$.
Ta có $16^{16} \equiv 6 \pmod{10}$; $9^{2k} \equiv 1 \pmod{10} \Rightarrow 2009^{2009} = 2009^{2\cdot 1004 + 1} = 2009^{2\cdot 1004}\cdot 2009 \equiv 1\cdot 2009 \equiv 9 \pmod{10}$.
Vậy $A \equiv 3 + 6 + 9 \equiv 8 \pmod{10}$. Do đó chữ số tận cùng của số $A$ là $8$.

b) Chia tổng $B$ thành $203$ tổng, trong đó $202$ tổng đầu mỗi tổng có $10$ số hạng, tổng thứ $203$ có $2$ số hạng:
$$B = (1^{2022} + 2^{2022} + \dots + 10^{2022}) + (11^{2022} + 12^{2022} + \dots + 20^{2022}) + \dots + (2011^{2022} + \dots + 2020^{2022}) + (2021^{2022} + 2022^{2022}).$$
Ta có $n^{4k+1} \equiv n \pmod{10} \Rightarrow n^{4k+2} \equiv n^2 \pmod{10}$; $2022 = 4\cdot 505 + 2$. Suy ra:
$$B \equiv (1^2 + 2^2 + \dots + 10^2) + (11^2 + \dots + 20^2) + \dots + (2011^2 + \dots + 2020^2) + (2021^2 + 2022^2) \pmod{10}.$$
Xét $202$ tổng đầu, mỗi tổng đều có các chữ số tận cùng của các số hạng là $1; 4; 9; 6; 5; 6; 9; 4; 1; 0$ (xếp theo thứ tự). Chữ số tận cùng của mỗi tổng này là $5$. Do đó $B \equiv 202\cdot 5 + 1 + 4 \equiv 5 \pmod{10}$. Vậy chữ số tận cùng của số $B$ là $5$.

*Nhận xét.* Đối với phần b) ta có thể giải bài toán tổng quát "Tìm chữ số cuối cùng của số $B = 1^n + 2^n + 3^n + \dots + 2021^n + 2022^n$". Để giải bài toán này ta xét $n = 4k + r,\ r \in \{ 0; 1; 2; 3 \},\ k \in \mathbb{N}$.

**Bài 1.2.**
a) *Tìm chữ số tận cùng của số $S = 1^1 + 2^2 + 3^3 + \dots + 2022^{2022}$.*
b) *Tìm chữ số tận cùng của số $S = 2^1 + 3^5 + 4^9 + \dots + n^{4n-7} + \dots + 503^{2005}$.*

**Lời giải.**

a) Chia tổng $S$ thành $203$ tổng, trong đó $202$ tổng đầu mỗi tổng có $10$ số hạng, tổng thứ $203$ có $2$ số hạng:
$$S = (1^1 + 2^2 + \dots + 10^{10}) + (11^{11} + 12^{12} + \dots + 20^{20}) + \dots + (2011^{2011} + \dots + 2020^{2020}) + (2021^{2021} + 2022^{2022}).$$
Xét $202$ tổng đầu, mỗi tổng đều có các chữ số tận cùng của các số hạng là $1; 4; 7; 6; 5; 6; 3; 6; 9; 0$ (không kể thứ tự). Chữ số tận cùng của mỗi tổng này là $7$. Ta có $2021^{2021} \equiv 1 \pmod{10}$; $2022^{2022} = 2022^{4\cdot 505 + 2} \equiv 2^{4\cdot 505}\cdot 2^2 \equiv 6\cdot 4 \equiv 4 \pmod{10}$.
Suy ra $S \equiv 202\cdot 7 + 1 + 4 \equiv 9 \pmod{10}$. Vậy $S$ có chữ số tận cùng là $9$.

b) Với $n \in \mathbb{Z},\ n \ge 2$, ta có $n^{4k+1} \equiv n \pmod{10}$.
Số mũ của các số hạng của tổng $S$ có dạng $4n - 7 = 4(n - 2) + 1 = 4k + 1$ với $k = n - 2$, còn cơ số là các số tự nhiên liên tiếp từ $2$ đến $503$. Suy ra $S \equiv 2 + 3 + 4 + \dots + 502 + 503 \pmod{10}$.
- *Cách 1.* $S \equiv \dfrac{(2 + 503)\cdot 502}{2} = 505\cdot 251 \equiv 5 \pmod{10}$. Vậy $S$ có tận cùng là $5$.
- *Cách 2.* Chia tổng $S$ thành $51$ tổng ($50$ tổng đầu mỗi tổng có $10$ số hạng có tổng chữ số tận cùng là $0 + 1 + \dots + 9 = 45$, tổng thứ $51$ là $502 + 503$). Suy ra $S \equiv 45\cdot 50 + 2 + 3 \equiv 5 \pmod{10}$. Vậy $S$ có tận cùng là $5$.

*Nhận xét.* Từ phần b) ta có thể giải các bài toán tương tự: *Tìm chữ số tận cùng của tổng $S = 2^2 + 3^6 + 4^{10} + \dots + n^{4n-6} + \dots + 507^{2022}$.*

**Bài 1.3.** *Tìm hai chữ số tận cùng của số $2003^{2004^{2005^{2013} } }$.*

**Lời giải.** Đặt $A = 2003^{2004^{2005^{2013} } }$, $B = 2004^{2005^{2013} }$.
- *Cách 1.* Do $2004 \;\vdots\; 4$ nên $B \;\vdots\; 4$. Lại có $2004 \equiv -1 \pmod 5$ nên $B \equiv -1 \pmod 5$. Suy ra $B = 5k + 4\ (k \in \mathbb{N}^*)$. Do $B \;\vdots\; 4$ nên $5k \;\vdots\; 4 \Rightarrow k \;\vdots\; 4 \Rightarrow k = 4t\ (t \in \mathbb{N}^*)$. Vậy $B = 20t + 4\ (t \in \mathbb{N}^*)$ (1). Lại có $2003 \equiv 3 \pmod{100}$, suy ra:
$$A = 2003^B \equiv 3^{20t + 4} \equiv (3^{20})^t \cdot 3^4 \equiv 1 \cdot 81 \equiv 81 \pmod{100}.$$
Vậy hai chữ số tận cùng của số $A$ là $81$.
- *Cách 2.* Ta có $2004 \equiv 4 \pmod{20}$ nên $B \equiv 4^{2005^{2013} } \pmod{20}$. Với $k \in \mathbb{N}^*$ thì $4^{2k+1} - 4 = 4(4^{2k} - 1) = 4(16^k - 1) \;\vdots\; 20$ (vì $16^k - 1$ có tận cùng là $5$). Do đó $B \equiv 4^{2k+1} \equiv 4 \pmod{20}$, hay $B = 20t + 4\ (t \in \mathbb{N}^*)$. Tương tự trên, $A \equiv 81 \pmod{100}$. Vậy hai chữ số tận cùng của $A$ là $81$.

**Bài 1.4.**
a) *Tìm hai chữ số cuối cùng của số $A = 41^{106} + 57^{2022}$.*
b) *Tìm hai chữ số cuối cùng của số $9^{9^9}$.*

**Lời giải.**

a) Có $41^2 \equiv 81 \pmod{100} \Rightarrow 41^4 \equiv 81^2 \equiv 61 \pmod{100} \Rightarrow 41^5 \equiv 61\cdot 41 \equiv 1 \pmod{100} \Rightarrow (41^5)^{21} = 41^{105} \equiv 1 \pmod{100} \Rightarrow 41^{106} \equiv 41 \pmod{100}$.
Ta có $57^4 \equiv 1 \pmod{100} \Rightarrow 57^{2022} = (57^4)^{505}\cdot 57^2 \equiv 1\cdot 49 \equiv 49 \pmod{100}$.
Suy ra $A = 41^{106} + 57^{2022} \equiv 41 + 49 = 90 \pmod{100}$. Vậy hai chữ số cuối cùng của $A$ là $90$.

b) Ta có $9^{10} \equiv 1 \pmod{100}$ và $9^9 = 387420489 = 38742048\cdot 10 + 9$. Suy ra:
$$9^{9^9} = (9^{10})^{38742048}\cdot 9^9 \equiv 1\cdot 9^9 = 387420489 \equiv 89 \pmod{100}.$$
Vậy hai chữ số cuối cùng của số $9^{9^9}$ là $89$.

**Bài 1.5.**
a) *Tìm hai chữ số cuối cùng của số $N = 2^{1999} + 2^{2000} + 2^{2001}$.*
b) *Tìm hai chữ số cuối cùng của các số $2^{999},\ 3^{999}$.*

**Lời giải.**

a) Ta có $N = 2^{1999}(1 + 2 + 2^2) = 7\cdot 2^9\cdot 2^{10}\cdot 2^{1980} = 7\cdot 2^9\cdot 2^{10}\cdot (2^{20})^{99}$.
Ta có $2^9 \equiv 12 \pmod{100}$; $2^{10} \equiv 24 \pmod{100} \Rightarrow 2^{20} = (2^{10})^2 \equiv 24^2 \equiv 76 \pmod{100}$.
Mà $76^n \equiv 76 \pmod{100}$ với mọi $n \in \mathbb{N}^*$. Do đó $N \equiv 7\cdot 12\cdot 24\cdot 76 \equiv 16 \pmod{100}$. Vậy $N$ có hai chữ số tận cùng là $16$.

b)
- Ta có $2^{10} = 1024 \equiv -1 \pmod{25} \Rightarrow 2^{1000} = (2^{10})^{100} \equiv (-1)^{100} \equiv 1 \pmod{25}$. Do đó $2$ chữ số cuối cùng của $2^{1000}$ có thể là $01; 26; 51; 76$. Do $2^{1000}$ chia hết cho $4$ nên hai chữ số cuối cùng $2^{1000}$ là $76$. Chia số này cho $2$ thì hai chữ số cuối cùng là $38$ ($76 : 2 = 38$) hoặc $88$ ($176 : 2 = 88$). Lại có $2^{1000} : 2 = 2^{999}$ chia hết cho $4$, nên hai chữ số cuối cùng của $2^{999}$ là $88$.
- Ta có $3^4 = 81 \equiv -19 \pmod{100} \Rightarrow 3^8 \equiv (-19)^2 \equiv 61 \pmod{100}$. Suy ra $3^{10} \equiv 61\cdot 9 \equiv 49 \pmod{100} \Rightarrow 3^{100} \equiv 49^{10} \pmod{100}$. Ta có $49^2 \equiv 1 \pmod{100} \Rightarrow 3^{100} \equiv 1 \pmod{100}$, do đó $3^{1000} \equiv 1 \pmod{100}$.
Vậy hai chữ số tận cùng của $3^{1000}$ là $01$. Số $3^{1000}$ là bội của $3$ nên chữ số hàng trăm của nó khi chia cho $3$ phải cho số dư là $2$ (chia tiếp thì số $201$ chia hết cho $3$, còn $001, 101$ không chia hết cho $3$). Vậy số $3^{999} = 3^{1000} : 3$ có $2$ chữ số tận cùng là $67$ (vì $201 : 3 \equiv 501 : 3 \equiv 801 : 3 \equiv 67 \pmod{100}$).

**Bài 1.6.**
a) *Tìm $3$ chữ số cuối cùng của số $A = 11^{2011^{2014} }$.*
b) *Tìm $3$ chữ số cuối cùng của số $B = 2^{9^{2020} }$.*

**Lời giải.**

a) Ta có $11^1 \equiv 11,\ 11^2 \equiv 121,\ 11^3 \equiv 331,\ 11^4 \equiv 641,\ 11^5 \equiv 51,\ 11^6 \equiv 561,\ 11^7 \equiv 171,\ 11^8 \equiv 881,\ 11^9 \equiv 691,\ 11^{10} \equiv 601,\ 11^{20} \equiv 201 \pmod{1000}$, suy ra $11^{50} \equiv (11^{20})^2\cdot 11^{10} \equiv 1 \pmod{1000}$ (1).
Xét $2011^1 \equiv 11,\ 2011^2 \equiv 21,\ 2011^3 \equiv 31,\ 2011^4 \equiv 41,\ 2011^5 \equiv 1 \pmod{50}$, nên $2011^{2014} \equiv (2011^5)^{402}\cdot 2011^4 \equiv 41 \pmod{50} \Rightarrow 2011^{2014} = 50k + 41\ (k \in \mathbb{N})$ (2).
Từ (1) và (2) suy ra $A = 11^{50k+41} = (11^{50})^k\cdot 11^{40}\cdot 11 \equiv 1\cdot 201^2\cdot 11 \equiv 411 \pmod{1000}$. Vậy ba chữ số cuối của $A$ là $411$.

b) Tính đồng dư của $2^{9^n}$ theo $\bmod 1000$:
- $2^{9^1} = 512 \equiv 512$; $2^{9^2} \equiv 512^9 \equiv 352$; $2^{9^3} \equiv 352^9 \equiv 912$; $2^{9^4} \equiv 912^9 \equiv 952$; $2^{9^5} \equiv 952^9 \equiv 312$;
- $2^{9^6} \equiv 312^9 \equiv 552$; $2^{9^7} \equiv 552^9 \equiv 712$; $2^{9^8} \equiv 712^9 \equiv 152$; $2^{9^9} \equiv 152^9 \equiv 112$; $2^{9^{10} } \equiv 112^9 \equiv 752$; $2^{9^{11} } \equiv 752^9 \equiv 512 \pmod{1000}$.

Do đó chu kỳ lặp lại là $10$. Vì $2020 \equiv 10 \pmod{10}$ nên $B = 2^{9^{2020} }$ có ba chữ số cuối cùng là $752$.

**Bài 1.7.** *Tìm chữ số hàng trăm của số $A = 29^{2016}$.*

**Lời giải.** Ta có theo $\bmod 1000$: $29^2 \equiv 841$, $29^3 \equiv 389$, $29^4 \equiv 281$, $29^5 \equiv 149$, $29^6 \equiv 321$, $29^7 \equiv 309$, $29^8 \equiv 961$, $29^9 \equiv 869$, $29^{10} \equiv 201$, $29^{20} \equiv 401$, $29^{30} \equiv 601$, $29^{40} \equiv 801$, $29^{50} = 29^{40}\cdot 29^{10} \equiv 801\cdot 201 \equiv 1 \pmod{1000}$.
Do $2016 = 40\cdot 50 + 16$ nên $A = (29^{50})^{40}\cdot 29^{16} \equiv 29^{10}\cdot 29^6 \equiv 201\cdot 301 \equiv 521 \pmod{1000}$ (lưu ý $29^6 \equiv 321$ nên $201\cdot 321 \equiv 521 \pmod{1000}$). Vậy chữ số hàng trăm của $A$ là $5$.

**Bài 1.8.** *Tìm $5$ chữ số cuối cùng của số $F_{24} = 2^{2^{24} } + 1$.*

**Lời giải.** Ta tìm số dư của $F_{24} = 2^{2^{24} } + 1$ cho $100000$. Vì $2^{2^{n+1} } = (2^{2^n})^2$ nên nếu $2^{2^n} \equiv a \pmod c$ thì $2^{2^{n+1} } \equiv a^2 \pmod c$. Tính lần lượt đồng dư của $2^{2^n}$ theo $\bmod 100000$:
- $2^{2^1} \equiv 4$; $2^{2^2} \equiv 16$; $2^{2^3} \equiv 256$; $2^{2^4} \equiv 65536$; $2^{2^5} \equiv 67296$; $2^{2^6} \equiv 51616$; $2^{2^7} \equiv 11456$; $2^{2^8} \equiv 39936$;
- $2^{2^9} \equiv 84096$; $2^{2^{10} } \equiv 37216$; $2^{2^{11} } \equiv 30656$; $2^{2^{12} } \equiv 90336$; $2^{2^{13} } \equiv 92896$; $2^{2^{14} } \equiv 66816$; $2^{2^{15} } \equiv 77856$; $2^{2^{16} } \equiv 56736$;
- $2^{2^{17} } \equiv 73696$; $2^{2^{18} } \equiv 416$; $2^{2^{19} } \equiv 73056$; $2^{2^{20} } \equiv 79136$; $2^{2^{21} } \equiv 6496$; $2^{2^{22} } \equiv 98016$; $2^{2^{23} } \equiv 36256$; $2^{2^{24} } \equiv 97536$.

Vậy $F_{24} = 2^{2^{24} } + 1 \equiv 97537 \pmod{100000}$. Năm chữ số cuối cùng của $F_{24}$ là $97537$.

**Bài 1.9.** *Tìm $12$ chữ số tận cùng của số tự nhiên $5^{1040}$.*

**Lời giải.** Ta có $1024 = 2^{10}$ là lũy thừa của $2$ lớn nhất không vượt quá $1040$. Xét:
$$A = 5^{1040} - 5^{16} = 5^{16}(5^{1024} - 1) = 5^{16}\left[(5^{512})^2 - 1\right],$$
nên $A \;\vdots\; 5^{12}$ (1). Khai triển tiếp:
$$A = 5^{16}(5^{512} + 1)(5^{256} + 1)(5^{128} + 1)\dots(5^{16} + 1)(5^8 + 1)(5^4 + 1)(5^2 + 1)(5^2 - 1).$$
Vì $5^n + 1 \;\vdots\; 2$ nên tích $9$ thừa số dạng $(5^{2^j} + 1)$ chia hết cho $2^9$, lại có $(5^2 - 1) = 24 \;\vdots\; 2^3$, do đó $A \;\vdots\; 2^{12}$ (2).
Từ (1) và (2) suy ra $(5^{1040} - 5^{16}) \;\vdots\; 10^{12}$. Vậy $5^{1040}$ và $5^{16}$ có $12$ chữ số tận cùng giống nhau. Ta tính được $5^{14} = 6103515625$, $5^{16} = 152587890625$. Vậy $12$ chữ số tận cùng của $5^{1040}$ là $152587890625$.

**Bài 1.10.** *Số $A = 2^{100}$ có bao nhiêu chữ số? Tìm chữ số đầu tiên bên trái của số đó.*

**Lời giải.** Ta có $2^{10} = 1024 > 10^3 \Rightarrow 2^{100} > 10^{30}$ (1).
Lại có $2^{10} = 1024 < 1025$, suy ra $\dfrac{2^{100} }{10^{30} } = \left(\dfrac{2^{10} }{10^3}\right)^{10} < \left(\dfrac{1025}{1000}\right)^{10} = \left(\dfrac{41}{40}\right)^{10}$.
Nếu $0 < b < a$ thì $\dfrac{a + 1}{b + 1} < \dfrac{a}{b}$, nên $\dfrac{41}{40} < \dfrac{40}{39} < \dfrac{39}{38} < \dots < \dfrac{32}{31} < \dfrac{31}{30}$.
Do đó:
$$\frac{2^{100} }{10^{30} } < \left(\frac{41}{40}\right)^{10} < \frac{40}{39}\cdot\frac{39}{38}\cdot\frac{38}{37}\cdots\frac{32}{31}\cdot\frac{31}{30} = \frac{4}{3} < 2 \Rightarrow 2^{100} < 2\cdot 10^{30} \quad (2).$$
Từ (1) và (2) suy ra $10^{30} < 2^{100} < 2\cdot 10^{30}$. Vậy $A = 2^{100}$ có $31$ chữ số và chữ số đầu tiên bên trái là số $1$.

**Bài 1.11.** *Tìm bốn chữ số đầu tiên bên trái của số $A = 1 + 2^2 + 3^3 + \dots + 1000^{1000}$.*

**Lời giải.** Ta có $1000^{999} > 1000^{999} - 1 = 999(1000^{998} + \dots + 1000 + 1) > 999^{999} + 998^{998} + \dots + 2^2 + 1$.
Do đó $1000^{1000} < A < 1000^{1000} + 1000^{999} \Rightarrow 1000\cdot 1000^{999} < A < 1001\cdot 1000^{999}$.
Khi viết trong hệ thập phân, $1000\cdot 1000^{999}$ bắt đầu bằng $1000$ theo sau là $2997$ chữ số $0$, còn $1001\cdot 1000^{999}$ bắt đầu bằng $1001$ theo sau là $2997$ chữ số $0$. Do đó bốn chữ số đầu tiên bên trái của $A$ lần lượt là $1, 0, 0, 0$.

## Dạng 2. Vận dụng chữ số tận cùng để tìm các số tự nhiên

**Bài 2.1.**
a) *Tìm số $\overline{abcd}$ biết rằng $\overline{abcd} + \overline{bcd} + \overline{cd} + d = 4574$.*
b) *Tìm số $\overline{abcd}$ biết rằng $\overline{abc}\cdot c = \overline{dac}$ ($a, b, d$ khác nhau đôi một).*

**Lời giải.**

a) Từ giả thiết ta có $1000a + 200b + 30c + 4d = 4574$ (1). Xét hàng đơn vị thấy $4d$ tận cùng là $4 \Rightarrow d \in \{ 1; 6 \}$.
- Nếu $d = 1$ thì $100a + 20b + 3c = 457 \Rightarrow 3c$ tận cùng là $7 \Rightarrow c = 9 \Rightarrow 10a + 2b = 43$ (loại).
- Nếu $d = 6$ thì $100a + 20b + 3c = 455 \Rightarrow 3c$ tận cùng là $5 \Rightarrow c = 5 \Rightarrow 10a + 2b = 44$. Tích $2b$ tận cùng là $4 \Rightarrow b \in \{ 2; 7 \}$. Với $b = 2 \Rightarrow a = 4$; với $b = 7 \Rightarrow a = 3$.

Vậy $\overline{abcd} \in \{ 4256; 3756 \}$.

b) Từ giả thiết có $100ac + 10bc + c^2 = 100d + 10a + c$ (1). Suy ra $c^2$ tận cùng là $c\ (c \neq 0)$ nên $c \in \{ 1; 5; 6 \}$.
- Nếu $c = 1$ thì $\overline{abc} = \overline{dac}$, không xảy ra vì $a, b, d$ đôi một khác nhau.
- Nếu $c = 5$ thì $50a + 5b + 2 = 10d + a < 100 \Rightarrow a = 1 \Rightarrow 50 + 5b + 1 = 10d$ (loại).
- Nếu $c = 6$ thì $60a + 6b + 3 = 10d + a < 100 \Rightarrow a = 1 \Rightarrow 6b + 62 = 10d \le 90 \Rightarrow 6b < 30$ và $6b$ tận cùng là $8 \Rightarrow b = 3,\ d = 8$.

Vậy $\overline{abcd} = 1368$.

**Bài 2.2.** *Tìm số tự nhiên $N = \overline{abcd}$ thỏa mãn: $\overline{bc}\cdot 4$ có hai chữ số tận cùng bằng $\overline{cd}$, và $\overline{abcd} - \overline{bc}\cdot 4$ là số chính phương.*

**Lời giải.** Từ giả thiết có $\overline{abcd} - \overline{bc}\cdot 4 = n^2\cdot 100\ (n \in \mathbb{N}^*)$, tương đương $100(n^2 - 10a) = 6\cdot\overline{bc} + d$ (1).
Do $0 \le b, c, d \le 9$ nên $0 < 6\cdot\overline{bc} + d < 640$, suy ra $0 < n^2 - 10a \le 6$. Mà $0 < a \le 9$ nên $(a, n) \in \{ (1; 4), (2; 5), (3; 6), (6; 8), (8; 9) \}$.
- $a = 1, n = 4 \Rightarrow 6\cdot\overline{bc} + d = 600 \Rightarrow d = 6,\ \overline{bc} = 99 \Rightarrow N = 1996$.
- $a = 2, n = 5 \Rightarrow 6\cdot\overline{bc} + d = 500 \Rightarrow b = 8,\ 6c + d = 20$ ($d$ chẵn) $\Rightarrow (c, d) \in \{ (2; 8), (3; 2) \} \Rightarrow N = 2828;\ 2832$.
- $a = 3, n = 6 \Rightarrow 6\cdot\overline{bc} + d = 600 \Rightarrow N = 3996$.
- $a = 6, n = 8 \Rightarrow 6\cdot\overline{bc} + d = 400 \Rightarrow b = 6, c = 6, d = 4 \Rightarrow N = 6664$.
- $a = 8, n = 9 \Rightarrow 6\cdot\overline{bc} + d = 100 \Rightarrow b = 1, c = 6, d = 4 \Rightarrow N = 8164$.

Vậy $N \in \{ 1996; 2828; 2832; 3996; 6664; 8164 \}$.

**Bài 2.3.** *Tìm số tự nhiên có $4$ chữ số $N = \overline{abcd}$ sao cho $\overline{ab}, \overline{ad}$ là hai số nguyên tố và $\overline{db} + c = b^2 + d$.*

**Lời giải.** Do $\overline{ab}, \overline{ad}$ nguyên tố nên $b, d$ lẻ khác $5$ (1). Từ đề bài có $10d + b + c = b^2 + d \Leftrightarrow 9d + c = b(b - 1)$.
Vì $9d + c \ge 9 \Rightarrow b(b - 1) \ge 9 \Rightarrow b > 3$, nên $b \in \{ 7; 9 \}$.
- Với $b = 7$ thì $9d + c = 42 \Rightarrow 3 < d < 5$, trái với (1).
- Với $b = 9$ thì $9d + c = 72 \Rightarrow 7 \le d \le 8$, mà $d$ lẻ nên $d = 7 \Rightarrow c = 9$.
Do $\overline{a9}$ và $\overline{a7}$ đều nguyên tố nên $a \in \{ 1; 2; 5; 7; 8 \} \cap \{ 1; 3; 4; 6; 9 \} = \{ 1 \}$. Vậy $N = 1997$.

**Bài 2.4.** *Tìm các số nguyên tố có $3$ chữ số sao cho nếu ta thay đổi vị trí của các chữ số theo thứ tự bất kỳ ta vẫn có các số là những số nguyên tố.*

**Lời giải.** Gọi số cần tìm là $\overline{abc}$. Vì mọi hoán vị đều nguyên tố nên $a, b, c \in \{ 1; 3; 7; 9 \}$. Xét các bộ $(a, b, c)$ và loại các bộ có hoán vị chia hết cho $3, 7, 11, 13, 17, 19$, còn lại các bộ $(1; 1; 3), (3; 3; 7), (9; 9; 1)$. Các số cần tìm là: $113; 131; 311; 337; 373; 733; 991; 919; 199$.

**Bài 2.5.** *Tìm số tự nhiên có $4$ chữ số thỏa mãn: tổng các chữ số bằng $26$ và ba chữ số cuối có dạng $\overline{aba}$ và là số nguyên tố.*

**Lời giải.** Gọi $N = \overline{xaba}$ ($0 \le x, a, b \le 9;\ x, a \neq 0$). Có $x + 2a + b = 26 \le 9 + 2a + 9 \Rightarrow 2a \ge 8 \Rightarrow a \ge 4$. Vì $\overline{aba}$ nguyên tố nên $a \in \{ 7; 9 \}$.
- Nếu $a = 7$ thì $x + b = 12$; các số $\overline{aba}$ nguyên tố là $757, 787, 797$, tương ứng $N \in \{ 7757; 4787; 3797 \}$.
- Nếu $a = 9$ thì $x + b = 8$; các số $\overline{aba}$ nguyên tố là $919, 929$, tương ứng $N \in \{ 7919; 6929 \}$.

Vậy các số cần tìm là: $7757; 4787; 3797; 7919; 6929$.

**Bài 2.6.** *Tìm các chữ số $a, b, c, d$ khác $0$ và từng đôi một khác nhau sao cho số tự nhiên $\overline{abcda1}$ thỏa mãn $\overline{abcda1} - 4n = n^2\ (n \in \mathbb{N}^*)$.*

**Lời giải.** Ta có $\overline{abcda1} + 4 = n^2 + 4n + 4 \Leftrightarrow \overline{abcda5} = (n + 2)^2$.
Vì số chính phương tận cùng là $5$ có hai chữ số tận cùng là $25$ nên $a = 2$ và $n + 2$ tận cùng là $5$. Ta có $213425 \le (n + 2)^2 \le 298725 \Rightarrow 465 \le n + 2 \le 545$. Thử các giá trị tận cùng $5$ thấy $n + 2 = 525 \Rightarrow 525^2 = 275625$. Vậy $a = 2, b = 7, c = 5, d = 6$.

**Bài 2.7.**
a) *Tìm số chẵn lớn nhất có $5$ chữ số mà $3$ chữ số đầu tạo thành số chính phương và $3$ chữ số cuối tạo thành lập phương đúng.*
b) *Tìm số tự nhiên nhỏ nhất mà lập phương số đó có $4$ chữ số cuối cùng bên phải đều là chữ số $3$.*

**Lời giải.**

a) Gọi $A = \overline{abcde}$ với $\overline{abc} = x^2,\ \overline{cde} = y^3$. Do $A$ chẵn nên $y$ chẵn; $100 \le y^3 \le 999 \Rightarrow y \in \{ 6; 8 \}$.
- Nếu $y = 6 \Rightarrow \overline{cde} = 216 \Rightarrow c = 2$ (loại vì số chính phương không tận cùng bằng $2$).
- Nếu $y = 8 \Rightarrow \overline{cde} = 512 \Rightarrow c = 5 \Rightarrow \overline{ab5} \in \{ 15^2 = 225;\ 25^2 = 625 \}$. Vì $A$ lớn nhất nên $A = 62512$.

b) Gọi số cần tìm là $x$. Ta có $x^3 = \overline{\dots 3333}$ nên $x$ tận cùng là $7$. Lần lượt kiểm tra $2, 3, 4$ chữ số cuối: $77^3$ tận cùng $33$; $477^3$ tận cùng $333$; $6477^3$ tận cùng $3333$. Vậy số tự nhiên nhỏ nhất cần tìm là $6477$.

## Dạng 3. Vận dụng tìm chữ số tận cùng để giải các bài toán

**Bài 3.1.** *Cho $n$ điểm ($n > 2$) trong đó không có ba điểm nào thẳng hàng. Cứ qua hai điểm ta vẽ được một đường thẳng. Số đường thẳng vẽ được có thể là $2022$ được không? Vì sao?*

**Lời giải.** Số đường thẳng vẽ được là $\dfrac{n(n - 1)}{2}$. Nếu $\dfrac{n(n - 1)}{2} = 2022 \Rightarrow n(n - 1) = 4044$. Do tích của hai số tự nhiên liên tiếp chỉ có tận cùng là $0; 2; 6$ nên $4044$ không là tích hai số tự nhiên liên tiếp. Vậy không thể là $2022$.

**Bài 3.2.** *Có thể tìm được số tự nhiên $n$ thỏa mãn $1 + 2 + 3 + \dots + n = 2^{66}$?*

**Lời giải.** Đẳng thức tương đương $n(n + 1) = 2^{67}$. Vế trái tận cùng là $0; 2; 6$, còn $2^{67} = (2^4)^{16}\cdot 2^3 \equiv 6\cdot 8 \equiv 8 \pmod{10}$. Mâu thuẫn. Vậy không tồn tại $n$.

**Bài 3.3.** *Cho số $A$ có $1997$ chữ số trong đó có $1996$ chữ số $5$ và một chữ số khác $5$. Hỏi $A$ có thể là số chính phương không? Tại sao?*

**Lời giải.** Gọi $a \neq 5$ là chữ số còn lại. Tổng các chữ số của $A$ là $1996\cdot 5 + a \equiv 8 + a \pmod 9$. Nếu $A$ chính phương thì $A \equiv 0; 1; 4; 7 \pmod 9$, suy ra $a \in \{ 1; 2; 8 \}$.
- Nếu $A$ tận cùng là $a$: vì $A$ chính phương nên $a = 1$, suy ra $A = (10m + 1)^2 = 100m^2 + 20m + 1$ có chữ số hàng chục là số chẵn (khác $5$), vô lý.
- Nếu $A$ tận cùng khác $a$: thì $A$ tận cùng là $5$, nên $A = (10m + 5)^2 = 100m(m + 1) + 25$, suy ra $a = 2$ (hàng chục) và hàng trăm là số chẵn (khác $5$), vô lý vì chỉ có một chữ số khác $5$.

Vậy $A$ không là số chính phương.

**Bài 3.4.** *Tìm giá trị nhỏ nhất của $n \in \mathbb{N}$ sao cho số $n^2 + n + 1$ phân tích thành tích $4$ số nguyên tố.*

**Lời giải.** Giả sử $n^2 + n + 1 = p_1p_2p_3p_4$ với $p_1 \le p_2 \le p_3 \le p_4$. Vì $n^2 + n + 1 = n(n + 1) + 1$ lẻ và tận cùng là $1; 3; 7$ nên $p_i \ge 3$ và $p_i \neq 5$.
Xét $p_1 = 3 \Rightarrow n = 3k + 1 \Rightarrow 3k^2 + 3k + 1 = p_2p_3p_4$ (không chia hết cho $3$, nên $p_2 \ge 7$).
Với $p_2 = 7 \Rightarrow (3k^2 + 3k + 1) \;\vdots\; 7 \Rightarrow k = 7t + 1$ hoặc $k = 7t + 5$. Chọn $k = 7t + 1$ để $n$ bé nhất, ta có $21t^2 + 9t + 1 = p_3p_4$. Chọn $p_3 = 7 \Rightarrow (9t + 1) \;\vdots\; 7 \Rightarrow t = 7m + 3$. Khi đó $n = 3(7(7m + 3) + 1) + 1 = 147m + 67$. Chọn $m = 0 \Rightarrow n = 67$, kiểm tra $67^2 + 67 + 1 = 3\cdot 7\cdot 7\cdot 31$. Vậy $n = 67$.

**Bài 3.5.** *Cho $x, y$ là các số tự nhiên khác $0$. Tìm giá trị nhỏ nhất của biểu thức $A = \lvert 36^x - 5^y \rvert$.*

**Lời giải.** Ta có $36^x$ tận cùng là $6$, $5^y$ tận cùng là $5$, nên nếu $36^x > 5^y$ thì $A$ tận cùng là $1$, nếu $36^x < 5^y$ thì $A$ tận cùng là $9$. Với $x = 1, y = 2$ thì $A = \lvert 36 - 25 \rvert = 11$. Ta chỉ cần kiểm tra $A = 1$ hoặc $A = 9$:
- Nếu $36^x - 5^y = 1 \Rightarrow 36^x - 1 = 5^y$: vô lý vì $36^x - 1 \;\vdots\; 35 \Rightarrow \;\vdots\; 7$ còn $5^y$ không chia hết cho $7$.
- Nếu $5^y - 36^x = 9 \Rightarrow 36^x + 9 = 5^y$: vô lý vì $36^x + 9 \;\vdots\; 3$ còn $5^y$ không chia hết cho $3$.

Vậy giá trị nhỏ nhất của $A$ là $11$ khi $x = 1, y = 2$.

**Bài 3.6.** *Tìm độ dài cạnh hình vuông là số nguyên. Biết rằng diện tích của hình vuông là số nguyên có $4$ chữ số, trong đó các chữ số hàng đơn vị, hàng chục, hàng trăm giống nhau.*

**Lời giải.** Gọi cạnh hình vuông là $x\ (x \in \mathbb{N}^*)$, ta có $x^2 = \overline{accc}$ với $c \in \{ 0; 1; 4; 6; 9 \}$ (1).
- Nếu $c$ lẻ thì $x^2 = 4k(k + 1) + 1 \equiv 1 \pmod 4$. Mà $\overline{accc} = 100\overline{ac} + 8c + 3c \equiv 3c \pmod 4 \Rightarrow c \equiv 3 \pmod 4 \Rightarrow c \in \{ 3; 7 \}$, trái với (1).
- Nếu $c$ chẵn thì $x^2 \;\vdots\; 4 \Rightarrow 3c \;\vdots\; 4 \Rightarrow c \in \{ 0; 4 \}$. Với $c = 0$ thì $x^2 = 10^2\cdot 10a$ không chính phương. Với $c = 4$ thì $x^2 = \overline{a444}$. Nếu $3 \mid x$ thì $a + 12 \;\vdots\; 9 \Rightarrow a = 6$ ($6444$ không chính phương). Nếu $3 \nmid x$ thì $a + 12 \equiv 1 \pmod 3 \Rightarrow a \in \{ 1; 4; 7 \}$; chỉ có $1444 = 38^2$ là số chính phương.

Vậy cạnh hình vuông là $38$ (đơn vị dài).

## Một số bài toán tương tự

1. a) Cho $A = 1 + 2^2 + 3^3 + \dots + 2021^{2021}$. Tìm chữ số tận cùng của $A$.
   b) Cho $B = 1^{2015} + 2^{2015} + 3^{2015} + \dots + 2014^{2015} + 2015^{2015}$. Tìm chữ số tận cùng của $B$.
2. a) Tìm hai chữ số tận cùng của hiệu $2^{9^{2016} } - 2^{9^{1945} }$.
   b) Tìm hai chữ số tận cùng của phần nguyên số $(\sqrt{29} + \sqrt{21})^{150}$.
   c) Tìm hai chữ số tận cùng của tổng $2008^{2009} + 2009^{2008}$.
3. Tích $A = 1\cdot 2\cdot 3\cdot 4\cdots 800$ có tận cùng là bao nhiêu chữ số $0$?
4. Tìm bốn số nguyên $a, b, c, d$ phân biệt trong tập hợp $\{ 10; 21; 37; 51 \}$ sao cho $ab + bc - ad = 637$.
5. Tìm số tự nhiên $A$ biết rằng $3$ mệnh đề sau có $2$ mệnh đề đúng, $1$ mệnh đề sai: (1) $A + 51$ là số chính phương; (2) Chữ số tận cùng về bên phải số $A$ là chữ số $1$; (3) $A - 38$ là số chính phương.
6. a) Tìm số tự nhiên có dạng $\overline{****3}$ và là lập phương của một số tự nhiên.
   b) Tìm các số tự nhiên có dạng $\overline{abba}$ thỏa mãn $\overline{abba} = (\overline{ab})^2 + (\overline{ba})^2 + a - b$.
7. Có tồn tại hay không hai số tự nhiên $a, b$ thỏa mãn $(3a + 2b)(7a + 3b) - 4 = \overline{22*12*2011}$ hay không?
8. Chứng minh rằng số $a = 27\cdot 7^n + 2021$ không thể là tích của $m$ số tự nhiên liên tiếp ($m \in \mathbb{N},\ m \ge 2$) với mọi số tự nhiên $n$ chia hết cho $4$.
9. Chứng minh rằng số các chữ số viết trong hệ thập phân của hai số $2002^{2001}$ và $2002^{2001} + 2^{2001}$ là bằng nhau.
