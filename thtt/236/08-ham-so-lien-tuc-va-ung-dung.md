---
layout: thtt_article
title: "Hàm số liên tục và ứng dụng"
slug: "08-ham-so-lien-tuc-va-ung-dung"
section: "Tìm hiểu sâu thêm toán học phổ thông"
author: "Trần Xuân Đáng (Nam Định)"
issue: 236
month: "02"
year: 1997
magazine_pages: "Bìa 3, 15"
pages: "Bìa 3, 15"
lang: vi
permalink: /thtt/236/08-ham-so-lien-tuc-va-ung-dung/
---

Trước hết ta nêu thêm các tính chất của hàm số liên tục:

### Định lí 1
Cho hàm số $f(x)$ liên tục trên đoạn $[a, b]$. Nếu $f(x) \ne 0\ \forall x \in [a, b]$ thì hoặc $f(x) > 0\ \forall x \in [a, b]$ hoặc $f(x) < 0\ \forall x \in [a, b]$. *(Bạn đọc tự chứng minh.)*

### Bài toán 1
Cho $f(x)$ và $g(x)$ là các hàm số liên tục trên $\mathbb{R}$ sao cho $f(g(x)) = g(f(x))\ \forall x \in \mathbb{R}$. Chứng minh rằng, nếu phương trình $f(x) = g(x)$ vô nghiệm thì phương trình $f(f(x)) = g(g(x))$ cũng vô nghiệm.

**Lời giải.** Vì phương trình $f(x) = g(x)$ vô nghiệm nên $f(x) - g(x) \ne 0\ \forall x \in \mathbb{R}$.

Mặt khác $f(x) - g(x)$ là hàm số liên tục trên $\mathbb{R}$. Vậy theo định lí 1:
- hoặc $f(x) - g(x) > 0\ \forall x \in \mathbb{R}$,
- hoặc $f(x) - g(x) < 0\ \forall x \in \mathbb{R}$.

*Trường hợp 1:* $f(x) - g(x) > 0\ \forall x \in \mathbb{R}$. Khi đó $f(x) > g(x)\ \forall x \in \mathbb{R}$. Với $x \in \mathbb{R}$ ta có:
$$f(x) > g(x) \Rightarrow f(f(x)) > g(f(x)) = f(g(x)) > g(g(x)) \Rightarrow f(f(x)) > g(g(x)) \quad \forall x \in \mathbb{R}.$$
Vậy phương trình $f(f(x)) = g(g(x))$ vô nghiệm.

*Trường hợp 2:* $f(x) - g(x) < 0\ \forall x \in \mathbb{R}$. Bằng cách tương tự ta cũng chứng minh được:
$$f(f(x)) < g(g(x)) \quad \forall x \in \mathbb{R}.$$
Vậy phương trình $f(f(x)) = g(g(x))$ vô nghiệm.

Trong cả hai trường hợp ta đều có phương trình $f(f(x)) = g(g(x))$ vô nghiệm.

### Định lí 2
Cho hàm số $f(x)$ liên tục trên đoạn $[a, b]$. Nếu $f(x)$ đơn ánh thì hoặc $f(x)$ đồng biến trên đoạn $[a, b]$ hoặc $f(x)$ nghịch biến trên đoạn $[a, b]$. *(Bạn đọc tự chứng minh.)*

Áp dụng định lí 2 ta có thể giải được các bài toán sau:

### Bài toán 2
Có tồn tại hay không hàm số $f(x)$ liên tục trên $\mathbb{R}$ sao cho $f(f(x)) = -x\ \forall x \in \mathbb{R}$?

**Lời giải.** Giả sử tồn tại hàm số $f(x)$ thỏa mãn đề bài. Trước hết ta chứng minh rằng $f(x)$ đơn ánh. Thật vậy, giả sử $x_1, x_2 \in \mathbb{R}$ và $f(x_1) = f(x_2)$. Khi đó:
$$f(f(x_1)) = f(f(x_2)) \Rightarrow -x_1 = -x_2 \Rightarrow x_1 = x_2.$$
Vậy $f(x)$ đơn ánh.

Theo định lí 2 thì hoặc $f(x)$ đồng biến trên $\mathbb{R}$ hoặc $f(x)$ nghịch biến trên $\mathbb{R}$. Nếu $f(x)$ đồng biến trên $\mathbb{R}$ thì với $x_1, x_2 \in \mathbb{R}$ và $x_1 < x_2$ ta có $f(x_1) < f(x_2)$:
$$\Rightarrow f(f(x_1)) < f(f(x_2)) \Rightarrow -x_1 < -x_2 \Rightarrow x_1 > x_2.$$
Điều này trái với giả thiết.

Trường hợp $f(x)$ nghịch biến trên $\mathbb{R}$ cũng dẫn đến điều vô lí.

Vậy điều giả sử rằng tồn tại hàm số $f(x)$ thỏa mãn đề bài là sai. Điều đó có nghĩa là không tồn tại hàm số $f(x)$ thỏa mãn đề bài.

### Bài toán 3
Tìm tất cả các giá trị của $k$ để tồn tại một hàm liên tục $f: \mathbb{R} \to \mathbb{R}$ thỏa mãn:
$$f(f(x)) = kx^9,\quad \forall x \in \mathbb{R}.$$

**Lời giải.** Với $k = 0$, hàm số $f(x) = 0\ (\forall x \in \mathbb{R})$ thỏa mãn đề bài.

Với $k > 0$, hàm số $f(x) = \sqrt[4]{k}\,x^3$ thỏa mãn đề bài. Với $k < 0$, bằng cách chứng minh như lời giải của bài toán 2 ta thấy rằng không tồn tại hàm số $f(x)$ thỏa mãn đề bài.

### Cận trên đúng, cận dưới đúng

Ta bổ sung thêm khái niệm và hai định lí dưới đây:

**Định nghĩa.**
a) Giả sử $M$ là một tập con của tập số thực $\mathbb{R}$ ($M \ne \varnothing$). Số $c \in \mathbb{R}$ được gọi là *cận trên đúng* của tập $M$ nếu hai điều kiện sau được thỏa mãn đồng thời:
1. $x \le c\ \forall x \in M$;
2. $\forall \delta > 0,\ \exists x \in M$ sao cho $c - \delta < x$.

b) Giả sử $M$ là một tập con của tập số thực $\mathbb{R}$ ($M \ne \varnothing$). Số $d \in \mathbb{R}$ được gọi là *cận dưới đúng* của $M$ nếu hai điều kiện sau được thỏa mãn đồng thời:
1. $x \ge d\ \forall x \in M$;
2. $\forall \delta > 0,\ \exists x \in M$ sao cho $x < d + \delta$.

**Định lí 3.**
1. Giả sử $M$ là một tập con khác rỗng của tập số thực $\mathbb{R}$. Nếu $M$ bị chặn trên thì tồn tại cận trên đúng của $M$.
2. Giả sử $M$ là một tập con khác rỗng của tập số thực $\mathbb{R}$. Nếu $M$ bị chặn dưới thì tồn tại cận dưới đúng của $M$. Người ta kí hiệu cận trên đúng của tập $M$ là $\sup M$ và cận dưới đúng của tập $M$ là $\inf M$.

**Định lí 4.**
1. Nếu $c$ là cận trên đúng của tập $M$ ($M \ne \varnothing$) thì tồn tại dãy số $\{x_n\}$ sao cho $x_n \in M\ \forall n \in \mathbb{N}^*$ và $\lim\limits_{n \to \infty} x_n = c$.
2. Nếu $d$ là cận dưới đúng của tập $M$ ($M \ne \varnothing$) thì tồn tại dãy số $\{x_n\}$ sao cho $x_n \in M\ \forall n \in \mathbb{N}^*$ và $\lim\limits_{n \to \infty} x_n = d$.

Việc chứng minh định lí 3 vượt ra ngoài chương trình phổ thông. Việc chứng minh định lí 4 xin dành cho bạn đọc.

Áp dụng định lí 3 và định lí 4 ta có thể giải được bài toán sau:

### Bài toán 4
Tìm tất cả các hàm liên tục $f: [0, 1] \to \mathbb{R}$ sao cho:
$$f(x) = \frac{1}{2}\left[f\left(\frac{x}{2}\right) + f\left(\frac{1 + x}{2}\right)\right] \quad \forall x \in [0, 1].$$
*(Đề thi chọn đội tuyển của Việt Nam thi toán quốc tế năm 1989)*

**Lời giải.** Giả sử $f(x)$ là hàm số thỏa mãn đề bài. Khi đó $f(0) = f\left(\dfrac{1}{2}\right) = f(1)$.

Ta chứng minh $f(x) = f(0)\ \forall x \in (0, 1)$. Thật vậy giả sử tồn tại $x_0 \in (0, 1)$ sao cho $f(x_0) \ne f(0)$.

Xét trường hợp $f(x_0) > f(0)$. Vì $f(x)$ là hàm số liên tục trên $[0, 1]$ nên $\exists x_1 \in (0, 1)$ sao cho $f(x_1) \ge f(x)\ \forall x \in [0, 1]$ ($f(x_1) = \max\limits_{x \in [0, 1]} f(x)$).

Đặt $M = f(x_1)$, ta có $M > f(0)$. Xét tập hợp $P = \{x \in (0, 1) \mid f(x) = M\}$. Vì $x_1 \in P$ nên $P \ne \varnothing$. Hơn nữa $P$ bị chặn. Vậy theo định lí 3 ta có $\exists d = \sup P$. Hiển nhiên $d \le 1$ và $d > 0$.

Giả sử $d < 1$. Khi đó tồn tại dãy số $\{x_n\}$ sao cho $x_n \in P\ \forall n \in \mathbb{N}^*$ và $\lim\limits_{n \to \infty} x_n = d$.

Vì hàm số $f(x)$ liên tục trên đoạn $[0, 1]$ nên $\lim\limits_{n \to \infty} f(x_n) = f(d)$. Mà $x_n \in P\ \forall n \in \mathbb{N}^*$ nên $f(x_n) = M\ \forall n \in \mathbb{N}^*$. Suy ra $f(d) = M$. Mặt khác vì $d \in (0, 1)$ nên:
$$f(d) = \frac{1}{2}\left[f\left(\frac{d}{2}\right) + f\left(\frac{1 + d}{2}\right)\right] \Rightarrow f\left(\frac{d}{2}\right) = M \text{ và } f\left(\frac{1 + d}{2}\right) = M$$
(vì $f\left(\dfrac{d}{2}\right) \le M$ và $f\left(\dfrac{1 + d}{2}\right) \le M$).

Vì $0 < \dfrac{1 + d}{2} < 1$ và $f\left(\dfrac{1 + d}{2}\right) = M$ nên $\dfrac{1 + d}{2} \in P$. Mặt khác $\dfrac{1 + d}{2} > d$. Điều này trái với định nghĩa của $d$.

Nếu $d = 1$ ta có $M = f(1) = f(0)$: vô lí. Trường hợp $f(x_0) < f(0)$ cũng dẫn đến điều vô lí.

Vậy $f(x) = f(0)\ \forall x \in (0, 1) \Rightarrow f(x) = f(0)\ \forall x \in [0, 1]$. Vậy $f(x) = c$ ($c$ là hằng số). Thử lại ta thấy rằng hàm số $f(x) = c$ ($c$ là hằng số) thỏa mãn đề bài.

## Bài tập dành cho bạn đọc

1. **Bài 1:** Chứng minh rằng nếu hàm số $f: [0, 1] \to [0, 1]$ liên tục trên đoạn $[0, 1]$ và thỏa mãn $f(f(x)) = x^2\ \forall x \in [0, 1]$ thì cũng thỏa mãn $x^2 < f(x) < x,\ \forall x \in (0, 1)$. Hãy chỉ ra một hàm số có các tính chất nêu trên.
2. **Bài 2:** Tìm tất cả các hàm liên tục $f: \mathbb{R} \to \mathbb{R}$ thỏa mãn điều kiện sau: Với bất kì $x_1, x_2 \in \mathbb{R}$ mà $x_1 < x_2$ đều tồn tại $c \in (x_1, x_2)$ sao cho $f(c) \ge f(x_1)$ và $f(c) \ge f(x_2)$.
