---
layout: thtt_article
title: "Về một ứng dụng của số Gauss nguyên tố"
slug: "06-ve-mot-ung-dung-cua-so-gauss-nguyen-to"
section: "Tìm hiểu sâu thêm toán học phổ thông"
author: "Lê Hào (Phú Yên)"
issue: 231
month: "09"
year: 1996
magazine_pages: "12–13"
pages: "12–13"
lang: vi
permalink: /thtt/231/06-ve-mot-ung-dung-cua-so-gauss-nguyen-to/
---

Hẳn các bạn đều thấy rằng trong toán học có nhiều vấn đề hấp dẫn liên quan đến các số nguyên tố. Trong bài viết này tôi xin đề cập đến khái niệm số Gauss nguyên tố, đồng thời nêu một ứng dụng khá thú vị của khái niệm này trong việc giải quyết một vấn đề trong phạm vi của số học phổ thông.

## I. Số Gauss nguyên tố là gì?

Trước hết xin nói qua về số phức. Đại để rằng: tập số thực được mở rộng bằng cách đưa thêm khái niệm số ảo, đó là số $i$ mà $i^2 = -1$. Các số hạng dạng $a + ib$ với $a, b \in \mathbb{R}$ gọi là số phức.

Trên tập $\mathbb{C}$ các số phức người ta xây dựng $2$ phép toán mở rộng từ phép cộng và nhân trên $\mathbb{R}$ như sau:
$$(a + ib) + (c + id) = (a + c) + i(b + d),$$
$$(a + ib) \cdot (c + id) = (ac - bd) + i(ad + bc).$$

Các số phức $a + ib$ với $a, b \in \mathbb{Z}$ gọi là các **số nguyên Gauss**. Chúng ta hãy tìm hiểu xem số nguyên Gauss có những tính chất gì tương tự như số nguyên hay không?

**Định nghĩa 1.** Hai số nguyên Gauss $a + ib$ và $c + id$ được gọi là *liên kết* với nhau (kí hiệu: $a + ib \sim c + id$) nếu $a^2 + b^2 = c^2 + d^2$. *(Chú ý: theo nghĩa chuẩn trong lý thuyết số, hai số nguyên Gauss liên kết nhau nếu chúng sai khác một ước của đơn vị $\pm 1, \pm i$; ở đây tác giả dùng điều kiện chuẩn bằng nhau.)*

*Ví dụ:* $2 + 3i \sim 3 - 2i$; $i \sim 1$.

**Định nghĩa 2.** $a + ib$ và $c + id$ là hai số nguyên Gauss; $a + ib$ được gọi là *chia hết* cho $c + id$ (kí hiệu: $a + ib \;\vdots\; c + id$) nếu tồn tại một số nguyên Gauss $u + iv$ sao cho:
$$a + ib = (c + id)(u + iv).$$

Chúng ta có nhận xét sau:

**Nhận xét 1.** $a + ib,\; c + id$ là $2$ số nguyên Gauss, khi đó nếu $a + ib \;\vdots\; c + id$ thì $a^2 + b^2 \;\vdots\; c^2 + d^2$.

*Thật vậy:*
$$a + ib \;\vdots\; c + id \implies \text{tồn tại số nguyên Gauss } u + iv \text{ sao cho } a + ib = (c + id)(u + iv) = cu - dv + i(cv + du)$$
$$\implies a - ib = cu - dv - i(cv + du)$$
$$\implies (a + ib)(a - ib) = [cu - dv + i(cv + du)][cu - dv - i(cv + du)]$$
$$\implies a^2 + b^2 = (cu - dv)^2 + (cv + du)^2 = (c^2 + d^2)(u^2 + v^2) \implies a^2 + b^2 \;\vdots\; c^2 + d^2.$$

**Định nghĩa 3.** Một số nguyên Gauss $a + ib$, không liên kết với $1$, được gọi là **số nguyên tố Gauss** nếu với mọi số nguyên Gauss $c + id$ sao cho $a + ib \;\vdots\; c + id$ thì ta đều có $c + id \sim a + ib$ hoặc $c + id \sim 1$.

*Ví dụ:* $2 + i$ là số nguyên tố Gauss vì $2 + i \;\vdots\; c + id\; (c, d \in \mathbb{Z}) \Rightarrow 5 \;\vdots\; c^2 + d^2 \Rightarrow c^2 + d^2 = 5$ hoặc $c^2 + d^2 = 1 \Rightarrow c + id \sim 2 + i$ hoặc $c + id \sim 1$.

Dựa vào nhận xét 1 đã nói ở trên ta có:

**Nhận xét 2.** Nếu $a^2 + b^2$ là số nguyên tố ($a, b \in \mathbb{Z}$) thì $a + ib$ là số nguyên tố Gauss.

Đến đây hẳn nhiều bạn sẽ đặt vấn đề: mỗi số nguyên Gauss có mối liên quan gì với các số nguyên tố Gauss hay không? Các bạn đều biết đặc điểm của các số nguyên là: mọi số nguyên lớn hơn $1$ đều biểu thị được một cách duy nhất (không kể hoán vị) dưới dạng $m = p_1^{n_1} \cdot p_2^{n_2} \cdots p_k^{n_k}$ với $p_i$ là các số nguyên tố, $n_i$ là các số nguyên dương.

Đối với các số nguyên Gauss ta cũng có tính chất gần giống như vậy:

**Định lí 1.** Nếu không kể sự hoán vị và không phân biệt $2$ số nguyên Gauss liên kết thì mọi số nguyên Gauss $a + ib$ không liên kết với $1$ đều có sự biểu thị duy nhất:
$$a + ib = (u_1 + iv_1)^{n_1}(u_2 + iv_2)^{n_2} \cdots (u_k + iv_k)^{n_k}$$
với $u_j + iv_j$ là các số nguyên tố Gauss, $n_j$ là các số nguyên dương ($j = \overline{1, k}$).

Việc chứng minh định lí này xin dành cho các bạn.

Từ định lí trên ta có:

**Nhận xét 3.** a) Với $a + ib$ là số nguyên Gauss không liên kết với $1$ thì luôn tồn tại số Gauss nguyên tố $u + iv$ sao cho $a + ib$ phải chia hết cho $u + iv$.

---

## II. Một ứng dụng của số Gauss nguyên tố

"Một số nguyên như thế nào thì biểu thị được thành tổng $2$ số chính phương?". Sau một thời gian suy nghĩ tôi thấy rằng có thể trả lời câu hỏi này bằng cách sử dụng số nguyên tố Gauss. Tôi xin trình bày vấn đề này để các bạn tham khảo, qua đó, hi vọng các bạn sẽ có một cái nhìn mới về số nguyên tố Gauss.

Trước hết chúng ta hãy bắt đầu từ số nguyên tố. Ta thấy rằng: nếu $p$ là số nguyên tố lớn hơn $2$ và $p = a^2 + b^2$ ($a, b \in \mathbb{N}$) thì $a, b$ khác tính chẵn lẻ, do đó $p$ phải có dạng $4k + 1$; vậy thì mọi số nguyên tố dạng $4k + 1$ có thể biểu thị thành tổng $2$ số chính phương hay không? Ta có:

**Bổ đề.** Nếu $p$ là số nguyên tố có dạng $4k + 1$ thì có một số tự nhiên $a$ nhỏ hơn $p$ sao cho $a^2 + 1 \;\vdots\; p$.

*Chứng minh.* Theo định lí Wilson: $(p - 1)! + 1 \;\vdots\; p$. Với $p = 4k + 1$ ($k \in \mathbb{N}$) thì:
$$(4k)! + 1 \;\vdots\; p. \tag{1}$$
Mặt khác $2k + i \equiv -2k + i - 1 \pmod p$ với $i = \overline{1, 2k}$, do đó:
$$(2k + 1)(2k + 2)\cdots(4k) \equiv (2k)! \pmod p.$$
Suy ra:
$$(4k)! \equiv [(2k)!]^2 \pmod p. \tag{2}$$
Từ $(1)$ và $(2)$ ta có $[(2k)!]^2 + 1 \;\vdots\; p$. Gọi $a$ là dư của phép chia $(2k)!$ cho $p$ thì $a < p$ và $(2k)! \equiv a \pmod p$, do đó $a^2 + 1 \;\vdots\; p$.

**Định lí 2.** Nếu $p$ là số nguyên tố lớn hơn $2$ thì $p$ biểu thị được thành tổng $2$ số chính phương khi và chỉ khi $p$ có dạng $4k + 1$.

*Chứng minh.* Như đã nói ở trên nếu $p = a^2 + b^2$, $p$ nguyên tố lớn hơn $2$ thì $p$ có dạng $4k + 1$.

Ngược lại nếu $p$ nguyên tố có dạng $4k + 1$ thì theo bổ đề, tồn tại số tự nhiên $a$ sao cho $a < p$ và $a^2 + 1 \;\vdots\; p$.

Theo nhận xét 3 có $1$ số Gauss nguyên tố $u + iv$ sao cho:
$$p \;\vdots\; u + iv \implies p^2 \;\vdots\; u^2 + v^2. \tag{*}$$
Do $a^2 + 1 \;\vdots\; p$ nên $a^2 + 1 = (a + i)(a - i) \;\vdots\; u + iv$. Cũng theo nhận xét 3 (từ Định lí 1), $a + i$ hoặc $a - i$ phải chia hết cho $u + iv$, không mất tính tổng quát giả sử $a + i \;\vdots\; u + iv$, suy ra $a^2 + 1 \;\vdots\; u^2 + v^2$. Vì $a < p$ nên:
$$1 < u^2 + v^2 \le a^2 + 1 < p^2. \tag{**}$$
Từ $(*)$ và $(**)$ suy ra $p = u^2 + v^2$.

**Hệ quả.** $n$ là số tự nhiên, $n$ biểu thị được thành tổng hai số chính phương khi và chỉ khi $n$ có dạng:
$$n = 2^m \cdot p_1^{\alpha_1} p_2^{\alpha_2} \cdots p_k^{\alpha_k} q_1^{\beta_1} q_2^{\beta_2} \cdots q_r^{\beta_r}$$
với $p_i$ là số nguyên tố dạng $4k + 1$, $q_j$ là số nguyên tố dạng $4k + 3$, $m, \alpha_i, \beta_j \in \mathbb{Z}$; $m, \alpha_i, \beta_j \ge 0$ và $\beta_j$ là số chẵn ($i = \overline{1, k};\; j = \overline{1, r}$).

*Chứng minh.* Trước tiên ta thấy: với $a, b, c, d \in \mathbb{N}$,
$$(a^2 + b^2)(c^2 + d^2) = (ac + bd)^2 + (ad - bc)^2,$$
vậy tích $2$ số biểu thị được thành tổng hai số chính phương cũng là số biểu thị được thành tổng hai số chính phương.

$(\Leftarrow)$ Giả sử $n$ có dạng $n = 2^m p_1^{\alpha_1}\cdots p_k^{\alpha_k} q_1^{\beta_1}\cdots q_r^{\beta_r}$ như đã nói trong phát biểu ở trên, với $p_i$ là các số nguyên tố dạng $4k + 1$, $q_j$ là các số nguyên tố dạng $4k + 3$ và các $\beta_j$ chẵn ($j = \overline{1, r}$), nên $q_1^{\beta_1} q_2^{\beta_2} \cdots q_r^{\beta_r}$ là số chính phương. Vậy theo định lí 2, tất cả các số $2,\; p_1, p_2, \dots, p_k,\; q_1^{\beta_1} q_2^{\beta_2} \cdots q_r^{\beta_r}$ đều biểu thị được thành tổng $2$ số chính phương, do đó $n$ biểu thị được thành tổng $2$ số chính phương.

$(\Rightarrow)$ Giả sử $n > 1$ và $n$ biểu thị được thành tổng $2$ số chính phương: $n = a^2 + b^2$ ($a, b \in \mathbb{N}$). Giả sử $q$ là ước nguyên tố của $n$ có dạng $4k + 3$, thì:
$$a^{q-1} + b^{q-1} = a^{2(2k+1)} + b^{2(2k+1)} \;\vdots\; (a^2 + b^2) \;\vdots\; q.$$
Nếu $(a, q) = 1$ thì $(b, q) = 1$; theo định lí Fermat nhỏ: $a^{q-1} \equiv 1 \pmod q$ và $b^{q-1} \equiv 1 \pmod q$, suy ra $a^{q-1} + b^{q-1} \equiv 2 \pmod q$, từ đó suy ra $2 \;\vdots\; q$, vô lí! Vậy $a \;\vdots\; q$ và $b \;\vdots\; q$ nên $a = cq$ và $b = dq$ ($c, d \in \mathbb{N}$), suy ra $n = a^2 + b^2 = q^2(c^2 + d^2)$. Nếu $q$ cũng là ước của $c^2 + d^2$ thì lập luận như trên suy ra $n = q^4(e^2 + f^2)$ ($e, f \in \mathbb{N}$); tóm lại quá trình này sẽ dẫn đến $n = q^{2\beta}(k^2 + l^2)$ ($\beta, k, l \in \mathbb{N}$) với $k^2 + l^2$ không chia hết cho $q$.

Vậy trong khai triển của $n$ dưới dạng lũy thừa của các số nguyên tố, thì lũy thừa của các số nguyên tố $q$ dạng $4k + 3$ phải có số mũ chẵn, vậy $n$ phải có dạng như đã nêu trong hệ quả trên.

---

Đến đây mời các bạn tiếp tục suy nghĩ, chắc chắn còn nhiều ứng dụng thú vị khác của số Gauss nguyên tố, giúp các bạn có thêm những công cụ mới trong việc giải các bài toán số học. Áp dụng những kiến thức đã trình bày ở trên, mời các bạn hãy thử giải các bài toán sau đây:

**Bài toán 1.** Cho $a, b, c, d \in \mathbb{N}$, giả sử $(a^2 + b^2) \;\vdots\; (c^2 + d^2)$. Chứng minh rằng $\dfrac{a^2 + b^2}{c^2 + d^2}$ biểu diễn được thành tổng $2$ số chính phương.

**Bài toán 2** *(Đề thi học sinh giỏi Hunggari – 1938)*. Chứng minh rằng số nguyên $n$ có thể biểu diễn được thành tổng $2$ số chính phương khi và chỉ khi $2n$ có tính chất đó.

**Bài toán 3** *(Đề thi học sinh giỏi Tiệp Khắc – 1976)*. Giải phương trình $x^2 + y^2 = 3z^2$ với các nghiệm nguyên.

**Bài toán 4.** $p$ là số nguyên tố, chứng minh rằng $p$ là số Gauss nguyên tố khi và chỉ khi $p$ có dạng $4k + 3$.

Cuối cùng chúc các bạn có nhiều thành công trong học tập.
