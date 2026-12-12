---
layout: thtt_article
title: "Định lí nhỏ Fermat"
slug: "08-dinh-li-nho-fermat"
section: "Từ kho tàng toán học"
author: "Trần Nam Dũng (GV ĐHKHTN TP. Hồ Chí Minh)"
issue: 415
month: "01"
year: 2012
magazine_pages: "13–15"
pages: "13–15"
lang: vi
permalink: /thtt/415/08-dinh-li-nho-fermat/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/415/photos/header-khotang.webp' | relative_url }}" alt="Từ kho tàng toán học">
</figure>

*Trong các định lí của Toán phổ thông, với tôi, có lẽ định lí nhỏ Fermat là định lí có nhiều ứng dụng đa dạng và thú vị nhất. Kể từ ngày làm quen với định lí nhỏ Fermat ở những bài toán chia hết lớp 9, cho đến nay, khi đã trở thành giảng viên được gần 20 năm, tôi vẫn còn tìm thấy ở định lí nhỏ Fermat nhiều điều mới mẻ. Có thể nói nếu định lí lớn Fermat nổi tiếng nhờ vào sự hóc búa của nó thì định lí nhỏ Fermat lại được biết đến nhờ sự đơn giản bề ngoài cùng với nội dung sâu sắc bên trong và những ứng dụng rất đa dạng của nó.*

*Bài viết này sẽ giống như một câu chuyện kể về định lí nhỏ Fermat thông qua những bài toán, những định lí, những cách chứng minh, những ứng dụng của định lí nhỏ Fermat mà trong quá trình học và dạy toán tôi có dịp làm quen và tìm hiểu.*

*Để tiện theo dõi, xin nhắc lại định lí nhỏ Fermat – định lí được Cố vấn Quốc hội Toulouse (Pháp) Pierre Fermat (1601–1665) phát biểu vào năm 1640: **"Nếu $p$ là số nguyên tố và $a$ là số nguyên thì $a^p - a$ chia hết cho $p$."***

---

## Những trường hợp riêng

Ở cấp THCS ta sẽ gặp bài toán sau đây.

**Bài toán 1.** *Chứng minh rằng nếu $a$ là số nguyên thì $a^3 - a$ chia hết cho $3$.*

Phép chứng minh khá đơn giản: Cách 1 là xét ba trường hợp $a = 3k$, $a = 3k + 1$, $a = 3k + 2$ ($k \in \mathbb{Z}$); Cách 2 là phân tích $a^3 - a = (a - 1)a(a + 1)$ và lí luận trong ba số nguyên liên tiếp, luôn có một số chia hết cho $3$.

Cách 1 rõ ràng có thể áp dụng để chứng minh $a^5 - a$ chia hết cho $5$, $a^7 - a$ chia hết cho $7$. Tuy nhiên, khối lượng tính toán ngày càng tăng và rõ ràng không thể áp dụng cho trường hợp tổng quát.

Để nhanh hơn, có thể phân tích:

$$a^5 - a = (a - 1)a(a + 1)(a^2 + 1).$$

Nếu $a = 5k$, $a = 5k \pm 1$ thì tích ba số hạng đầu chia hết cho $5$, còn nếu $a = 5k \pm 2$ thì $a^2 + 1 = 25k^2 \pm 10k + 5$ chia hết cho $5$. Nếu khéo hơn, ta có thể viết:

$$a^5 - a = (a - 1)a(a + 1)(a^2 + 1) = (a - 1)a(a + 1)(a^2 - 4 + 5) = 5(a - 1)a(a + 1) + (a - 2)(a - 1)a(a + 1)(a + 2).$$

Số hạng thứ nhất chia hết cho $5$, số hạng thứ hai chia hết cho $5$ vì nó là tích của năm số nguyên liên tiếp.

Để tiện lợi hơn trong tính toán, tiếp theo chúng ta sẽ sử dụng đồng dư. Ta viết $a \equiv b \pmod{n}$ nếu như $a$ và $b$ có cùng số dư khi chia cho $n$ hay nói khác đi $a - b$ chia hết cho $n$. Ta sẽ sử dụng các tính chất cơ bản của đồng dư là: Nếu $a \equiv b \pmod{n}$, $c \equiv d \pmod{n}$ thì:
- a) $a + c \equiv b + d \pmod{n}$;
- b) $a \cdot c \equiv b \cdot d \pmod{n}$;
- c) $a^m \equiv b^m \pmod{n}$.

Tiếp tục chứng minh với $p = 7$. Ta có:

$$a^7 - a = a(a^6 - 1) = (a - 1)a(a + 1)(a^2 + a + 1)(a^2 - a + 1).$$

Vì $a^2 + a + 1 = (a^2 + a - 6) + 7 \equiv a^2 + a - 6 \pmod{7}$ hay $a^2 + a + 1 \equiv (a - 2)(a + 3) \pmod{7}$.

Tương tự $a^2 - a + 1 \equiv (a + 2)(a - 3) \pmod{7}$ nên

$$a^7 - a \equiv (a - 3)(a - 2)(a - 1)a(a + 1)(a + 2)(a + 3).$$

Tích của bảy số nguyên liên tiếp là bội của $7$ nên ta có điều phải chứng minh.

### Bài tập (Phần 1)

1. Chứng minh nếu $a$ là số nguyên thì $a^{11} - a$ chia hết cho $11$.
2. Chứng minh rằng nếu $a$ là số nguyên thì $a^9 - a$ chia hết cho $30$.
3. Cho $n$ là một số tự nhiên chẵn khác $0$. Hãy tìm ước số chung lớn nhất của tất cả các số có dạng $a^n - a$ với $a$ là số nguyên.
4. Cho $n$ là số tự nhiên lớn hơn $1$. Chứng minh rằng ước chung lớn nhất của tất cả các số có dạng $a^n - a$, trong đó $a$ chạy khắp tập các số nguyên trùng với ước chung lớn nhất của tất cả các số $a^n - a$ với $a = 1, 2, \dots, 2n$.

---

## Trường hợp tổng quát

### Cách chứng minh thứ nhất

Phương pháp chứng minh cho $p = 5$, $p = 7$ ở trên có thể tiếp tục mở rộng cho $p = 11$, $p = 13\dots$ với ngày càng nhiều những kĩ xảo hơn (giống như $a^2 + a + 1 \equiv a^2 + a - 6 = (a + 3)(a - 2) \pmod{7}$ ở trên). Thế nhưng phương pháp đó rõ ràng không thể giúp chúng ta chứng minh cho trường hợp tổng quát.

Chứng minh dưới đây tôi được biết khi còn là một học sinh lớp 10. Còn nhớ rõ tôi đọc được chứng minh này trên báo *Toán học và Tuổi trẻ* của tác giả *Lê Quốc Hán*. Tôi đã rất thích thú với chứng minh này do tính đơn giản và dễ hiểu của nó.

*Cách chứng minh của tác giả Lê Quốc Hán như sau:*

Với $p$ là số nguyên tố, $p > 2$, do $(-a)^p - (-a) = -(a^p - a)$ nên chỉ cần chứng minh định lí đúng với $a$ nguyên dương. Ta chứng minh bằng phương pháp quy nạp toán học.

Với $a = 1$, vì $1^p - 1 = 0$ chia hết cho $p$ nên định lí đúng. Giả sử định lí đã đúng đến $a$, tức là đã có $a^p - a$ chia hết cho $p$. Ta chứng minh định lí đúng đến $a + 1$. Thật vậy:

$$(a + 1)^p - (a + 1) = a^p + C_p^1 a^{p-1} + C_p^2 a^{p-2} + \dots + C_p^{p-1} a + 1 - (a + 1) = (a^p - a) + \sum_{i=1}^{p-1} C_p^i a^i.$$

Để ý rằng với $1 \le i \le p - 1$, ta có $C_p^i = \dfrac{p!}{i!(p - i)!}$ chia hết cho $p$ (do tử số có thừa số $p$, còn mẫu số thì không) nên tổng phía sau chia hết cho $p$. Theo giả thiết quy nạp ta có $(a + 1)^p - (a + 1)$ chia hết cho $p$. Phép chứng minh kết thúc.

Rất đơn giản. Phép chứng minh này chỉ dựa vào tính chất $C_p^i$ chia hết cho $p$ với mọi $i = 1, 2, \dots, p - 1$. Sau này tôi mới được biết rằng, tính chất này, cũng như chính định lí nhỏ Fermat, có một nội dung toán học rất sâu sắc. Chúng ta sẽ còn quay trở lại với tính chất này trong phần ứng dụng.

### Bài tập (Phần 2)

5. Cho $p$ là số nguyên tố, chứng minh rằng:

$$C_{p+1}^i \equiv \begin{cases} 1 & \text{khi } i \in \{1, p\} \\ 0 & \text{khi } i \in \{2, \dots, p - 1\} \end{cases} \pmod{p}.$$

6. Chứng minh rằng nếu $x, y$ là các số nguyên và $p$ là số nguyên tố thì ta có:
   - a) $(x + y)^p \equiv x^p + y^p \pmod{p}$.
   - b) $(x + y)^{p^2} \equiv x^{p^2} + y^{p^2} \pmod{p}$.

### Cách chứng minh thứ hai

Đây là cách mà tôi thường dùng để dạy bài về định lí nhỏ Fermat. Cái hay của cách này là có thể mở rộng sang định lí Euler và dẫn dắt một cách tự nhiên đến khái niệm hệ thặng dư thu gọn.

Ta phát biểu lại định lí nhỏ Fermat dưới dạng: *Nếu $p$ nguyên tố và $(a, p) = 1$ thì $a^{p-1} \equiv 1 \pmod{p}$.*

Chúng ta hãy bắt đầu bằng một trường hợp riêng: $p = 11$ và $a = 4$. Ta lần lượt có:

$$\begin{aligned}
4 \cdot 1 &\equiv 4 \pmod{11}; & 4 \cdot 2 &\equiv 8 \pmod{11}; \\
4 \cdot 3 &\equiv 1 \pmod{11}; & 4 \cdot 4 &\equiv 5 \pmod{11}; \\
4 \cdot 5 &\equiv 9 \pmod{11}; & 4 \cdot 6 &\equiv 2 \pmod{11}; \\
4 \cdot 7 &\equiv 6 \pmod{11}; & 4 \cdot 8 &\equiv 10 \pmod{11}; \\
4 \cdot 9 &\equiv 3 \pmod{11}; & 4 \cdot 10 &\equiv 7 \pmod{11}.
\end{aligned}$$

Nhân các đồng dư thức theo vế, chú ý ở vế phải ta có các số $1, 2, \dots, 10$ xếp theo một thứ tự khác, nên có $4^{10} \cdot 10! \equiv 10! \pmod{11}$.

Do $(10!, 11) = 1$ nên rút gọn hai vế cho $10!$, ta được $4^{10} \equiv 1 \pmod{11}$. Vậy ta đã chứng minh được định lí nhỏ Fermat trong trường hợp $p = 11$ và $a = 4$. Có thể sử dụng ý tưởng của cách chứng minh trên để chứng minh định lí tổng quát và hơn nữa, chứng minh mở rộng sau đây của định lí nhỏ Fermat:

> **Định lí Euler.** *Cho $n$ là một số nguyên dương lớn hơn $1$, $a$ là một số nguyên bất kì nguyên tố cùng nhau với $n$, khi đó*
>
> $$a^{\varphi(n)} \equiv 1 \pmod{n}.$$
>
> *Trong đó $\varphi(n)$ là số các số nguyên dương nhỏ hơn $n$ và nguyên tố cùng nhau với $n$.*

*Chứng minh.* Xét $n > 1$, $(a, n) = 1$. Gọi $r_1, r_2, \dots, r_{\varphi(n)}$ là tất cả các số nguyên dương nhỏ hơn $n$ và nguyên tố cùng nhau với $n$. Gọi $s_1, s_2, \dots, s_{\varphi(n)}$ tương ứng là số dư trong phép chia $ar_1, ar_2, \dots, ar_{\varphi(n)}$ cho $n$. Theo định nghĩa như vậy, ta có:
1) $s_1, s_2, \dots, s_{\varphi(n)}$ nhỏ hơn $n$;
2) $s_1, s_2, \dots, s_{\varphi(n)}$ nguyên tố cùng nhau với $n$;
3) $s_1, s_2, \dots, s_{\varphi(n)}$ đôi một phân biệt.

Như thế $s_1, s_2, \dots, s_{\varphi(n)}$ cũng là tất cả các số nguyên dương nhỏ hơn $n$ và nguyên tố cùng nhau với $n$, tức là:

$$\{s_1, s_2, \dots, s_{\varphi(n)}\} = \{r_1, r_2, \dots, r_{\varphi(n)}\}. \qquad (1)$$

Bây giờ nhân các đồng dư thức $a \cdot r_1 \equiv s_1 \pmod{n}$; $a \cdot r_2 \equiv s_2 \pmod{n}$; $\dots$; $a \cdot r_{\varphi(n)} \equiv s_{\varphi(n)} \pmod{n}$ theo vế, ta được:

$$a^{\varphi(n)} \cdot r_1 r_2 \dots r_{\varphi(n)} \equiv s_1 s_2 \dots s_{\varphi(n)} \pmod{n}.$$

Từ (1) suy ra $r_1 r_2 \dots r_{\varphi(n)} = s_1 s_2 \dots s_{\varphi(n)}$. Chú ý $(r_1 r_2 \dots r_{\varphi(n)}, n) = 1$, nên giản ước hai vế cho $r_1 r_2 \dots r_{\varphi(n)}$ ta được $a^{\varphi(n)} \equiv 1 \pmod{n}$ (đpcm).

### Bài tập (Phần 3)

7. Chứng minh *định lí Wilson*: Số nguyên dương $p$ là số nguyên tố khi và chỉ khi $(p - 1)! + 1$ chia hết cho $p$.
   *Hướng dẫn.* Hãy chứng minh rằng nếu $p$ là hợp số thì $(p - 1)! + 1$ không chia hết cho $p$. Với $p$ nguyên tố lẻ, hãy chứng minh với mọi $i \in A = \{2, \dots, p - 2\}$, tồn tại duy nhất $k \in A$ sao cho $i \cdot k \equiv 1 \pmod{p}$, đồng thời $k \ne i$.

8. Chứng minh rằng nếu $(m, n) = 1$ thì $\varphi(m \cdot n) = \varphi(m)\varphi(n)$.
   *Hướng dẫn.* Xếp các số $1, 2, \dots, mn$ vào bảng $m \times n$ như dưới đây:

| | | | |
| :---: | :---: | :---: | :---: |
| $1$ | $2$ | $\dots$ | $m$ |
| $m + 1$ | $m + 2$ | $\dots$ | $2m$ |
| $\dots$ | $\dots$ | $\dots$ | $\dots$ |
| $(n - 1)m + 1$ | $(n - 1)m + 2$ | $\dots$ | $nm$ |

   Sau đó đếm các cột gồm các số nguyên tố cùng nhau với $m$. Trong mỗi cột đó, đếm các số nguyên tố cùng nhau với $n$.

9. Chứng minh rằng nếu $n = \displaystyle\prod_{i=1}^k p_i^{\alpha_i}$ thì $\varphi(n) = n \displaystyle\prod_{i=1}^k \left(1 - \frac{1}{p_i}\right)$.

*(Kì sau đăng tiếp)*
