---
layout: thtt_article
title: "Khai thác định lí Euler và đồng dư thức"
slug: "05-khai-thac-dinh-li-euler-va-dong-du-thuc"
section: "Tìm hiểu sâu thêm Toán học sơ cấp"
author: "Lê Xu (Hà Nội)"
issue: 388
month: "10"
year: 2009
magazine_pages: "9–11"
pages: "9–11"
lang: vi
permalink: /thtt/388/05-khai-thac-dinh-li-euler-va-dong-du-thuc/
---

Trước hết, xin nhắc lại vài kiến thức quen thuộc.

- **Hàm số Euler $\varphi(m)$** với số nguyên dương $m$ là số các số tự nhiên nhỏ hơn $m$ và nguyên tố với $m$.
- **Định lí Euler.** Cho $m$ là số nguyên dương và $(a, m) = 1$ thì $a^{\varphi(m)} \equiv 1 \pmod{m}$.

Bây giờ ta xét $m = a \cdot b$ trong đó $(a, b) = 1$, thì có kết quả sau:

**■ Định lí 1.** *Với $(a, b) = 1$ thì*

$$a^{\varphi(b)} + b^{\varphi(a)} \equiv 1 \pmod{ab}. \qquad (1)$$

*Chứng minh.* Theo Định lí Euler thì $a^{\varphi(b)} \equiv 1 \pmod{b}$ mà $b^{\varphi(a)} \equiv 0 \pmod{b}$ nên $a^{\varphi(b)} + b^{\varphi(a)} \equiv 1 \pmod{b}$. Tương tự có $a^{\varphi(b)} + b^{\varphi(a)} \equiv 1 \pmod{a}$. Do đó theo tính chất của đồng dư thức thì $a^{\varphi(b)} + b^{\varphi(a)} \equiv 1 \pmod{ab}$. $\square$

Bài viết này trình bày một vài sự mở rộng của Định lí 1 theo hai hướng: xét môđun là tích của các số nguyên tố cùng nhau từng đôi một và xét lũy thừa bậc cao của các số hạng trong đồng dư thức.

**■ Định lí 2.** *Giả sử có $k$ ($k \ge 2$) số nguyên dương $m_1, m_2, \dots, m_k$ và chúng nguyên tố với nhau từng đôi một. Đặt $M = m_1 m_2 \dots m_k = m_i t_i$ với $i = 1, 2, \dots, k$, ta có*

$$t_1^{\varphi(m_1)} + t_2^{\varphi(m_2)} + \dots + t_k^{\varphi(m_k)} \equiv 1 \pmod{M}. \qquad (2)$$

*Chứng minh.* Từ giả thiết có $(m_i, t_i) = 1$ với mỗi $i = 1, 2, \dots, k$ nên theo Định lí Euler thì $t_i^{\varphi(m_i)} \equiv 1 \pmod{m_i}$. $(2a)$ Mặt khác với $i, j \in \{1, 2, \dots, k\}$ và $j \neq i$ thì $t_j$ chia hết cho $m_i$ nên $t_j^{\varphi(m_j)} \equiv 0 \pmod{m_i}$. $(2b)$ Đặt $S = t_1^{\varphi(m_1)} + t_2^{\varphi(m_2)} + \dots + t_k^{\varphi(m_k)}$. Từ $(2a)$ và $(2b)$ có $S \equiv t_i^{\varphi(m_i)} \equiv 1 \pmod{m_i} \iff S - 1 \equiv 0 \pmod{m_i}$ với mỗi $i = 1, 2, \dots, k$. Vì $m_1, m_2, \dots, m_k$ nguyên tố với nhau từng đôi một nên $S - 1 \equiv 0 \pmod{M} \iff S \equiv 1 \pmod{M}$, tức là có $(2)$. $\square$

**■ Định lí 3.** *Với $(a, b) = 1$ và $n, v$ là hai số nguyên dương nào đó thì*

$$a^{n\varphi(b)} + b^{v\varphi(a)} \equiv 1 \pmod{ab}. \qquad (3)$$

*Chứng minh.* Đặt $x = a^{\varphi(b)}$. Theo Định lí Euler có $x \equiv 1 \pmod{b} \iff x - 1 \equiv 0 \pmod{b}$, đồng thời $x = a^{\varphi(b)} \equiv 0 \pmod{a}$. Từ đó có $x(x - 1) \equiv 0 \pmod{a}$ và $x(x - 1) \equiv 0 \pmod{b}$ nên $x(x - 1) \equiv 0 \pmod{ab}$, hay $x^2 \equiv x \pmod{ab}$. Lập luận tương tự có $x^n \equiv x \pmod{ab}$ hay $a^{n\varphi(b)} \equiv a^{\varphi(b)} \pmod{ab}$. Tương tự có $b^{v\varphi(a)} \equiv b^{\varphi(a)} \pmod{ab}$, do đó theo $(1)$ có $a^{n\varphi(b)} + b^{v\varphi(a)} \equiv a^{\varphi(b)} + b^{\varphi(a)} \equiv 1 \pmod{ab}$. $\square$

*Hệ quả.* Với $(a, b) = 1$ thì $a^{n\varphi(b)} + b^{n\varphi(a)} \equiv 1 \pmod{ab}$.

Với kí hiệu như ở Định lí 2 ta có $t_i t_j \equiv 0 \pmod{M}$ với $i \neq j$. Từ đó khi nâng hai vế của hệ thức $(2)$ lên lũy thừa bậc $n$ ta có:

**■ Định lí 4.** *Với các giả thiết như ở Định lí 2 ta có*

$$t_1^{n\varphi(m_1)} + t_2^{n\varphi(m_2)} + \dots + t_k^{n\varphi(m_k)} \equiv 1 \pmod{M}. \qquad (4)$$

Với các kí hiệu như trên đặt $a = m_i$ và $b = t_i$ thì theo hệ thức $(1)$ có

$$m_i^{\varphi(t_i)} + t_i^{\varphi(m_i)} \equiv 1 \pmod{M}. \qquad (5)$$

Cộng theo từng vế của $k$ đồng dư thức dạng $(5)$ và sử dụng hệ thức $(2)$ ta được:

**■ Định lí 5.** *Với các giả thiết như ở Định lí 2 ta có*

$$m_1^{\varphi(t_1)} + m_2^{\varphi(t_2)} + \dots + m_k^{\varphi(t_k)} \equiv k - 1 \pmod{M}.$$

Khi nhân hai vế của $(5)$ với $m_i$ ta được $m_i^{1 + \varphi(t_i)} + m_i t_i^{\varphi(m_i)} \equiv m_i \pmod{M}$. Do $m_i t_i^{\varphi(m_i)} = M \cdot t_i^{\varphi(m_i)-1} \equiv 0 \pmod{M}$ nên $m_i^{1 + \varphi(t_i)} \equiv m_i \pmod{M}$. $(6)$ Cộng theo từng vế $k$ đồng dư thức dạng $(6)$ ta được:

**■ Định lí 6.** *Với các giả thiết như ở Định lí 2 ta có*

$$m_1^{1 + \varphi(t_1)} + m_2^{1 + \varphi(t_2)} + \dots + m_k^{1 + \varphi(t_k)} \equiv m_1 + m_2 + \dots + m_k \pmod{M}.$$

Tương tự, khi nhân hai vế của $(5)$ với $t_i$ ta được $t_i^{1 + \varphi(m_i)} \equiv t_i \pmod{M}$. $(7)$ Cộng theo từng vế ta thu được:

**■ Định lí 7.** *Với các giả thiết như ở Định lí 2 ta có*

$$t_1^{1 + \varphi(m_1)} + t_2^{1 + \varphi(m_2)} + \dots + t_k^{1 + \varphi(m_k)} \equiv t_1 + t_2 + \dots + t_k \pmod{M}.$$

Chú ý rằng $t_i t_j \equiv 0 \pmod{M}$ ($i \neq j$) nên khi nâng lên lũy thừa bậc $n$ của tổng $t_1 + t_2 + \dots + t_k$ ta được:

**■ Định lí 8.** *Với các giả thiết như ở Định lí 2 ta có*

$$t_1^n + t_2^n + \dots + t_k^n \equiv (t_1 + t_2 + \dots + t_k)^n \pmod{M}. \qquad (8)$$

### Ứng dụng giải phương trình đồng dư

### ★ Thí dụ 1

*Tìm ít nhất bốn nghiệm của phương trình đồng dư $x^3 + y^7 \equiv 1 \pmod{30}$.* $(9)$

**Lời giải.** Do $30 = 5 \times 6$ và $(5, 6) = 1$ nên theo $(1)$ có $5^{\varphi(6)} + 6^{\varphi(5)} \equiv 1 \pmod{30}$. Vì $\varphi(6) = 2$ và $\varphi(5) = 4$; $6^2 \equiv 6 \pmod{30}$ nên có $5^2 + 6^4 \equiv 25 + 6 \equiv 1 \pmod{30}$. Ta thấy $25^3 \equiv 25 \pmod{30}$ và $6^7 \equiv 6 \pmod{30}$ nên theo $(3)$ có $25^3 + 6^7 \equiv 25 + 6 \equiv 1 \pmod{30}$. Tương tự có $6^3 + 25^7 \equiv 1 \pmod{30}$.

Nếu phân tích $30 = 3 \times 10$ với $(3, 10) = 1$ thì theo $(1)$ có $3^4 + 10^2 \equiv 1 \pmod{30}$. Vì $3^4 = 81 \equiv 21 \pmod{30}$ và $10^2 \equiv 10 \pmod{30}$ nên theo $(3)$ có $21^3 + 10^7 \equiv 1 \pmod{30}$ và $10^3 + 21^7 \equiv 1 \pmod{30}$.

Suy ra phương trình $(9)$ có ít nhất bốn nghiệm $(x; y)$ là $(25; 6), (6; 25), (21; 10), (10; 21)$. $\square$

### ★ Thí dụ 2

*Chứng minh rằng phương trình đồng dư sau có nghiệm $(x; y; z; t)$ khác $(0; 0; 0; 0)$:*

$$x^3 + y^3 + z^3 \equiv t^3 \pmod{210}. \qquad (10)$$

**Lời giải.** Do $210 = 5 \times 6 \times 7$ và $(5, 6) = (5, 7) = (6, 7) = 1$ nên ta đặt $m_1 = 5, t_1 = 42, m_2 = 6, t_2 = 35, m_3 = 7, t_3 = 30$. Theo $(8)$ có

$$42^3 + 35^3 + 30^3 \equiv (42 + 35 + 30)^3 \equiv 107^3 \pmod{210}.$$

Vậy phương trình $(10)$ có nghiệm $(x; y; z; t)$ là $(42; 35; 30; 107)$. Nếu phân tích $210 = 3 \times 7 \times 10$ thì tương tự ta thấy phương trình $(10)$ có nghiệm $(70; 30; 21; 121)$. Chú ý rằng nếu hoán vị các giá trị của $x, y, z$ lại có các nghiệm của phương trình $(10)$. $\square$

### Bài tập

1. Tìm ít nhất một nghiệm của mỗi phương trình đồng dư sau:
   a) $x^{17} + y^{19} \equiv 1 \pmod{35}$;
   b) $x^{11} + y^{13} \equiv 1 \pmod{45}$.
2. Chứng tỏ rằng mỗi phương trình sau có nghiệm nguyên dương:
   a) $3^x + 5^y + 7^z \equiv 2 \pmod{105}$;
   b) $2^x + 3^y + 5^z + 7^t \equiv 3 \pmod{210}$.
