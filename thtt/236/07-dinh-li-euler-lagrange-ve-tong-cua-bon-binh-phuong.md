---
layout: thtt_article
title: "Định lí Euler – Lagrange về tổng của bốn bình phương"
slug: "07-dinh-li-euler-lagrange-ve-tong-cua-bon-binh-phuong"
section: "Số học"
author: "Trần Xuân Đài (TP Hồ Chí Minh)"
issue: 236
month: "02"
year: 1997
magazine_pages: "16"
pages: "16"
lang: vi
permalink: /thtt/236/07-dinh-li-euler-lagrange-ve-tong-cua-bon-binh-phuong/
---

Có thể chứng minh khá dễ dàng rằng: *Mọi số nguyên $n$ đều là tổng của năm lập phương.*

Chỉ cần viết số nguyên $n$ dưới dạng:
$$n = n^3 + (k + 1)^3 + (k - 1)^3 + (-k)^3 + (-k)^3$$
trong đó $k = (n - n^3)/6$ là số nguyên.

Nhà toán học nổi tiếng Euler (Ơle, 1707 – 1783) đã quan tâm đến bài toán sau đây:

*Chứng minh rằng mọi số tự nhiên đều là tổng của bốn bình phương.*

Euler chỉ mới chứng minh được hai bổ đề, giúp cho nhà toán học Pháp Lagrange (Lagơrăng, 1736 – 1813) giải trọn vẹn bài toán đó năm 1770. Ta gọi đây là *định lí về tổng của bốn bình phương*.

Sau đây là các bổ đề và chứng minh định lí của Euler và Lagrange.

### Bổ đề 1
*Nếu hai số $P$ và $Q$ là tổng của bốn bình phương thì tích $PQ$ cũng là tổng của bốn bình phương.*

**Chứng minh.** Thật vậy, giả sử $P = a^2 + b^2 + c^2 + d^2$, $Q = e^2 + f^2 + g^2 + h^2$. Ta lấy:
$$p = ae + bf + cg + dh,$$
$$q = af - be + ch - dg,$$
$$r = ag - bh - ce + df,$$
$$s = ah + bg - cf - de.$$
*(Chú thích: bản in gốc in dấu "$+$" ở $+ dg$ trong biểu thức của $q$; để đồng nhất thức Euler đúng thì $q = af - be + ch - dg$ hoặc đổi dấu cặp tương ứng trong $q, r, s$.)*

Thế thì $PQ = p^2 + q^2 + r^2 + s^2$, đpcm.

Từ bổ đề 1, suy ra rằng để chứng minh định lí đã cho, chỉ cần chứng minh rằng mọi số nguyên tố đều là tổng của bốn bình phương.

### Bổ đề 2
*Với mọi số nguyên tố lẻ $p$, có một số tự nhiên $M$ sao cho $0 < M < p$ và $Mp$ là tổng của bốn bình phương. Hơn nữa, số nhỏ nhất ($m$) trong các số $M$ này là một số lẻ.*

**Chứng minh.** Xét dãy:
$$0^2,\ 1^2,\ 2^2,\ \dots,\ \left(\frac{p - 1}{2}\right)^2 \quad (1).$$

Chia các số của dãy cho $p$, ta có các số dư đôi một khác nhau. Thật vậy, giả sử có $H^2$ và $K^2$ (với $H^2 < K^2$) trong dãy $(1)$ mà $H^2 = hp + r$ và $K^2 = kp + r$. Thế thì $p$ là ước của $K^2 - H^2 = (K - H)(K + H)$, tức $p$ là ước của $K - H$ hoặc của $K + H$. Nhưng $0 < K - H,\ K + H < p$, vô lí.

Tương tự, các số trong dãy:
$$-1 - 0^2,\ -1 - 1^2,\ -1 - 2^2,\ \dots,\ -1 - \left(\frac{p - 1}{2}\right)^2 \quad (2)$$
cho số dư đôi một khác nhau khi chia cho $p$.

Mỗi dãy $(1)$ và $(2)$ chứa $(p + 1)/2$ số, cả hai dãy chứa $p + 1$ số, các số này cho nhiều nhất $p$ số dư khác nhau khi chia cho $p$; vì vậy, phải có một số ($x^2$) trong dãy $(1)$ và một số ($-1 - y^2$) trong dãy $(2)$ cho cùng số dư khi chia cho $p$. Hiệu của hai số này, tức $x^2 + y^2 + 1$, chia hết cho $p$, nghĩa là có số tự nhiên $M$ sao cho:
$$Mp = x^2 + y^2 + 1^2 + 0^2.$$
Mà $0 \le x, y \le (p - 1)/2$, nên $0 < M < p$.

Gọi $m$ là số nhỏ nhất trong các số $M$ nói trên, ta có:
$$mp = a^2 + b^2 + c^2 + d^2.$$

Nếu $m$ chẵn thì trong bốn số $a, b, c, d$ có $0$ số, $2$ số (giả sử là $a$ và $b$) hoặc cả $4$ số là chẵn. Do đó:
$$\frac{mp}{2} = \left(\frac{a + b}{2}\right)^2 + \left(\frac{a - b}{2}\right)^2 + \left(\frac{c + d}{2}\right)^2 + \left(\frac{c - d}{2}\right)^2$$
tức là $mp/2$ là tổng của bốn bình phương. Mà $m/2 < m$, mâu thuẫn với giả thiết $m$ là số nhỏ nhất trong các số $M$.

Vậy $m$ là số lẻ. Bổ đề 2 đã được chứng minh.

### Chứng minh định lí về tổng của bốn bình phương

Vì $2 = 1^2 + 1^2 + 0^2 + 0^2$, nên theo bổ đề 1, chỉ cần chứng minh rằng mọi số nguyên tố lẻ là tổng của bốn bình phương.

Gọi $p$ là số nguyên tố lẻ bất kì và $m$ là số tự nhiên nhỏ nhất giữa $0$ và $p$ sao cho $mp$ là tổng của bốn bình phương. Theo bổ đề 2, $m$ là số lẻ.

Ta chứng minh $m = 1$ bằng phản chứng. Giả sử $m \ge 3$ và $mp = a^2 + b^2 + c^2 + d^2$.

Gọi $u$ là số nguyên gần $a/m$ nhất, tức là $|a/m - u| < 1/2$ (do $m$ lẻ nên không có $a/m = k + 1/2$ với $k$ nguyên). Tương tự, $v, x, y$ là các số nguyên gần nhất với $b/m,\ c/m$ và $d/m$ tương ứng. Như vậy các số:
$$u' = a - mu, \qquad v' = b - mv, \qquad x' = c - mx, \qquad y' = d - my$$
đều ở giữa $-m/2$ và $m/2$.

Ta có:
$$mp = a^2 + b^2 + c^2 + d^2 = m^2(u^2 + v^2 + x^2 + y^2) + 2m(uu' + vv' + xx' + yy') + (u'^2 + v'^2 + x'^2 + y'^2)$$
$$= m^2 Z + 2mT + Z'$$
với:
$$Z = u^2 + v^2 + x^2 + y^2, \qquad Z' = u'^2 + v'^2 + x'^2 + y'^2, \qquad T = uu' + vv' + xx' + yy'.$$

Chú ý rằng $Z' < 4(m/2)^2 = m^2$ và $Z' \ne 0$ (vì nếu $Z' = 0$ thì $m$ là ước của $a, b, c, d$; do đó $m^2$ là ước của $a^2 + b^2 + c^2 + d^2 = mp$, vô lí vì $1 < m < p$ mà $p$ là số nguyên tố).

Đặt $M = Z'/m = p - mZ - 2T$ ($M$ nguyên). Vì $Z' \ne 0$ nên $M \ne 0$ và vì $Z' < m^2$ nên $M < m$.

Ta có:
$$Mp = (M/m)mp = (M/m)(m^2 Z + 2mT + Z') = ZMm + 2MT + MZ'/m = ZZ' + 2MT + M^2 = ZZ' - T^2 + (T + M)^2.$$

Do bổ đề 1, $ZZ' = T^2 + q^2 + r^2 + s^2$ với các số tự nhiên $q, r, s$ nào đó. Vì vậy, $Mp$ là tổng của bốn bình phương:
$$Mp = q^2 + r^2 + s^2 + (T + M)^2.$$

Mà $M < m$, trái với giả thiết $m$ là số nhỏ nhất giữa $0$ và $p$ sao cho $mp$ là tổng của bốn bình phương. Mâu thuẫn này chứng minh định lí.
