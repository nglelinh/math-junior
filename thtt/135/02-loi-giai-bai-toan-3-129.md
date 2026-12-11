---
layout: thtt_article
title: "Lời giải bài toán 3/129"
slug: "02-loi-giai-bai-toan-3-129"
section: "Giải bài kỳ trước"
author: "Tạ Văn Tự"
issue: 135
month: "1–2"
year: 1984
magazine_pages: "3–4"
lang: vi
permalink: /thtt/135/02-loi-giai-bai-toan-3-129/
---

Tòa soạn nhận được rất ít lời giải bài toán 3/129. Trong số những lời giải đúng, người giải lại dùng những kiến thức rất ít gặp đối với học sinh trung học, hoặc trình bày quá vắn tắt. Để có một lời giải dễ hiểu, phù hợp với phần lớn học sinh trung học và với các độc giả trẻ tuổi, yêu toán, thì phải trình bày tương đối dài. Vì vậy chúng tôi trình bày riêng lời giải bài toán này thành bài viết này.

**Bài 3/129.** *Chứng minh rằng tồn tại vô số số nguyên tố $p$ có tính chất sau: không tồn tại $p - 1$ số tự nhiên liên tiếp sao cho có thể chia chúng thành hai nhóm để tích các số trong mỗi nhóm bằng nhau.*

---

**Bổ đề 1.** Tồn tại vô số số nguyên tố có dạng $4k + 3$.

*Chứng minh.* Giả sử chỉ có hữu hạn số nguyên tố dạng $4k + 3$ là $3, 7, 11, \dots, p_n$. Xét số tự nhiên

$$N = 4(7 \cdot 11 \cdot 19 \cdots p_n) + 3.$$

Dễ dàng thấy rằng số $N$ lớn hơn mọi số nguyên tố $3, 7, 11, \dots, p_n$, mà $N$ có dạng $4k + 3$ nên $N$ là hợp số. Do số $N$ không chia hết cho bất kỳ số nào trong các số $7, 11, 19, \dots, p_n$ (và cũng không chia hết cho $3$ nếu bỏ thừa số $3$ hoặc cộng $3$ vào tích các số còn lại), nên các thừa số nguyên tố của $N$ đều có dạng $4k + 1$. Nhưng do

$$(4k_1 + 1)(4k_2 + 1) = 4(4k_1 k_2 + k_1 + k_2) + 1 = 4k_3 + 1,$$

nên suy ra $N$ có dạng $4k + 1$, mâu thuẫn với dạng $4k + 3$ của $N$. Vậy phải có vô số số nguyên tố dạng $4k + 3$.

**Bổ đề 2.** Với $p$ là một số nguyên tố có dạng $4k + 3$, không có số nguyên $x$ nào để $(x^2 + 1)$ chia hết cho $p$.

*Chứng minh.* Giả sử có số nguyên $x_0$ để $(x_0^2 + 1)$ chia hết cho $p$, tức là $x_0^2 \equiv -1 \pmod{p}$. Từ đó có

$$x_0^{p-1} \equiv (-1)^{\frac{p-1}{2}} \pmod{p}, \quad \text{hay} \quad x_0^{p-1} - 1 \equiv (-1)^{\frac{p-1}{2}} - 1 \pmod{p}.$$

Nhưng theo định lý Fecma nhỏ thì $x_0^{p-1} - 1 \equiv 0 \pmod{p}$, nên ta có $(-1)^{\frac{p-1}{2}} - 1 \equiv 0 \pmod{p}$. Với chú ý $p$ là số nguyên tố dạng $4k + 3$, ta có $-2 \equiv 0 \pmod{p}$, vô lý! Bổ đề 2 được chứng minh.

**Bổ đề 3.** $(p - 1)! + 1$ chia hết cho $p$, khi $p$ là số nguyên tố.

*Chứng minh.* Với $a$ là số bất kỳ trong các số $2, 3, \dots, p - 2$, ta xét dãy số $a, 2a, 3a, \dots, (p - 1)a$. Do $ja - ia = (j - i)a$ không chia hết cho $p$, với $i \ne j$ và $i, j = 1, 2, \dots, p - 1$, nên các số trong dãy này khi chia cho $p$ cho những số dư khác nhau và dĩ nhiên cũng không có số nào trong dãy chia hết cho $p$. Vậy các số dư của dãy khi chia cho $p$ gồm $\{1, 2, \dots, p - 1\}$ $(1)$.

Xét $b$ là một số bất kỳ trong các số $1, 2, \dots, p - 1$ sao cho $ab \equiv 1 \pmod{p}$.

Nếu $b = 1$ hoặc $b = p - 1$, thì dễ thấy $ab \not\equiv 1 \pmod{p}$. Vậy $b \ne 1$ và $b \ne p - 1$.

Nếu $b = a$ thì

$$b^2 = ab \equiv 1 \pmod{p} \iff b^2 - 1 \equiv 0 \pmod{p} \iff (b - 1)(b + 1) \equiv 0 \pmod{p} \implies b = 1 \text{ hoặc } b = p - 1,$$

vô lý vì $b = a,\ a \in \{2, 3, \dots, p - 2\}$. Vậy $b \ne a$.

Như vậy để $ab \equiv 1 \pmod{p}$ thì $a, b \in \{2, 3, \dots, p - 2\}$ và $a \ne b$. Kết hợp với $(1)$, ta có: với một số bất kỳ $a \in \{2, 3, \dots, p - 2\}$ thì sẽ có một và chỉ một số $b \in \{2, 3, \dots, p - 2\}$ và $b \ne a$ để $ab \equiv 1 \pmod{p}$. Vậy tích $2 \cdot 3 \cdots (p - 2)$ gồm $(p - 3)/2$ cặp tích đồng dư $1$ theo môđun $p$. Suy ra $2 \cdot 3 \cdots (p - 2) \equiv 1 \pmod{p}$. Vậy

$$(p - 1)! = 1 \cdot (p - 1) \cdot \bigl(2 \cdot 3 \cdots (p - 2)\bigr) \equiv -1 \pmod{p},$$

tức là $(p - 1)! + 1$ chia hết cho $p$.

---

**Giải bài toán 3/129.** Ta sẽ chứng minh rằng: bất kỳ một số nguyên tố $p$ nào có dạng $4k + 3$ đều thỏa mãn điều kiện bài toán.

Thực vậy, giả sử ngược lại là có số nguyên tố $p$ dạng $4k + 3$ mà tồn tại $p - 1$ số tự nhiên liên tiếp sao cho có thể chia chúng thành hai nhóm để tích các số trong mỗi nhóm bằng nhau. Dễ thấy khi chia $p - 1$ số tự nhiên liên tiếp cho số nguyên tố $p$ ta được các số dư khác nhau. Từ đó nếu có một số nào đó trong $p - 1$ số tự nhiên liên tiếp tồn tại trên chia hết cho $p$ thì trong $p - 1$ số tự nhiên này không còn số nào khác chia hết cho $p$. Khi đó không thể chia $p - 1$ số tự nhiên đó thành hai nhóm để tích các số trong mỗi nhóm bằng nhau. Vậy tập hợp các số dư khi chia $p - 1$ số đó cho $p$ là $\{1, 2, \dots, p - 1\}$. Đặt tích các số trong mỗi nhóm là $x$, ta có:

$$x^2 \equiv 1 \cdot 2 \cdot 3 \cdots (p - 1) \pmod{p}.$$

Theo bổ đề 3, ta có $x^2 \equiv -1 \pmod{p}$, hay $x^2 + 1 \equiv 0 \pmod{p}$. Điều này không thể có, do bổ đề 2.

Vậy mọi số nguyên tố dạng $(4k + 3)$ đều thỏa mãn điều kiện bài toán. Tính vô hạn của các số nguyên tố này đã được bổ đề 1 chứng minh.
