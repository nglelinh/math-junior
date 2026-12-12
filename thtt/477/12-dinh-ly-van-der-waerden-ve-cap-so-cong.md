---
layout: thtt_article
title: "Định lý Van der Waerden về cấp số cộng"
slug: 12-dinh-ly-van-der-waerden-ve-cap-so-cong
section: "Bạn có biết?"
author: "Hoàng Đức Tân (Hà Nội)"
issue: 477
month: "03"
year: 2017
magazine_pages: "35–37"
pages: [37, 38, 39]
lang: vi
permalink: /thtt/477/12-dinh-ly-van-der-waerden-ve-cap-so-cong/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/477/photos/header-ban-co-biet.webp' | relative_url }}" alt="Chuyên mục Bạn có biết?">
</figure>

**Định lý Van der Waerden.** *Giả sử $k$ và $l$ là các số tự nhiên tùy ý. Khi đó tồn tại một số tự nhiên $n(k, l)$ sao cho với việc phân chia một đoạn bất kỳ của dãy số tự nhiên có độ dài $n(k, l)$ theo phương pháp tùy ý thành $k$ lớp (trong số các lớp đó có thể có lớp rỗng) thì có ít nhất một trong số các lớp đó ta luôn tìm được một cấp số cộng có độ dài $l$.*

*(Lời tòa soạn: Một cấp số cộng có độ dài $k$ là tập hợp có dạng $\{a, a + d, \dots, a + (k - 1)d\}$. Một đoạn $\Delta$ của tập các số tự nhiên $\Delta = \{x \in \mathbb{N} : a \le x \le b\}$ có độ dài $b - a + 1$.)*

Định lý này được nhà toán học Hà Lan B. L. van der Waerden công bố tại Đại học Göttingen (Đức) năm 1928. Tới năm 1948, nữ sinh viên M. A. Lukomskaya ở Minsk (Liên Xô cũ) đã tìm ra một chứng minh hoàn toàn sơ cấp. Dưới đây là chứng minh sơ cấp của Lukomskaya.

## Chứng minh (theo M. A. Lukomskaya)

Rõ ràng định lý đúng với $l = 2$: chỉ cần lấy $n(k, 2) = k + 1$ (theo nguyên lý Dirichlet, trong $k + 1$ số chia vào $k$ lớp có ít nhất hai số cùng lớp, tạo thành cấp số cộng độ dài $2$).

Ta chứng minh bằng quy nạp theo $l$. Giả sử định lý đúng với một số $l \ge 2$ và với mọi $k \in \mathbb{N}^*$; ta cần chứng minh định lý cũng đúng với $l + 1$ và mọi $k$. Đặt $l' = l + 1$.

Xác định các dãy số $q_s, n_s$ ($s \ge 0$) theo công thức truy hồi:
$$q_0 = 1,\quad n_0 = n(k, l); \qquad q_s = 2 n_{s-1} q_{s-1},\quad n_s = n\left(k^{q_s}, l\right) \quad (s = 1, 2, \dots) \quad (1)$$

Ta khẳng định có thể chọn $n(k, l + 1) = q_k$. Xét một đoạn $\Delta$ các số tự nhiên có độ dài $q_k$ được phân hoạch thành $k$ lớp. Hai số $a, b \in \Delta$ gọi là *cùng loại* (viết $a \sim b$) nếu chúng thuộc cùng một lớp. Hai đoạn cùng độ dài $\delta = \{a, a + 1, \dots, a + r\}$ và $\delta' = \{a', a' + 1, \dots, a' + r\}$ gọi là *cùng loại* (viết $\delta \sim \delta'$) nếu $a + j \sim a' + j$ với mọi $0 \le j \le r$. Rõ ràng số loại khác nhau tối đa của các đoạn độ dài $m$ là $k^m$.

**Bước 1.** Vì $q_k = 2n_{k-1}q_{k-1}$, đoạn $\Delta$ gồm $2n_{k-1}$ đoạn liên tiếp có độ dài $q_{k-1}$; nửa bên trái của $\Delta$ gồm $n_{k-1} = n(k^{q_{k-1}}, l)$ đoạn như vậy, mỗi đoạn có tối đa $k^{q_{k-1}}$ loại. Theo giả thiết quy nạp, trong nửa bên trái của $\Delta$ tồn tại $l$ đoạn cùng loại $\Delta_1, \Delta_2, \dots, \Delta_l$ có độ dài $q_{k-1}$ lập thành một cấp số cộng với công sai $d_1$ (hiệu hai phần tử đầu của hai đoạn kề nhau). Nối thêm đoạn thứ $l' = l + 1$ là $\Delta_{l'}$ (tiếp theo với công sai $d_1$); vì $\Delta_1, \dots, \Delta_l$ nằm trong nửa trái của $\Delta$ nên $\Delta_{l'}$ vẫn nằm hoàn toàn trong $\Delta$.

**Bước 2.** Với mỗi $\Delta_{i_1}$ ($1 \le i_1 \le l$) có độ dài $q_{k-1} = 2n_{k-2}q_{k-2}$, áp dụng hoàn toàn tương tự trong nửa trái của $\Delta_{i_1}$ (có $n_{k-2} = n(k^{q_{k-2}}, l)$ đoạn độ dài $q_{k-2}$) ta thu được cấp số cộng $l$ đoạn cùng loại $\Delta_{i_1 i_2}$ ($1 \le i_2 \le l$) công sai $d_2$, rồi nối thêm $\Delta_{i_1 l'}$.

Tiếp tục quá trình thiết kế này $k$ lần. Ở bước thứ $k$, ta thu được các đoạn độ dài $q_0 = 1$ (tức là các số đơn lẻ trong $\Delta$), ký hiệu $\Delta_{i_1 i_2 \dots i_k}$ ($1 \le i_1, \dots, i_k \le l'$), với các công sai tương ứng $d_1, d_2, \dots, d_k$.

Ta có hai tính chất cơ bản:
1. Nếu $1 \le s \le k$ và $1 \le i_1, \dots, i_s, i'_1, \dots, i'_s \le l$, đồng thời $1 \le i_{s+1}, \dots, i_k \le l'$, thì:
   $$\Delta_{i_1 \dots i_s i_{s+1} \dots i_k} \sim \Delta_{i'_1 \dots i'_s i_{s+1} \dots i_k} \quad (3)$$
2. Nếu $i'_s = i_s + 1$, hai số ở cùng vị trí trong hai đoạn kề nhau ở bước thứ $s$ thỏa mãn:
   $$\Delta_{i_1 \dots i_{s-1} i'_s i_{s+1} \dots i_k} - \Delta_{i_1 \dots i_{s-1} i_s i_{s+1} \dots i_k} = d_s \quad (4)$$

Bây giờ xét $k + 1$ số sau của $\Delta$:
$$a_0 = \Delta_{\underbrace{l' l' \dots l'}_{k}},\quad a_1 = \Delta_{1 \underbrace{l' \dots l'}_{k-1}},\quad a_2 = \Delta_{1 1 \underbrace{l' \dots l'}_{k-2}},\quad \dots,\quad a_k = \Delta_{\underbrace{1 1 \dots 1}_{k}} \quad (5)$$

Vì $\Delta$ chỉ được chia thành $k$ lớp, theo nguyên lý Dirichlet tồn tại hai chỉ số $0 \le r < s \le k$ sao cho $a_r \sim a_s$, tức là:
$$\Delta_{\underbrace{1 \dots 1}_{r} \underbrace{l' \dots l'}_{k-r}} \sim \Delta_{\underbrace{1 \dots 1}_{s} \underbrace{l' \dots l'}_{k-s}} \quad (6)$$

Xét $l' = l + 1$ số sau đây ($1 \le i \le l'$):
$$c_i = \Delta_{\underbrace{1 \dots 1}_{r} \underbrace{i \dots i}_{s-r} \underbrace{l' \dots l'}_{k-s}} \quad (7)$$

Theo $(3)$, $l$ số đầu tiên $c_1, c_2, \dots, c_l$ đều cùng loại với nhau (cùng loại với $c_1 = a_s$); còn số cuối cùng $c_{l'} = a_r \sim a_s = c_1$ theo $(6)$. Do đó cả $l + 1$ số $c_1, c_2, \dots, c_{l'}$ đều thuộc cùng một lớp!

Cuối cùng, kiểm tra chúng lập thành cấp số cộng: đặt $i' = i + 1$ và với $0 \le m \le s - r$, đặt:
$$c_{i, m} = \Delta_{\underbrace{1 \dots 1}_{r} \underbrace{i' \dots i'}_{m} \underbrace{i \dots i}_{s-r-m} \underbrace{l' \dots l'}_{k-s}}.$$
Ta có $c_{i, 0} = c_i$, $c_{i, s-r} = c_{i+1}$, và theo $(4)$ thì $c_{i, m} - c_{i, m-1} = d_{r+m}$. Suy ra:
$$c_{i+1} - c_i = \sum_{m=1}^{s-r}(c_{i, m} - c_{i, m-1}) = d_{r+1} + d_{r+2} + \dots + d_s,$$
không phụ thuộc vào $i$. Vậy $c_1, c_2, \dots, c_{l+1}$ là một cấp số cộng độ dài $l + 1$ nằm trong cùng một lớp. Phép chứng minh hoàn tất. $\square$
