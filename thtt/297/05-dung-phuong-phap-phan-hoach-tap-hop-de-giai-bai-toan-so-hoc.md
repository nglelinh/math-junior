---
layout: thtt_article
title: "Dùng phương pháp phân hoạch tập hợp để giải bài toán số học"
slug: "05-dung-phuong-phap-phan-hoach-tap-hop-de-giai-bai-toan-so-hoc"
section: "Tìm hiểu sâu thêm toán học sơ cấp"
author: "Vũ Đình Hòa, Nguyễn Trọng Tuấn, Nguyễn Anh Quân"
issue: 297
month: "03"
year: 2002
magazine_pages: "6–7"
pages: "6–7"
lang: vi
permalink: /thtt/297/05-dung-phuong-phap-phan-hoach-tap-hop-de-giai-bai-toan-so-hoc/
---

*LTS. Bài toán số 6 trong cuộc thi Toán quốc tế (IMO) lần thứ 36 năm 1995 là một bài toán khó đòi hỏi tính số các tập con của một tập hợp. Lời giải bài này của bạn Ngô Đắc Tuấn (Huy chương vàng của IMO lần thứ 36) đã được đăng trong THTT số 224 (2/1996). Trong bài báo "Dùng cái ảo để đếm cái thật" THTT số 250 (4/1998) tác giả Đặng Hùng Thắng đã sử dụng số phức để giải **bài toán tổng quát** hơn sau đây:*

**Bài toán 1.** *Cho $p$ là một số nguyên tố lẻ. Tìm số các tập con $A$ của tập hợp $X = \{1, 2, \dots, n\}$ có tính chất sau:*
- *i) $A$ chứa đúng $p$ phần tử*
- *ii) Tổng tất cả các phần tử của $A$ chia hết cho $p$.*

*Bài toán số 6 của IMO lần thứ 36 là trường hợp riêng khi $n = 2p$.*

*Tòa soạn đã nhận được thư của các bạn: Nguyễn Trọng Tuấn (GV trường THPT Hùng Vương, Gia Lai) và Nguyễn Anh Quân (lớp 12 Toán, trường THPT NK Trần Phú, Hải Phòng, HC bạc của IMO lần thứ 42 năm 2001) về lời giải bài toán nêu trên dựa trên sự phân hoạch tập hợp. Ý tưởng này đã được trình bày tóm tắt trong hướng dẫn giải của nước ra đề thi là Ba Lan (đăng ở THTT số 250 tháng 4/1998). Tòa soạn đã nhờ TSKH Vũ Đình Hòa viết bài giới thiệu phương pháp phân hoạch tập hợp, dựa trên ý kiến của các bạn Nguyễn Trọng Tuấn và Nguyễn Anh Quân, với hi vọng các bạn có thể sử dụng phương pháp này để giải nhiều bài toán khác.*

Ta gọi sự phân chia tập hợp $A$ thành các tập hợp con khác rỗng $A_1, A_2, \dots, A_k$ ($k > 1$) của $A$ là một *phân hoạch* của tập hợp $A$ nếu thỏa mãn điều kiện:
1) Hợp các tập con chứa trọn vẹn $A$, nghĩa là $\displaystyle\bigcup_{i=1}^k A_i = A$.
2) Các tập con đôi một rời nhau, nghĩa là $A_i \cap A_j = \varnothing$ với mọi $i \ne j$, $i, j \in \{1, 2, \dots, k\}$.

Để lập một phân hoạch của tập hợp $A$ ta xác định một quan hệ $T$ giữa các phần tử của $A$ có ba tính chất sau và gọi là *quan hệ tương đương*:
1) Tính phản xạ: $xTx$ với mọi $x$ thuộc $A$.
2) Tính đối xứng: nếu $xTy$ thì $yTx$ với mọi $x, y$ thuộc $A$.
3) Tính bắc cầu: nếu $xTy$ và $yTz$ thì $xTz$ với mọi $x, y, z$ thuộc $A$.

Người ta đã chứng minh rằng: Một tập hợp $A$ được *phân hoạch* thành các tập hợp con $A_1, A_2, \dots, A_k$ khi và chỉ khi tồn tại quan hệ tương đương $T$ giữa các phần tử của $A$ thỏa mãn: $xTy \iff x, y$ cùng thuộc một tập con $A_i$ nào đó ($1 \le i \le k$).

Ta sẽ vận dụng phương pháp phân hoạch tập hợp để giải các bài toán liên quan đến bài toán số 6 trong kì thi IMO lần thứ 36.

Với mỗi tập hợp số hữu hạn $A$ kí hiệu $|A|$ là số các phần tử của tập hợp $A$ và $S(A)$ là tổng các phần tử của tập hợp $A$.

**Bài toán 2.** *Cho $p$ là một số nguyên tố lẻ và số nguyên dương $t < p$. Tìm số các tập con $D$ của tập $Y = \{1, 2, \dots, p\}$ có tính chất sau:*
- *i) $D$ chứa đúng $t$ phần tử*
- *ii) $S(D) \equiv r \pmod{p}$ với $r$ là hằng số, $0 \le r < p$.*

**Lời giải bài 2.** Gọi $\mathscr{H}$ là tập hợp các tập con $D$ của $Y$ mà $|D| = t < p$. Với mỗi tập $D = \{d_1, d_2, \dots, d_t\}$ lập ánh xạ $\varphi_m : D \to D_m$ với $\varphi_m(d_i) = d_{m_i}$ như sau: $\varphi_m(d_i) \equiv d_i + m \pmod{p}$ với $m$ là hằng số và $1 \le \varphi_m(d_i) \le p$ *(hoặc lấy thặng dư $0 \le \varphi_m(d_i) \le p - 1$ tương ứng với $p \equiv 0 \pmod{p}$)*. Lúc đó $D_m = \{d_{m_1}, \dots, d_{m_t}\}$. Ta thấy $d_i \ne d_j \iff d_{m_i} \ne d_{m_j}$ với $i \ne j$ nên $\varphi_m$ là song ánh và $D_m$ gồm $t$ phần tử phân biệt.

Dễ thấy quan hệ $D \;\varphi_m\; D_m$ giữa các tập gồm $t$ phần tử trong $\mathscr{H}$ là quan hệ tương đương và $\mathscr{H}$ được phân hoạch thành các lớp rời nhau, mỗi lớp gồm $p$ tập (do $m = 0, 1, \dots, p - 1$) và mỗi tập có đúng $t$ phần tử.

Vì vậy số các lớp của $\mathscr{H}$ là $\dfrac{C_p^t}{p}$.

Tính tổng $S(D_m) \equiv S(D) + mt \pmod{p}$, ta thấy $mt$ không chia hết cho số nguyên tố $p$ (với $1 \le m \le p - 1$) nên $S(D_m)$ và $S(D)$ có số dư khác nhau khi chia cho $p$, mà mỗi lớp có đúng $p$ tập ($m = 0, 1, \dots, p - 1$) nên trong mỗi lớp phải tồn tại đúng một tập có số dư bằng $r$ khi chia cho $p$.

Với mỗi $r$ mà $0 \le r \le p - 1$, gọi $s_r$ là số các tập $D$ của $\mathscr{H}$ mà $S(D) \equiv r \pmod{p}$ ta kết luận được
$$s_0 = s_1 = \dots = s_{p-1} = \frac{C_p^t}{p}.$$

**Lời giải bài toán 1.** Giả sử $n = kp + r$ với $0 \le r < p$. Xét các tập con của $X = \{1, 2, \dots, n\}$ như sau:
$$B_1 = \{1, 2, \dots, p\}; \quad B_2 = \{p + 1, p + 2, \dots, 2p\}; \quad \dots; \quad B_k = \{(k - 1)p + 1, (k - 1)p + 2, \dots, kp\};$$
$$C_1 = X = \{1, 2, \dots, kp + r\}; \quad C_2 = \{p + 1, p + 2, \dots, kp + r\}; \quad \dots; \quad C_k = \{(k - 1)p + 1, (k - 1)p + 2, \dots, kp + r\};$$
$C_{k+1} = \{kp + 1, \dots, kp + r\}$ (nếu $r = 0$ thì $C_{k+1} = \varnothing$).

Trong tập $\mathscr{E}$ các tập con $A$ có đúng $p$ phần tử của tập $X$ ta xác định một quan hệ $T$ như sau: $A T A'$ nếu thỏa mãn $2$ điều kiện:
1) Nếu $A \cup A' \subseteq C_i$ với chỉ số $i$ lớn nhất ($1 \le i \le k$) thì $A \cap C_{i+1} = A' \cap C_{i+1}$.
2) Tồn tại ánh xạ $f : A \cap B_i \to A' \cap B_i$ ($i$ lớn nhất như trên) thỏa mãn: với mọi $x \in A \cap B_i$ thì $f(x) \equiv x + m \pmod{p}$, trong đó $m$ là hằng số, $0 \le m \le p - 1$; $(i - 1)p + 1 \le f(x) \le ip$.

Dễ dàng chứng minh được quan hệ $T$ là quan hệ tương đương trong tập $\mathscr{E}$ và $\mathscr{E}$ được phân hoạch thành lớp các tập con có đúng $p$ phần tử. Trong phân hoạch này có $k$ lớp gồm đúng $1$ tập con là $\{B_1\}, \{B_2\}, \dots, \{B_k\}$. Xét lớp có ít nhất hai tập hợp là $A$ và $A'$ với chỉ số $i$ lớn nhất nào đó, mà $A \cup A' \subseteq C_i$, lúc đó $A \cap C_{i+1} = E = A' \cap C_{i+1}$ và $A \cap B_i = D$, $A' \cap B_i = D'$. Lúc đó $A = D \cup E$; $A' = D' \cup E$ với $D$ và $E$ rời nhau, $D'$ và $E$ rời nhau. Giả sử $|D| = |D'| = t = p - |E|$. Lúc đó xét quan hệ $T$ hạn chế trong các tập $D$ gồm đúng $t$ phần tử trong tập $\mathscr{H}$ các tập con $D$, ta áp dụng được kết quả bài toán 2:
- Mỗi lớp các tập $D$ của $\mathscr{H}$ chứa đúng $p$ tập hợp, suy ra mỗi lớp các tập $A$ của $\mathscr{E}$ cũng chứa đúng $p$ tập hợp, do đó số các lớp như thế của $\mathscr{E}$ là $\dfrac{C_n^p - k}{p}$ (do có $k$ lớp $\{B_i\}$).
- Nếu $S(E) \equiv p - r \pmod{p}$ và $S(D) \equiv r \pmod{p}$ thì $S(A) \equiv S(D) + S(E) \equiv 0 \pmod{p}$, nghĩa là trong mỗi lớp của tập $A$ có đúng một tập hợp có tổng các phần tử chia hết cho $p$.

Tóm lại, số các tập con có đúng $p$ phần tử và có tổng các phần tử chia hết cho $p$ bằng
$$k + \frac{C_n^p - k}{p}, \quad \text{trong đó } k = \left[\frac{n}{p}\right].$$
