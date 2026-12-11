---
layout: thtt_article
title: "Song ánh và các bài toán giải tích tổ hợp"
slug: "10-song-anh-va-cac-bai-toan-giai-tich-to-hop"
section: "Tìm hiểu sâu thêm toán học sơ cấp"
author: "Trần Nam Dũng (GV khoa Toán, ĐHKHTN Tp Hồ Chí Minh)"
issue: 283
month: "01"
year: 2001
magazine_pages: "22 & 6"
pages: "22 & 6"
lang: vi
permalink: /thtt/283/10-song-anh-va-cac-bai-toan-giai-tich-to-hop/
---

Giải tích tổ hợp là một dạng toán khó. Tất cả chúng ta, mỗi người chắc chắn đã không ít lần phải đau đầu trước các bài toán dạng này. Lời giải của những bài toán giải tích tổ hợp thường không có khuôn mẫu, rất bất ngờ, ngắn gọn và khi giải được rồi thì thấy chúng thật... dễ. Thế nhưng để có được cái lời giải "dễ" đó, chúng ta sẽ phải tốn rất nhiều công sức để tìm ra được chìa khóa của lời giải, tìm được đường lối đúng đắn cho lời giải. Và vấn đề mấu chốt là phải tìm ra được chìa khóa đó, còn mọi vấn đề sau đó đôi khi chỉ là các phép cộng trừ đơn giản.

Vậy làm sao có thể tìm ra được chiếc chìa khóa vàng cho các bài toán giải tích tổ hợp? Có rất nhiều phương pháp khác nhau, rất nhiều cách tiếp cận đối với các bài toán này như phương pháp quan hệ đệ quy, phương pháp quỹ đạo, phương pháp thêm bớt... Trong bài viết này, qua một số các ví dụ, tôi sẽ trình bày với các bạn một phương pháp khá hữu hiệu để giải các bài toán giải tích tổ hợp mà chúng ta sẽ tạm gọi là *phương pháp song ánh*.

Ý tưởng của phương pháp này là: Hai tập hợp $A$ và $B$ có cùng số phần tử nếu như tồn tại một song ánh từ $A$ vào $B$. Để đếm được số phần tử của $A$ (kí hiệu $|A|$), ta có thể xây dựng một song ánh từ $A$ vào một tập hợp $B$ mà ta đã biết cách đếm số phần tử, và từ đấy suy ra $|A| = |B|$. Một câu hỏi chắc chắn sẽ được đặt ra: tại sao $B$ đếm được mà $A$ lại không đếm được, mặc dù chúng gần như tương đương nhau? Và đây chính là mấu chốt của vấn đề: hai tập hợp có cùng số phần tử có thể có cấu trúc được mô tả hoàn toàn khác nhau và phép đếm thực hiện được hay không, dễ dàng hay khó khăn chính là ở những mô tả này. Và ngay cả đối với cùng một tập hợp, nếu chúng ta có những cách mô tả khác nhau, sẽ có những phép đếm khác nhau, mặc dù cuối cùng chúng cũng cùng đi đến một kết quả chung, chẳng hạn như trong bài toán sau:

**Bài toán.** *Giả sử $F$ là tập hợp tất cả các bộ $(A_1, A_2, \dots, A_k)$, trong đó $A_i$ ($i = 1, 2, \dots, k$) là một tập con của tập $\{1, 2, \dots, 1998\}$. Kí hiệu $|A|$ là số phần tử của tập $A$. Hãy tính:*
$$S = \sum_{(A_1, A_2, \dots, A_k) \in F} |A_1 \cup A_2 \cup \dots \cup A_k|. \qquad (1)$$
*(Đề thi Olympic toán châu Á – Thái Bình Dương lần thứ 10 năm 1997)*

**Lời giải.**

*Lời giải thứ nhất* dùng phương pháp quy nạp khá tự nhiên về mặt ý tưởng, tuy rất cồng kềnh và đòi hỏi nhiều kĩ năng tính toán:

Để tránh nhầm lẫn, ta gọi $F$ là $F_k$ và $S$ là $S_k$. Với $k = 1$ thì $F_1$ chính là tập hợp tất cả các tập con của $E$ và $S_1$ là tổng các phần tử của chúng. Ta thay $1998$ bằng số nguyên dương $n$ bất kì.

Có $C_n^i$ tập con gồm đúng $i$ phần tử, và như vậy,
$$S_1 = \sum_{i=0}^{n} i C_n^i = n \cdot 2^{n-1}.$$

(Từ đẳng thức $(1 + x)^n = \sum_{i=0}^{n} C_n^i x^i$ lấy đạo hàm hai vế ta được $n(1 + x)^{n-1} = \sum_{i=0}^{n} i C_n^i x^{i-1}$. Nhân hai vế với $x$, ta được $nx(1 + x)^{n-1} = \sum_{i=0}^{n} i C_n^i x^i$ (2). Thay $x = 1$, ta được kết quả trên.)

Với $k = 2$, theo hướng trên, ta muốn tính số các cặp $(A_1, A_2) \in F_2$ sao cho $|A_1 \cup A_2| = i$. Gọi số này là $T(i, 2)$ thì ta sẽ có $S_2 = T(1, 2) + 2T(2, 2) + \dots + nT(n, 2)$. Để tính $T(i, 2)$, ta cố định $A_1$ và giả sử $A_1$ là một tập hợp có $j$ phần tử, $j \le i$ (có $C_n^j$ cách chọn $A_1$). Để tập hợp $A_1 \cup A_2$ có đúng $i$ phần tử, $A_2$ phải chứa đúng $i - j$ phần tử khác với các phần tử của $A_1$ và chứa một số lượng tùy ý số phần tử đã có trong $A_1$, như vậy có $C_{n-j}^{i-j} \cdot 2^j$ cách chọn $A_2$, do đó $T(i, 2) = \sum_{j=0}^{i} C_n^j C_{n-j}^{i-j} 2^j$. Chú ý rằng
$$C_n^j C_{n-j}^{i-j} = \frac{n!}{j!(n - j)!}\cdot\frac{(n - j)!}{(i - j)!(n - i)!} = \frac{n!}{i!(n - i)!}\cdot\frac{i!}{j!(i - j)!} = C_n^i C_i^j,$$
ta có
$$T(i, 2) = \sum_{j=0}^{i} C_n^i C_i^j 2^j = C_n^i \sum_{j=0}^{i} C_i^j 2^j = C_n^i \cdot 3^i \quad \text{và} \quad S_2 = \sum_{i=0}^{n} i C_n^i 3^i = n \cdot 3 \cdot 4^{n-1}.$$

Lí luận tương tự, ta thu được công thức truy hồi đối với $T(i, k)$:
$$T(i, k + 1) = \sum_{j=0}^{i} T(j, k) C_{n-j}^{i-j} 2^j.$$

Từ đây bằng phương pháp quy nạp toán học, ta tìm được $T(i, k) = C_n^i (2^k - 1)^i$ và $S_k = n(2^k - 1) 2^{k(n-1)}$ (sử dụng công thức (2)).

*Phương pháp thứ hai* cũng tính $S_k$ thông qua việc tính $T(i, k)$, tuy nhiên với một cách nhìn khác: với $i$ phần tử $n_1, n_2, \dots, n_i$ thuộc $\{1, 2, \dots, n\}$ ta đếm xem có bao nhiêu bộ $(A_1, A_2, \dots, A_k)$ thỏa mãn điều kiện $A_1 \cup A_2 \cup \dots \cup A_k = \{n_1, n_2, \dots, n_i\}$ (3), từ đó tính được $T(i, k)$ và $S_k$.

Ta cho các phần tử $n_1, n_2, \dots, n_i$ "đăng kí" có mặt trong các tập hợp $A_l$ theo quy tắc: nếu, chẳng hạn $n_1$ đăng kí có mặt trong $A_1, A_2$ và không có mặt trong các tập còn lại thì phiếu đăng kí ghi là $(1, 1, 0, \dots, 0)$, còn nếu $n_1$ chỉ có mặt trong $A_k$ thì ghi phiếu là $(0, \dots, 0, 1)$. Phiếu đăng kí là hợp lệ nếu có ít nhất $1$ số $1$ (nếu không phần tử tương ứng sẽ không có mặt trong $A_1 \cup A_2 \cup \dots \cup A_k$). Với $i$ phiếu đăng kí của $n_1, n_2, \dots, n_i$ ta lập được bộ $(A_1, A_2, \dots, A_k)$. Dễ thấy rằng với hai bộ phiếu đăng kí khác nhau, ta có hai bộ tập hợp $(A_1, A_2, \dots, A_k)$ khác nhau và như thế số bộ $(A_1, A_2, \dots, A_k)$ thỏa mãn (3) bằng số bộ phiếu đăng kí hợp lệ. Vì phiếu đăng kí của $n_p$, $p = 1, \dots, i$ gồm $k$ số $0$ hoặc $1$ và phải có ít nhất $1$ số $1$ nên $n_p$ có $2^k - 1$ cách ghi phiếu đăng kí và như vậy có tất cả $(2^k - 1)^i$ bộ phiếu đăng kí hợp lệ khác nhau.

Cuối cùng, chú ý rằng có $C_n^i$ cách chọn $i$ phần tử từ $n$ phần tử nên ta có $T(i, k) = C_n^i (2^k - 1)^i$ và từ đây suy ra $S_k = n(2^k - 1) \cdot 2^{k(n-1)}$.

Lời giải thứ hai rõ ràng là ngắn gọn và đẹp hơn rất nhiều. Ở đây thực tế đã xây dựng một song ánh từ tập $F_k$ vào tập hợp $G = \{(r_1, r_2, \dots, r_n) \mid r_i \text{ là các xâu nhị phân độ dài } k\}$ và tổng cần tính bằng
$$\sum_{(r_1, r_2, \dots, r_n) \in G} d(r_1, r_2, \dots, r_n)$$
với $d(r_1, r_2, \dots, r_n)$ là số các xâu $r_i$ khác $(0, 0, \dots, 0)$. Và suy nghĩ xa hơn một chút theo hướng này, ta có *lời giải thứ ba* còn ngắn gọn và bất ngờ hơn rất nhiều:

Gọi $S_k(i)$ là số các bộ $(A_1, A_2, \dots, A_k)$ sao cho $i \in A_1 \cup A_2 \cup \dots \cup A_k$ thì $S_k = \sum_{i=1}^{n} S_k(i)$ (bạn đọc hãy tự kiểm tra tại sao).

Có tất cả $(2^n)^k$ bộ $(A_1, A_2, \dots, A_k)$ với $A_l \subseteq \{1, 2, \dots, n\}$. Trong số này, có $(2^{n-1})^k$ bộ với $A_1 \cup A_2 \cup \dots \cup A_k$ không chứa $i$ (vì lúc này với mỗi $A_l$ chỉ còn $2^{n-1}$ cách chọn). Như thế có $2^{nk} - 2^{(n-1)k}$ bộ $(A_1, A_2, \dots, A_k)$ với $i \in A_1 \cup A_2 \cup \dots \cup A_k$. Như vậy $S_k(i) = 2^{(n-1)k} \cdot (2^k - 1)$ và
$$S_k = n \cdot 2^{(n-1)k} \cdot (2^k - 1).$$

Rõ ràng cách giải cuối cùng rất ấn tượng về sự đơn giản của nó. Nhưng có được sự đơn giản đó, chúng ta đã phải mày mò và suy nghĩ rất nhiều, phải có những kĩ năng cơ bản, những kinh nghiệm thu nhận được trong quá trình giải toán và đôi khi là một "giác quan toán học" có được nhờ rèn luyện không ngừng.

Trong số báo sau sẽ trình bày tiếp cách giải một số bài toán tổ hợp có áp dụng phương pháp song ánh.
