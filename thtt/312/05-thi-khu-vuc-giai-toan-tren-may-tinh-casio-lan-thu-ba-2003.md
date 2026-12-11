---
layout: thtt_article
title: "Thi khu vực giải toán trên máy tính Casio lần thứ ba – 2003"
slug: "05-thi-khu-vuc-giai-toan-tren-may-tinh-casio-lan-thu-ba-2003"
section: "Các kì thi toán"
author: "Tạ Duy Phượng (Viện Toán học), Nguyễn Hữu Thảo (Vụ Trung học Phổ thông)"
issue: 312
month: "06"
year: 2003
magazine_pages: "6–7"
pages: "6–7"
lang: vi
permalink: /thtt/312/05-thi-khu-vuc-giai-toan-tren-may-tinh-casio-lan-thu-ba-2003/
---

Ngày 20-2-2003, Bộ Giáo dục và Đào tạo đã tổ chức kỳ thi khu vực *Giải toán trên máy tính Casio lần thứ ba*. 51 tỉnh, thành đã cử đội tuyển dự thi tại 4 địa điểm: Thái Nguyên, Nam Định, Thừa Thiên – Huế và Đồng Nai. Một điểm mới của kỳ thi năm nay là ngoài hai đội tuyển THCS và THPT, mỗi tỉnh còn cử thêm đội tuyển Trung học Bổ túc; đồng thời thế hệ máy mới Casio fx-500 MS và Casio fx-570 MS được đưa vào sử dụng bên cạnh Casio fx-220 và Casio fx-500A. Bài viết này phân tích hai dạng bài trong đề chính thức và dự bị của THCS để các bạn tham khảo.

## Dạng 1. Trợ giúp tích cực của máy tính trong thi học sinh giỏi toán

**Bài 1.** *Tìm các chữ số $a, b, c, d$ để ta có $\overline{a5} \times \overline{bcd} = 7850$.*

**Giải.** Số $\overline{a5}$ là ước của $7850$. Bằng cách thử trên máy khi cho $a = 0, 1, 2, \dots, 8, 9$ ta thấy rằng $a$ chỉ có thể bằng $2$. Khi $a = 2$ thì (tính trên máy) $\overline{bcd} = 7850 : 25 = 314$.  
*Đáp số:* $a = 2;\; b = 3;\; c = 1;\; d = 4$.

**Bài 2.** *Tìm các số có không quá $10$ chữ số mà khi ta đưa chữ số cuối cùng lên vị trí đầu tiên thì số đó tăng lên gấp $5$ lần.*

**Giải.** Giả sử $\overline{a_1a_2\dots a_{n-1}a_n}$ là số cần tìm. Theo bài ra:
$$\overline{a_n a_1 a_2 \dots a_{n-1}} = 5 \times \overline{a_1 a_2 \dots a_{n-1} a_n}.$$
Từ đây ta có:
$$a_n \times 10^{n-1} + \overline{a_1a_2\dots a_{n-1}} = 5\left(\overline{a_1a_2\dots a_{n-1}} \times 10 + a_n\right)$$
$$\iff a_n \times (10^{n-1} - 5) = 49 \times \overline{a_1a_2\dots a_{n-1}},$$
tức là $a_n \times \underbrace{99\dots 9}_{n-2}5 = 49 \times \overline{a_1a_2\dots a_{n-1}}$ với $n - 2 \le 8$. Do $a_n$ là số có một chữ số nên $a_n$ không thể chia hết cho $49 = 7 \times 7$, chứng tỏ $\underbrace{99\dots 9}_{n-2}5$ phải chia hết cho $7$.

Lần lượt lấy các số $95, 995, 9995, 99995, \dots, 999999995$ chia cho $7$ (tính trên máy) ta tìm được duy nhất một số chia hết cho $7$ là $99995 = 7 \times 14285$. Vậy:
$$a_6 \times 99995 = 49 \times \overline{a_1a_2a_3a_4a_5} \iff a_6 \times 14285 = 7 \times \overline{a_1a_2a_3a_4a_5}.$$
Vì (thử trên máy) $14285$ không chia hết cho $7$ nên $a_6 = 7$. Số cần tìm là $142857$ (duy nhất một số).

**Bài 3.** *Hãy tìm năm chữ số cuối cùng của $F_{24} = 2^{2^{24}} + 1$ (số Fermat thứ 24).*

**Giải.** Ta tìm số dư khi chia $F_{24} = 2^{2^{24}} + 1$ cho $100000$. Vì $2^{2^{n+1}} = \left(2^{2^n}\right)^2$, nên nếu $2^{2^n} \equiv a \pmod{100000}$ thì $2^{2^{n+1}} \equiv a^2 \pmod{100000}$. Tính lần lượt trên máy theo modulo $100000$:
- $2^{2^1} \equiv 4$; $2^{2^2} \equiv 16$; $2^{2^3} \equiv 256$; $2^{2^4} \equiv 65536$;
- $2^{2^5} \equiv 67296$; $2^{2^6} \equiv 51616$; $2^{2^7} \equiv 11456$;
- $2^{2^8} \equiv 39936$; $2^{2^9} \equiv 84096$; $2^{2^{10}} \equiv 37216$;
- $2^{2^{11}} \equiv 30656$; $2^{2^{12}} \equiv 90336$; $2^{2^{13}} \equiv 92896$;
- $2^{2^{14}} \equiv 66816$; $2^{2^{15}} \equiv 77856$; $2^{2^{16}} \equiv 56736$;
- $2^{2^{17}} \equiv 73696$; $2^{2^{18}} \equiv 416$; $2^{2^{19}} \equiv 73056$;
- $2^{2^{20}} \equiv 79136$; $2^{2^{21}} \equiv 6496$; $2^{2^{22}} \equiv 98016$;
- $2^{2^{23}} \equiv 36256$; $2^{2^{24}} \equiv 97536$.

Vậy $2^{2^{24}} + 1 \equiv 97537 \pmod{100000}$. Năm chữ số cuối cùng của $F_{24}$ là $97537$.

**Bài 4.** *Giải phương trình $x^2 - 2003[x] + 2002 = 0$, trong đó $[x]$ là phần nguyên của $x$.*

**Giải.** Kí hiệu $[x] = n$. Phương trình đã cho có dạng $x^2 + 2002 = 2003n$. Vì $0 < n \le x < n + 1$ nên ta có:
$$n^2 + 2002 \le x^2 + 2002 < (n + 1)^2 + 2002 \iff n^2 + 2002 \le 2003n < (n + 1)^2 + 2002.$$
Bất phương trình này tương đương với hệ:
$$\begin{cases} n^2 - 2003n + 2002 \le 0 \\ n^2 - 2001n + 2003 > 0 \end{cases} \iff \begin{cases} 1 \le n \le 2002 \\ n < 1{,}0015 \text{ hoặc } n > 1999{,}998. \end{cases}$$
Do $n$ nguyên nên $n \in \{1; 2000; 2001; 2002\}$. Thay vào $x^2 + 2002 = 2003n$ ($x > 0$):
- $n = 1 \implies x = 1$.
- $n = 2000 \implies x = \sqrt{4003998} \approx 2000{,}999250$.
- $n = 2001 \implies x = \sqrt{4006001} \approx 2001{,}499687$.
- $n = 2002 \implies x = \sqrt{4008004} = 2002$.

**Bài 5 (Đề chính thức).** *Cho đa thức $P(x) = x^5 + ax^4 + bx^3 + cx^2 + dx + e$. Biết $P(1) = 3$, $P(2) = 9$, $P(3) = 19$, $P(4) = 33$, $P(5) = 51$. Tính $P(6), P(7), P(8), P(9), P(10)$ và $P(11)$.*

**Giải.** Đặt $Q(x) = 2x^2 + 1$. Khi ấy $Q(n) = 2n^2 + 1 = P(n)$ với $n = 1, 2, 3, 4, 5$. Chứng tỏ đa thức bậc năm $R(x) = P(x) - Q(x)$ có năm nghiệm $1, 2, 3, 4, 5$. Vậy:
$$P(x) = (x - 1)(x - 2)(x - 3)(x - 4)(x - 5) + 2x^2 + 1.$$
Từ đây (tính trên máy): $P(6) = 193$; $P(7) = 819$; $P(8) = 2649$; $P(9) = 6883$; $P(10) = 15321$; $P(11) = 30483$.

## Bài tập tự giải

**Bài 6.** Tìm số hạng nhỏ nhất trong tất cả các số hạng của dãy số $u_n = n + \dfrac{2003}{n^2}$.

**Bài 7.** Cho đa thức $P(x) = \dfrac{1}{630}x^9 - \dfrac{1}{21}x^7 + \dfrac{13}{30}x^5 - \dfrac{82}{63}x^3 + \dfrac{32}{35}x$.
1) Tính giá trị của đa thức khi $x = -4, -3, -2, -1, 0, 1, 2, 3, 4$.
2) Chứng minh rằng đa thức $P(x)$ chỉ nhận giá trị nguyên với mọi $x$ nguyên.

*(Kì sau đăng tiếp)*
