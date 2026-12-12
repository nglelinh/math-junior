---
layout: thtt_article
title: "Số nguyên tố gồm toàn chữ số 1 và số nguyên tố tuyệt đối"
slug: "08-so-nguyen-to-gom-toan-chu-so-1-va-so-nguyen-to-tuyet-doi"
section: "Lịch sử toán học"
author: "Nguyễn Văn Nho (NXBGD Việt Nam)"
issue: 386
month: "08"
year: 2009
magazine_pages: "14–15"
pages: "14–15"
lang: vi
permalink: /thtt/386/08-so-nguyen-to-gom-toan-chu-so-1-va-so-nguyen-to-tuyet-doi/
---

## 1. Số nguyên tố REPUNIT (gồm toàn chữ số 1)

Vào năm 1964, *A. H. Beiler* là người đầu tiên đề cập đến các số nguyên tố loại này, ông gọi nó là **số nguyên tố repunit**. *Repunit* là sự lắp ghép giữa hai từ: *repeated* (lặp lại) và *unit* (đơn vị).

Một số chỉ gồm toàn những số $1$ (repunit) được kí hiệu là $R_m$, với $m$ là số tất cả các chữ số $1$ có mặt (và chỉ có số $1$ mà thôi). Thí dụ,

$$R_1 = 1,\quad R_2 = 11,\quad R_3 = 111,\quad R_n = \frac{10^n - 1}{9}.$$

**Chú ý.** Các bạn có thể tự chứng minh được hai mệnh đề sau:
a) $R_n$ chia hết cho $R_m$ khi và chỉ khi $n$ chia hết cho $m$.
b) Nếu $R_n$ là số nguyên tố thì $n$ cũng là số nguyên tố.

Điều đảo lại ở b) không đúng, thí dụ $R_3 = 111 = 3 \cdot 37$, $R_5 = 11111 = 41 \cdot 271$. Tuy nhiên, $R_2, R_{19}, R_{23}, R_{317}$ là các số nguyên tố. Người ta vẫn chưa chứng minh được các số nguyên tố loại này là hữu hạn hay vô hạn.

Ngày nay, người ta vẫn đang kiểm tra xem với $m$ bằng bao nhiêu thì $R_m$ là số nguyên tố. Những kết quả gần đây nhất có thể kể đến như sau:
- **Năm 1999 (*Dubner*):** $R_{49081} = \dfrac{10^{49081} - 1}{9}$ là số nguyên tố.
- **Tháng 10 năm 2000 (*Lew Baxter*):** $R_{86453} = \dfrac{10^{86453} - 1}{9}$ là số nguyên tố.
- **Tháng 3 năm 2007 (*Harvey Dubner*):** $R_{109297} = \dfrac{10^{109297} - 1}{9}$ là số nguyên tố.

Đến nay, sự khám phá những số nguyên tố loại này không nhiều lắm. Hi vọng các bạn có thể viết được những chương trình máy tính để kiểm tra được số nguyên tố repunit khổng lồ hơn con số mà Harvey Dubner đã tiến hành vào tháng 3 năm 2007.

## 2. Số nguyên tố tuyệt đối

*Một số nguyên tố vẫn còn là số nguyên tố sau một hoán vị tùy ý của các chữ số được gọi là **số nguyên tố tuyệt đối** (absolute prime).*

Các số nguyên tố gồm toàn đơn vị nói trên là trường hợp đặc biệt của các số nguyên tố tuyệt đối.

Cách đây khoảng 56 năm (1951), *H.-E. Richert* [1] đã giới thiệu loại số nguyên tố này và nó mang tên *số nguyên tố hoán vị* (permutable prime). Tuy nhiên, sau này người ta thường dùng thuật ngữ *số nguyên tố tuyệt đối* theo đề xuất của *T. N. Bhargava* và *P. H. Doyle* [2], *A. W. Johnson* [3].

Từ bảng các số nguyên tố bé hơn $10^3$, ta tìm được $21$ số nguyên tố tuyệt đối ngoài số $11$:

$$2, 3, 5, 7, 13, 17, 31, 37, 71, 73, 79, 97, 113, 131, 199, 311, 337, 373, 733, 919, 991.$$

Đến nay, người ta đã thiết lập và chứng minh được nhiều kết quả chung quanh số nguyên tố tuyệt đối. Dưới đây là ba mệnh đề đơn giản nhất có tác dụng thu hẹp phạm vi tìm kiếm các số nguyên tố tuyệt đối:

**Mệnh đề 1.** *Biểu diễn thập phân của một số nguyên tố tuyệt đối lớn hơn $5$ chỉ có thể chứa các chữ số $1, 3, 7, 9$.*

*Chứng minh.* Nếu một trong các chữ số $0, 2, 4, 5, 6, 8$ xuất hiện trong biểu diễn của một số nguyên tố tuyệt đối, thực hiện hoán vị chuyển chữ số đó về cuối thì sẽ được số chia hết cho $2$ hoặc $5$.

**Mệnh đề 2.** *Một số nguyên tố tuyệt đối không thể đồng thời chứa các chữ số $1, 3, 7, 9$.*

*Chứng minh.* Gọi $N$ là số đồng thời chứa các chữ số $1, 3, 7, 9$. Ta hoán vị để có số $N_0 = \overline{c_1\dots c_{n-4}7931} = L \cdot 10^4 + 7931$.

Ta có các số $K_0 = 7931$, $K_1 = 1793$, $K_2 = 9137$, $K_3 = 7913$, $K_4 = 7193$, $K_5 = 1937$, $K_6 = 7139$ có số dư khác nhau đôi một (đủ $0, 1, 2, 3, 4, 5, 6$) khi chia cho $7$. Do đó, các số $N_i = L \cdot 10^4 + K_i$ với $i = 0, 1, 2, 3, 4, 5, 6$ cũng có đủ $7$ số dư khác nhau khi chia cho $7$. Vì vậy một trong các số đó phải chia hết cho $7$. Suy ra điều phải chứng minh.

**Mệnh đề 3.** *Trong biểu diễn thập phân, không tồn tại số nguyên tố tuyệt đối nào có chứa ba chữ số $a$ và chứa hai chữ số $b$, với $a \neq b$.*

*Chứng minh.* Giả sử số nguyên $N$ chứa các chữ số $a, a, a, b, b$ ($a \neq b$). Hoán vị các chữ số của $N$, ta thu được các số nguyên

$$N_{i,j} = \overline{c_1\dots c_{n-5}aaaaa} + (b - a)(10^i + 10^j), \qquad \text{với } 4 \ge i > j \ge 0.$$

Do các số nguyên $10^4 + 10^1$, $10^3 + 10^2$, $10^3 + 10^1$, $10^2 + 10^0$, $10^1 + 10^0$, $10^4 + 10^0$, $10^4 + 10^2$ có số dư tương ứng khi chia cho $7$ là $0, 1, 2, 3, 4, 5, 6$ nên bảy số $(b - a)(10^i + 10^j)$ cũng lập thành hệ thặng dư đầy đủ modulo $7$. Suy ra trong các số $N_{i,j}$ phải có một số là bội của $7$. Điều này mâu thuẫn với tính nguyên tố.

### Tài liệu tham khảo

1. H.-E. Richert, *On permutable primtall*, Norsk Matematiske Tiddskrift, 1951, vol. 33, pp. 50–54.
2. T. N. Bhargava and P. H. Doyle, *On the existence of absolute primes*, Mathematics Magazine, 1974, vol. 47, p. 233.
3. A. W. Johnson, *Absolute primes*, Mathematics Magazine, 1977, vol. 50, pp. 100–103.
