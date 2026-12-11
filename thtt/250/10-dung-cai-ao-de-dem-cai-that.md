---
layout: thtt_article
title: "Dùng cái \"ảo\" để đếm cái \"thật\" (Mở rộng một bài toán khó của IMO)"
slug: "10-dung-cai-ao-de-dem-cai-that"
section: "Chuyên đề toán học"
author: "Đặng Hùng Thắng (Hà Nội)"
issue: 250
month: "04"
year: 1998
magazine_pages: "19–20"
pages: "19–20"
lang: vi
permalink: /thtt/250/10-dung-cai-ao-de-dem-cai-that/
---

## I. Mở đầu

Theo thông lệ, bài toán số 6 trong các kì thi Toán Quốc tế (IMO) là bài toán hóc búa nhất. Trong cuộc thi IMO 36 năm 1995 tại Canada, bài toán số 6 (do Ba Lan đề nghị) có nội dung như sau:

> *Cho $p$ là một số nguyên tố lẻ. Tìm số các tập con $A$ của tập hợp $\{1, 2, \dots, 2p\}$ có tính chất sau:*
> - *i) $A$ chứa đúng $p$ phần tử.*
> - *ii) Tổng tất cả các phần tử của $A$ chia hết cho $p$.*

Đội tuyển Việt Nam năm đó chỉ có bạn **Ngô Đắc Tuấn** giải được trọn vẹn bài này. (Nhân đây cũng lưu ý các bạn về thành tích của Tuấn: Hai lần Huy chương vàng IMO năm 1995, 1996, huy chương vàng cuộc thi Toán Châu Á – Thái Bình Dương (1996) và hai lần giải nhất toán quốc gia). Tạp chí THTT số 2(224)/1996 đã đăng lời giải của bạn Tuấn. Lời giải này khá dài và phức tạp. Đáp án của Hội đồng cho một lời giải ngắn gọn và đẹp đẽ hơn. Nó chứa đựng một ý tưởng quan trọng của Toán học hiện đại (phân lớp theo quan hệ tương đương).

## II. Đáp án của Hội đồng IMO (có sửa chữa)

Kí hiệu $S(A)$ là tổng các phần tử của $A$, $|A|$ là số các phần tử của $A$, $\bar{x}$ là dư khi chia $x$ cho $p$ ($0 \le \bar{x} \le p - 1$) và:
$$H = \bigl\{A \subset \{1, 2, \dots, 2p\} : |A| = p\bigr\}.$$

Xét hai tập $B = \{1, 2, \dots, p\}$ và $C = \{p + 1, \dots, 2p\}$. Ta có $S(B) \equiv S(C) \equiv 0 \pmod{p}$.

Bỏ tập $B$ và $C$ khỏi $H$, ta phân các tập còn lại của $H$ thành các lớp theo quy tắc sau: Hai tập $A$ và $A'$ thuộc về cùng một lớp nếu:
- i) $A \cap C = A' \cap C$.
- ii) Tồn tại $1 \le m \le p - 1$ sao cho: với mọi $x \in A \cap B$, $\exists x' \in A' \cap B$ để $x + m \equiv x' \pmod{p}$.

Ta thấy rằng nếu $A$ và $A'$ cùng ở một lớp thì $S(A) \not\equiv S(A') \pmod{p}$. Thật vậy, nếu trái lại thì:
$$\sum_{x' \in A' \cap B} x' \equiv \sum_{x \in A \cap B} x \equiv \sum_{x \in A \cap B} (x + m) \pmod{p}.$$

Suy ra $m|A \cap B| \;\vdots\; p$. Mâu thuẫn (vì $1 \le m \le p - 1$ và $1 \le |A \cap B| \le p - 1$).

Thành thử mỗi lớp chứa không quá $p$ tập hợp. Mặt khác với mỗi tập $A$, các tập:
$$A_m = (A \cap C) \cup \bigl\{\overline{x + m}\bigr\}_{x \in A \cap B} \quad (m = 1, 2, \dots, p - 1)$$
(quy ước lấy đại diện trong $\{1, 2, \dots, p\}$) rõ ràng là cùng lớp với $A$. Vậy mỗi lớp chứa đúng $p$ tập hợp và trong mỗi lớp chỉ có đúng một tập $A$ mà $S(A) \;\vdots\; p$. Từ đó suy ra số tập hợp $A$ cần tìm là:
$$2 + \frac{C_{2p}^p - 2}{p}.$$

## III. Bài toán tổng quát

Thay $2p$ bởi một số nguyên dương $n > p$ ta có bài toán tổng quát sau đây:

> *Cho $p$ là một số nguyên tố lẻ, $n \in \mathbb{N}^*$ ($n > p$). Tìm số các tập con $A$ của tập $\{1, 2, \dots, n\}$ có tính chất sau:*
> - *i) $A$ chứa đúng $p$ phần tử.*
> - *ii) Tổng các phần tử của $A$ chia hết cho $p$.*

Cả cách giải của bạn Tuấn lẫn đáp án của Hội đồng dường như rất khó suy rộng để tấn công bài toán tổng quát này. Sau nhiều ngày suy nghĩ tôi đã may mắn tìm được lời giải của nó với công cụ số phức.

Xét đa thức:
$$P(x) = x^{p-1} + x^{p-2} + \dots + x + 1. \qquad (1)$$

Đa thức này có $p - 1$ nghiệm phức phân biệt. Gọi $\alpha$ là một nghiệm bất kì của $P(x)$. Chú ý rằng $\alpha, \alpha^2, \dots, \alpha^{p-1}$ là $p - 1$ nghiệm phân biệt của $P(x)$ và $\alpha^p = 1$. Do đó:
$$x^p - 1 = \prod_{i=1}^p (x - \alpha^i).$$

Xét đa thức $Q(x) = \prod_{i=1}^n (x - \alpha^i)$ và gọi $H = \{A \subset \{1, \dots, n\} : |A| = p\}$.

Giả sử $Q(x) = \sum_{j=0}^n a_j x^j$. Dễ thấy (vì $p$ lẻ nên $(-1)^p = -1$):
$$a_{n-p} = -\sum_{A \in H} \alpha^{S(A)}.$$

Vì rằng nếu $S(A) \equiv i \pmod{p}$ thì $\alpha^{S(A)} = \alpha^i$ nên:
$$a_{n-p} = -\sum_{i=0}^{p-1} n_i \alpha^i, \qquad (2)$$
ở đó $n_i$ là số các tập $A \in H$ mà $S(A) \equiv i \pmod{p}$.

Mặt khác, giả sử $n = kp + r$ ($0 \le r \le p - 1$). Khi đó:
$$Q(x) = \prod_{i=1}^{kp} (x - \alpha^i) \prod_{i=1}^r (x - \alpha^i) = (x^p - 1)^k \prod_{i=1}^r (x - \alpha^i). \qquad (4)$$

Từ $(4)$ rút ra $a_{n-p} = -k$ (do bậc của $\prod_{i=1}^r (x - \alpha^i)$ bằng $r < p$ nên số hạng chứa $x^{n-p}$ chỉ xuất hiện từ $(-k)x^{(k-1)p} \cdot x^r = -k x^{n-p}$). Thành thử:
$$\sum_{i=0}^{p-1} n_i \alpha^i = k. \qquad (5)$$

Xét đa thức $R(x) = \sum_{i=1}^{p-1} n_i x^i + (n_0 - k)$. Từ $(5)$ suy ra $\alpha$ là nghiệm của $R$. Vì $\deg P = \deg R = p - 1$ (hoặc $R \equiv 0$) và $\alpha$ là một nghiệm bất kì của đa thức bất khả quy $P$ nên $P$ và $R$ chỉ sai khác nhau hằng số nhân. Vậy:
$$n_{p-1} = n_{p-2} = \dots = n_1 = n_0 - k.$$

Suy ra:
$$n_0 - k = \frac{\sum_{i=1}^{p-1} n_i + (n_0 - k)}{p} = \frac{C_n^p - k}{p}.$$

Vậy đáp số của bài toán là:
$$n_0 = k + \frac{C_n^p - k}{p}, \quad \text{ở đó } k = \left[\frac{n}{p}\right].$$

## IV. Kết luận

Điều thú vị và lạ lùng ở đây là: Số phức, một sản phẩm tưởng tượng của trí tuệ con người, một sự "bịa đặt toán học", một vật "ảo", lại bất ngờ giúp ta giải được một bài toán khó, rất thật, mang bản chất tổ hợp + số học: đếm các đối tượng mang một tính chất nào đó.

Viết bài báo này, tôi mong muốn được chia sẻ với các bạn yêu toán niềm vui của tôi khi tìm được lời giải đẹp đẽ này. Khác với các thứ "ảo" khác, số phức ở đây thực là có ích.

Chúc các bạn tiếp tục khám phá thêm những vẻ kiều diễm và sự tinh tế của Toán học.
